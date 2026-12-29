#!/usr/bin/env python3
"""Round 41 (note V91), parts A and B: how many small black holes a star traps at birth, and how long they need to eat it.

Usage: python3 scripts/109_tour41_capture_v91.py checks | python3 scripts/109_tour41_capture_v91.py
Capture: the phase-space density of slow dark matter is conserved while the cloud contracts (Liouville), so the number of
black holes that sink into the star in a time t is N = 8 pi^2 f0 t * integral of eps(J) J dJ, with eps the specific energy
lost per passage. The protocol of note V91 wrote 4 pi^2: 'checks' measures the coefficient without using either number.
Correction made after the first run (which gave 3.2 times the published capture): the stars move as fast as the dark matter,
so the relative dispersion is sqrt(2) times larger. The first values are kept under N_stars_at_rest.
"""
import json, os, sys
import numpy as np, yaml
from scipy.integrate import solve_ivp, quad
from scipy.special import erf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = yaml.safe_load(open(os.path.join(ROOT, "data/literature/paris_v44.yaml")))["round41"]
G, C, KB, MH = 6.6743e-8, 2.99792458e10, 1.380649e-16, 1.6726e-24
MSUN, RSUN, YR, AU, GEV = 1.98841e33, 6.957e10, 3.15576e7, 1.495979e13, 1.78266e-24


def lane_emden(n):
    s = solve_ivp(lambda x, y: [y[1], -max(y[0], 0.0)**n - 2 * y[1] / x], (1e-6, 50), [1 - 1e-12 / 6, -1e-6 / 3], rtol=1e-10, atol=1e-12,
                  events=[type("E", (), {"terminal": True, "direction": -1, "__call__": lambda self, x, y: y[0]})()], dense_output=True)
    return s.t[-1], -s.y[1, -1], s.sol


def star(m, r, n=None):
    """polytropic star; m in Msun, r in Rsun -> functions of radius in cgs"""
    P = D["capture"]["polytrope"]
    if n is None:
        n = float(np.interp(m, [P["convective_below"], P["radiative_above"]], [1.5, 3.0]))
    x1, dt, sol = lane_emden(n)
    M, R = m * MSUN, r * RSUN
    a = R / x1
    rho_c = M / (4 * np.pi * a**3 * x1**2 * dt)
    K = 4 * np.pi * G * a**2 * rho_c**(1 - 1 / n) / (n + 1)
    th = lambda x: np.clip(sol(np.clip(x / a, 1e-6, x1))[0], 0, None)
    rho = lambda x: np.where(x < R, rho_c * th(x)**n, 0.0)
    pot = lambda x: np.where(x < R, G * M / R + (n + 1) * K * rho_c**(1 / n) * th(x), G * M / np.maximum(x, 1.0))   # minus the potential
    p_over_rho = lambda x: K * rho_c**(1 / n) * th(x)
    return {"M": M, "R": R, "n": n, "rho_c": rho_c, "rho": rho, "pot": pot, "p_over_rho": p_over_rho, "cs_c": float(np.sqrt(5 / 3 * K * rho_c**(1 / n)))}


def eps(s, J, m, n=400):
    """energy lost per unit mass in one passage on a near-parabolic orbit of angular momentum J (dynamical friction)"""
    R = s["R"]
    vr2 = lambda x: 2 * s["pot"](x) - J**2 / x**2
    lo, hi = 1e-6 * R, R
    if vr2(np.array(R)) <= 0:
        return 0.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (lo, mid) if vr2(np.array(mid)) > 0 else (mid, hi)
    u, w = np.polynomial.legendre.leggauss(n)
    u, w = 0.5 * (u + 1), 0.5 * w
    x = hi + (R - hi) * u**2                                             # removes the square-root singularity at the pericentre
    dx = 2 * (R - hi) * u * w
    v2 = 2 * s["pot"](x)
    X = np.sqrt(v2 / (2 * D["capture"]["mean_molecular_weight"] * s["p_over_rho"](x) + 1e-300))
    lnL = np.log(R * v2 / (G * m))
    F = 4 * np.pi * G**2 * m * s["rho"](x) * lnL * (erf(X) - 2 * X / np.sqrt(np.pi) * np.exp(-np.minimum(X**2, 700))) / v2
    return 2 * float(np.sum(F * np.sqrt(v2) / np.sqrt(np.maximum(vr2(x), 1e-300)) * dx))


def capture(mstar, rstar, m, rho_gev, sig3_km_s, years, n=None, nJ=60, stars_move=True):
    s = star(mstar, rstar, n)
    f0 = rho_gev * GEV / m * (3 / (2 * np.pi * (sig3_km_s * 1e5 * (np.sqrt(2) if stars_move else 1.0))**2))**1.5
    Jm = s["R"] * np.sqrt(2 * G * s["M"] / s["R"])
    u, w = np.polynomial.legendre.leggauss(nJ)
    J, wJ = 0.5 * Jm * (u + 1), 0.5 * Jm * w
    e = np.array([eps(s, j, m) for j in J])
    t = years * YR
    N = 8 * np.pi**2 * f0 * t * float(np.sum(e * J * wJ))
    a = (t * e[0])**2 / (4 * np.pi**2 * G * s["M"])                      # widest orbit that still sinks in time
    return {"N": N, "widest_orbit_au": float(a / AU), "eps_centre": float(e[0]), "rho_c": s["rho_c"], "cs_c_km_s": s["cs_c"] / 1e5, "n": s["n"]}


def bondi_years(rho_c, cs, m, lam):
    return cs**3 / (4 * np.pi * lam * G**2 * rho_c * m) / YR


def braked_years(rho_c, cs, m, mstar_g, edd=True):
    """growth from m to the whole star with the luminosity limited by convection, then by Eddington (Bellinger et al. 2023)"""
    b = D["destruction"]["braked"]
    LB = lambda M: 16 * np.pi * b["convection_eta"] * rho_c / (cs * b["gamma1"]) * (G * M)**2
    LE = lambda M: 4 * np.pi * C * G * M / b["opacity_cm2_g"]
    L = (lambda M: np.minimum(LB(M), LE(M))) if edd else LB
    lm = np.linspace(np.log(m), np.log(mstar_g), 4000)
    M = np.exp(lm)
    dt = M / (L(M) * (1 - b["efficiency"]) / b["efficiency"] / C**2)
    return float(np.sum(0.5 * (dt[1:] + dt[:-1]) * np.diff(lm)) / YR)


# ---- checks -----------------------------------------------------------------------------------------------------------
def trace_back(slow, n=3000, seed=41):
    """final bound orbits followed back in time through a contracting cloud (GM = 1, initial radius 1): speed they had before"""
    rng = np.random.default_rng(seed)
    Rf = 0.02
    E, L = rng.uniform(2.0, 8.0, n), 0.3 * np.sqrt(rng.uniform(0, 1, n))
    a, e = 1 / (2 * E), None
    e = np.sqrt(np.maximum(0, 1 - L**2 / a))
    ok = L**2 < 0.95 * a
    psi = rng.uniform(0, 2 * np.pi, n)
    Ec = psi.copy()
    for _ in range(60):
        Ec -= (Ec - e * np.sin(Ec) - psi) / (1 - e * np.cos(Ec))
    r = a * (1 - e * np.cos(Ec)); vr = np.sqrt(1 / a) * a * e * np.sin(Ec) / r
    keep = ok & (a * (1 - e) > Rf)
    r, vr, L = r[keep], vr[keep], L[keep]
    if slow:
        T = 60.0; Rt = lambda t: Rf**(t / T)
    else:                                                                    # free fall of the whole cloud
        T = np.pi / np.sqrt(8); th = np.linspace(0, np.pi, 20001)
        tt, rr = (th + np.sin(th)) / np.sqrt(8), 0.5 * (1 + np.cos(th))
        Rt = lambda t: max(Rf, float(np.interp(t, tt, rr)))
    x, y = r.copy(), np.zeros_like(r); vx, vy = vr.copy(), L / r
    acc = lambda x, y, R: (lambda q: (-x * q, -y * q))(np.where(np.hypot(x, y) < R, R**-3.0, np.hypot(x, y)**-3.0))
    t = T
    while t > 0:
        d = min(t, 0.004 * max(np.min(np.hypot(x, y)), Rt(t))**1.5 * 4)
        ax, ay = acc(x, y, Rt(t)); vx -= 0.5 * d * ax; vy -= 0.5 * d * ay
        x -= d * vx; y -= d * vy; t -= d
        ax, ay = acc(x, y, Rt(max(t, 0))); vx -= 0.5 * d * ax; vy -= 0.5 * d * ay
    v = np.hypot(vx, vy); r = np.hypot(x, y)
    en = 0.5 * v**2 - np.where(r < 1, 1.5 - 0.5 * r**2, 1 / r)
    return {"orbits": int(len(v)), "largest_initial_speed": float(v.max()), "mean_square_speed": float(np.mean(v**2)), "v": v, "largest_radius": float(r.max()), "unbound_before": float(np.mean(en > 0))}


def checks():
    out = {}
    for n, x1, dt in ((1.5, 3.65375, 0.20330), (3.0, 6.89685, 0.04243)):
        a, b, _ = lane_emden(n)
        out[f"lane_emden_{n}"] = {"x1": a, "slope": b, "expected": [x1, dt]}
    # volume of phase space with binding energy above E1 and angular momentum below L1 around a point mass: measured, not assumed
    rng = np.random.default_rng(1); N = 20_000_000; E1, L1 = 2.0, 0.3
    r = 0.5 * rng.uniform(0, 1, N)**(1 / 3)
    vm = np.sqrt(2 / r - 2 * E1); v = vm * rng.uniform(0, 1, N)**(1 / 3); c = rng.uniform(-1, 1, N)
    ok = (r * v * np.sqrt(1 - c**2) < L1)
    vol = (4 / 3 * np.pi * 0.125) * np.mean(np.where(ok, 4 / 3 * np.pi * vm**3, 0.0))
    base = quad(lambda E: 2 * np.pi * (2 * E)**-1.5 * 0.5 * min(L1**2, 1 / (2 * E)), E1, np.inf, points=None, limit=400)[0]   # period times J dJ, up to the circular orbit
    out["phase_space_coefficient_over_pi2"] = {"measured": float(vol / base / np.pi**2), "error": float((4 / 3 * np.pi * 0.125) * np.std(np.where(ok, 4 / 3 * np.pi * vm**3, 0.0)) / np.sqrt(N) / base / np.pi**2), "protocol": 4, "derived": 8}
    # sinking time of one orbit, step by step, against the formula used
    k, ee = 0.0, 1e-4; E = 1e-3; t = 0.0
    while E < 5.0:
        t += 2 * np.pi * (2 * E)**-1.5; E += ee
    out["sinking_time_ratio"] = float(t / (2 * np.pi / np.sqrt(2e-3) / ee))
    out["cloud_slow"], out["cloud_free_fall"] = trace_back(True), trace_back(False)
    unit = np.sqrt(G * MSUN / (4300 * AU)) / 1e5
    s1 = 4.9497 / np.sqrt(3)
    for k in ("cloud_slow", "cloud_free_fall"):
        out[k]["density_kept"] = float(np.mean(np.exp(-(out[k].pop("v") * unit)**2 / (2 * s1**2))))
    out["cloud_speed_unit_km_s"] = float(unit)
    # friction: a uniform-density needle, against the closed form 4 pi G^2 m rho lnL * length / v^2
    s = star(1.0, 1.0, 3.0); m = 1e20
    out["sun"] = {"rho_c": s["rho_c"], "cs_c_km_s": s["cs_c"] / 1e5, "energy_loss_over_published": float(m * eps(s, 1e10, m) / (2 * G * m**2 * 30 / RSUN))}
    e1, e2 = eps(s, 1e15, m, 200), eps(s, 1e15, m, 800)
    out["friction_quadrature"] = float(e1 / e2)
    pot0 = float(s["pot"](np.array(1.0))); I = quad(lambda x: 4 * np.pi * G * x * float(s["rho"](np.array(x))), 0, s["R"], limit=200)[0]
    out["central_potential_ratio"] = pot0 / I
    out["bondi_sun_1e20_years"] = {"mine_lambda_1": bondi_years(146.0, 5.11e7, 1e20, 1.0), "published": 5.2e6}
    M10 = {f"{x:.0e}": braked_years(150.0, 5.1e7, x * MSUN, MSUN) for x in (1e-13, 1e-12, 1e-11, 1e-10)}
    out["braked_sun_years"] = {"mine": M10, "published": "1e-11 Msun: about 12.6 Gyr ; 1e-10 Msun: about half the normal life ; below 1e-13: no effect"}
    return out


def main():
    A, B = D["capture"], D["destruction"]
    nu = lambda M: A["nu_fit"]["a"] * M**A["nu_fit"]["b"] + A["nu_fit"]["c"]
    ref = A["reference"]
    out = {"capture": {}, "destruction": {}, "by_mass": {}}
    for M, R in zip(A["star_masses"], A["radii_rsun"]):
        c = capture(M, R, 1e19, ref["density_gev_cm3"], ref["sigma_3d_km_s"], A["years"])
        out["capture"][str(M)] = {**c, "published": float(nu(M)), "ratio": c["N"] / float(nu(M)), "N_stars_at_rest": c["N"] * 2**1.5, "ratio_stars_at_rest": c["N"] * 2**1.5 / float(nu(M))}
    for m in B["masses_g"]:
        c = capture(0.8, 0.76, m, ref["density_gev_cm3"], ref["sigma_3d_km_s"], A["years"])
        out["by_mass"][f"{m:.0e}"] = {k: c[k] for k in ("N", "widest_orbit_au")}
        out["destruction"][f"{m:.0e}"] = {}
        for M, R in zip(A["star_masses"], A["radii_rsun"]):
            s = star(M, R)
            out["destruction"][f"{m:.0e}"][str(M)] = {"bondi": bondi_years(s["rho_c"], s["cs_c"], m, B["bondi_lambda"]), "bondi_published_form": bondi_years(s["rho_c"], s["cs_c"], m, 1.0),
                                                      "braked": braked_years(s["rho_c"], s["cs_c"], m, s["M"]), "braked_no_eddington": braked_years(s["rho_c"], s["cs_c"], m, s["M"], False)}
    crit = {}
    for M, R in zip(A["star_masses"], A["radii_rsun"]):
        s = star(M, R)
        for name, f in (("bondi", lambda m: bondi_years(s["rho_c"], s["cs_c"], m, B["bondi_lambda"])), ("braked", lambda m: braked_years(s["rho_c"], s["cs_c"], m, s["M"]))):
            lo, hi = 14.0, 30.0
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                lo, hi = (mid, hi) if f(10**mid) > A["years"] else (lo, mid)
            crit.setdefault(name, {})[str(M)] = 10**hi
    out["smallest_destructive_mass_g"] = crit
    return out


if __name__ == "__main__":
    ck = len(sys.argv) > 1 and sys.argv[1] == "checks"
    res = checks() if ck else main()
    json.dump(res, open(os.path.join(ROOT, "results", "tour41_capture_checks_v91.json" if ck else "tour41_capture_v91.json"), "w"), indent=1)
    print(json.dumps(res, indent=1)[:9000])
