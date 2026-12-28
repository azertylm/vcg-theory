#!/usr/bin/env python3
"""Note V86, tour 36 : la règle de phase que contient l'action de la VCG. Poussée de la polarisation contre pression de la poussière.

    python scripts/95_tour36_regle_action_v86.py checks    # l'identité de l'étape 3, la taille de L0, l'équilibre des coquilles : aucun objet n'est classé
    python scripts/95_tour36_regle_action_v86.py           # la règle sur SPARC, elliptiques et amas, puis le balayage (gcc), environ 5 min
Sorties : results/tour36_controles_v86.json et results/tour36_regle_action_v86.json

W(g_N) = 1 / (4 pi G) x intégrale de [g(y) - y] dy, de 0 à g_N. Règle : phi = 1 si W + Pi >= P. Unités : kpc, km/s, Msun.
"""
import importlib.util
import json
import math
import multiprocessing as mp
import os
import subprocess
import sys
import tempfile

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize_scalar

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour36_regle_action_v86.json")
OUT_C = os.path.join(BASE, "results", "tour36_controles_v86.json")
_s = importlib.util.spec_from_file_location("eb76", os.path.join(BASE, "scripts", "76_tour27_energie_bulle_v44.py"))
E = importlib.util.module_from_spec(_s)
sys.modules["eb76"] = E
_s.loader.exec_module(E)
G, RR = E.G, E.RR
Q = E.B.T.LIT["round36"]
OK = E.B.T.LIT["round27"]["success"]
RL_SI = 5.36e-10                                                     # rho_Lambda c^2, J/m^3 (H0 = 67.4, Omega_L = 0.685)

# --- the three laws : x mu(x) = y ----------------------------------------------------------------------------------------------------

LY = np.linspace(-9, 9, 36001)
Y = 10**LY


def _mu2d(x):
    s = np.sqrt(2 * x)
    return -(np.expm1(-s) + s * np.exp(-s))


def _solve_mu2d():
    lx = np.linspace(-6, 9.2, 60001)
    x = 10**lx
    return np.maximum(10 ** np.interp(LY, np.log10(x * _mu2d(x)), lx), Y)


LAWS = {"mu2D": (E.A0, _solve_mu2d()), "RAR": (Q["mcgaugh_a0_si"] / E.ACC, Y / -np.expm1(-np.sqrt(Y))), "simple": (Q["mcgaugh_a0_si"] / E.ACC, 0.5 * (Y + np.sqrt(Y * Y + 4 * Y)))}
AREA = {}
for _n, (_a, _x) in LAWS.items():
    _f = (_x - Y) * Y                                                # integrand in d ln y
    AREA[_n] = np.r_[0.0, np.cumsum(0.5 * (_f[1:] + _f[:-1]) * np.diff(np.log(Y)))] + _f[0] / 1.5


def push(gn, law="mu2D"):
    """W(g_N) in Msun (km/s)^2 / kpc^3."""
    a = LAWS[law][0]
    return a * a / (4 * math.pi * G) * np.interp(np.log10(np.maximum(gn, 1e-30) / a), LY, AREA[law])


def gmond(gn, law="mu2D"):
    a, x = LAWS[law]
    return a * np.interp(np.log10(gn / a), LY, x)


# --- checks -------------------------------------------------------------------------------------------------------------------------------

def H(law, x):
    """Integral of 1 - mu(sqrt z) dz from 0 to x^2, closed form for mu_2D, numerical otherwise."""
    if law == "mu2D":
        s = math.sqrt(2 * x)
        return 30 - math.exp(-s) * (s**4 + 5 * s**3 + 15 * s * s + 30 * s + 30)
    t = np.geomspace(1e-9 * x, x, 4000)
    m = {"simple": t / (1 + t), "RAR": np.interp(np.log(t), np.log(LAWS["RAR"][1]), Y / LAWS["RAR"][1])}[law]
    f = 2 * t * t * (1 - m)
    return float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(np.log(t))))


def identity(law):
    """Direct minimisation of F shell by shell (g is the only unknown once the flux is imposed by the baryons), then dF/dR at the wall against 4 pi R^2 W."""
    a = LAWS[law][0]
    mb, b = 6e10, 3.0
    out = []
    for r in (3.0, 8.0, 20.0, 60.0, 300.0):
        gn = G * mb * r / (r * r + b * b) ** 1.5
        f1 = lambda g: (g * g - a * a * H(law, g / a)) / (8 * math.pi * G) - g * gn / (4 * math.pi * G)  # noqa: E731
        hi = 3 * (gn + math.sqrt(gn * a))
        m1 = minimize_scalar(f1, bounds=(1e-6 * gn, hi), method="bounded", options={"xatol": 1e-9 * hi}).fun
        out.append(float((-gn * gn / (8 * math.pi * G) - m1) / push(gn, law)))
    return out


def dust_lagrangian():
    """Size of <L0> = rho^2 c^4 / (16 M_D^4) against a0^2 / (8 pi G), at 10 kpc in a 1.1e12 Msun halo, for the smallest M_D allowed."""
    h = E.halo(1.1e12)
    x = 10 / h["rs"]
    rho = h["rhos"] / (x * (1 + x) ** 2) * 1.98841e30 / E.K.KPC**3 * 299792458.0**2        # J/m^3
    ev4 = 1.602176634e-19 / (1.973269804e-7) ** 3                                                 # J/m^3 per eV^4
    p0 = (rho / ev4) ** 2 / (16 * Q["dust_scale_min_ev"] ** 4) * ev4
    a2 = (LAWS["mu2D"][0] * E.ACC) ** 2 / (8 * math.pi * 6.6743e-11)
    return {"L0_J_m3": p0, "a0sq_8piG_J_m3": a2, "ratio": p0 / a2}


# --- collisionless sweep ------------------------------------------------------------------------------------------------------------------------

def baryons(mb, rd, r):
    return mb * (1 - (1 + r / rd) * np.exp(-r / rd))


def sample(h, mb, rd, n, seed=1):
    """Isotropic equilibrium of a truncated NFW halo in its own field plus the baryons (Eddington inversion)."""
    r = np.geomspace(1e-3, 60 * h["r200"], 6000)
    x, rt = r / h["rs"], 2 * h["r200"]
    rho = h["rhos"] / (x * (1 + x) ** 2) / (1 + (r / rt) ** 2) ** 2
    f = 4 * math.pi * r**3 * rho
    M = np.r_[0.0, np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(np.log(r)))] + f[0] / 2
    g = G * (M + baryons(mb, rd, r)) / r**2
    k = g * r
    psi = np.r_[np.cumsum((0.5 * (k[1:] + k[:-1]) * np.diff(np.log(r)))[::-1])[::-1], 0.0] + g[-1] * r[-1]
    d1 = np.gradient(rho, np.log(r)) / r / -g                         # d rho / d psi
    d2 = np.gradient(d1, np.log(r)) / r / -g
    p, d2 = psi[::-1], d2[::-1]                                       # increasing psi
    e = p[1:]
    fe = np.empty(len(e))
    for i, q in enumerate(e):                                         # integral of d2 / sqrt(q - psi), exact for piecewise constant d2
        a = np.sqrt(np.maximum(q - p[:i + 2], 0))
        fe[i] = np.sum(0.5 * (d2[:i + 1] + d2[1:i + 2]) * 2 * (a[:-1] - a[1:]))
    fe = np.maximum(fe, 0) / (math.sqrt(8) * math.pi**2)
    rng = np.random.default_rng(seed)
    R = np.interp((np.arange(n) + rng.random(n)) / n * M[-1], M, r)
    P = np.interp(np.log(R), np.log(r), psi)
    u = np.linspace(0, 1, 401)                                        # v / v_esc
    v = np.empty(n)
    o = np.argsort(P)
    for q in np.array_split(o, max(1, n // 200)):                     # neighbours in potential share a tabulated distribution
        m = P[q].mean()
        w = np.interp(m * (1 - u * u), e, fe) * u * u
        c = np.cumsum(0.5 * (w[1:] + w[:-1]))
        v[q] = np.interp(rng.random(len(q)), np.r_[0, c / c[-1]], u) * np.sqrt(2 * P[q])
    t = 2 * rng.random(n) - 1
    return R, v * t, R * v * np.sqrt(1 - t * t), M[-1] / n


_EXE = os.path.join(tempfile.gettempdir(), f"piston_v86_{os.getpid()}")


def compile_c():
    subprocess.run(["gcc", "-O3", "-march=native", "-o", _EXE, os.path.join(BASE, "scripts", "piston_v86.c"), "-lm"], check=True)


def sweep(mstar, vw, r1, n=None, tmax=None):
    """Pressure on a wall that sweeps the dust from r_start to r1; tmax: fixed wall for this time (kpc / km/s)."""
    q = Q["piston"]
    n = n or q["n_shells"]
    mb = mstar * (1 + float(E.S.f_cold(math.log10(mstar))))
    h, rd = E.halo(E.C15.m200(mstar)), 4.0 * (mstar / 5e10) ** 0.3
    R, vr, L, m = sample(h, mb, rd, n)
    eta = 0.02 / (3 * math.sqrt(G * h["m200"] / h["r200"]))
    with tempfile.TemporaryDirectory() as d:
        with open(d + "/i", "wb") as fh:
            np.r_[n, mb, rd, q["r_start_kpc"], tmax or r1, -1.0 if tmax else vw, eta, m, R, vr, L].astype(float).tofile(fh)
        subprocess.run([_EXE, d + "/i", d + "/o"], check=True)
        z = np.fromfile(d + "/o")
    return {"h": h, "mb": mb, "rd": rd, "m": m, "table": z[:320].reshape(160, 2), "r_final": z[320:], "r_initial": R}


def equilibrium():
    """Fixed wall for 1 Gyr: the mass inside a few radii must not move."""
    s = sweep(5e10, None, None, tmax=1.0227)
    return {str(x): float(np.sum(s["r_final"] < x) / np.sum(s["r_initial"] < x)) for x in (3, 10, 30, 100)}


def checks():
    compile_c()
    o = {"script": "scripts/95_tour36_regle_action_v86.py", "wall_force_over_W": {n: identity(n) for n in LAWS}, "dust_lagrangian": dust_lagrangian(), "mass_after_1_Gyr_over_initial": equilibrium()}
    y = np.array([1e-3, 1e-2, 0.1, 1.0])
    a = LAWS["mu2D"][0]
    g = gmond(y * a)
    o["push_over_weight_if_the_halo_mimics_mond"] = {str(v): float(w) for v, w in zip(y, push(y * a) / ((g**2 - (y * a) ** 2) / (8 * math.pi * G)))}
    o["push_max_J_m3"] = {n: float(push(1e8 * LAWS[n][0], n) * E.EPS_SI) for n in ("mu2D", "RAR")}
    return o


# --- the rule on real objects -----------------------------------------------------------------------------------------------------------------------

def margin(o, law="mu2D", baryon=True, r=None):
    """P - W at the test radius: the smallest Pi that puts this point in phi = 1."""
    p = E.pressure_with_baryons(o["halo"], RR, o["g"]) if baryon else E.pressure(o["halo"], RR)
    d = p - push(o["g"], law)
    return np.interp(np.log(o["rtest"] if r is None else r), np.log(RR), d)


def edge(o, law="mu2D"):
    """Last radius where W >= P with Pi = 0, and g_N / a0 there."""
    i = np.flatnonzero(push(o["g"], law) >= E.pressure_with_baryons(o["halo"], RR, o["g"]))
    return (float(RR[i[-1]]), float(o["g"][i[-1]] / LAWS[law][0])) if len(i) else (0.0, None)


def score(c, pi):
    return np.array([np.mean(c["sparc"] <= pi), np.mean(c["elliptical"] > pi), np.mean(c["cluster"] > pi)])


def best(c):
    t = np.r_[0.0, np.sort(np.concatenate(list(c.values())))]
    t = t[t >= 0]
    s = np.array([score(c, x) for x in t])
    i = int(np.argmax(s.mean(1)))
    f = s[i]
    v = "success" if f.min() >= OK["min_class"] else "partial" if f.mean() >= OK["partial_mean"] and f.min() >= OK["partial_min"] else "failure"
    return {"pi_J_m3": float(t[i] * E.EPS_SI), "pi_over_rho_lambda": float(t[i] * E.EPS_SI / RL_SI), "score": float(f.mean()), "sparc_phi1": float(f[0]), "elliptical_phi0": float(f[1]), "cluster_phi0": float(f[2]), "verdict": v}


def static():
    O = E.sparc() + E.ellipticals() + E.clusters()
    cls = ("sparc", "elliptical", "cluster")
    by = {c: [o for o in O if o["class"] == c] for c in cls}
    crit = lambda f: {c: np.array([float(f(o)) for o in by[c]]) for c in cls}  # noqa: E731
    base = crit(margin)
    out = {"counts": {c: len(by[c]) for c in cls}, "pi_zero": {"phi1_share": {c: float(np.mean(base[c] <= 0)) for c in cls}}, "best_pi": best(base)}
    ed = [edge(o) for o in by["sparc"]]
    g = np.array([e[1] for e in ed if e[1]])
    ratio = np.array([e[0] / o["rtest"] for e, o in zip(ed, by["sparc"])])
    out["pi_zero"]["edge_gN_over_a0"] = dict(zip(("p10", "median", "p90"), np.percentile(g, (10, 50, 90)).tolist()))
    out["pi_zero"]["no_bubble"] = float(np.mean([e[1] is None for e in ed]))
    out["pi_zero"]["edge_over_last_point"] = dict(zip(("p10", "median", "p90"), np.percentile(ratio, (10, 50, 90)).tolist()))
    p90 = float(np.quantile(base["sparc"], 0.9))
    out["pi_for_90_percent_of_sparc"] = {"pi_J_m3": p90 * E.EPS_SI, "pi_over_rho_lambda": p90 * E.EPS_SI / RL_SI, "elliptical_phi1": float(np.mean(base["elliptical"] <= p90)), "cluster_phi1": float(np.mean(base["cluster"] <= p90)),
                                         "cluster_phi1_at_r500": float(np.mean([margin(o, r=o["rsoft"]) <= p90 for o in by["cluster"]]))}
    out["controls"] = {"mcgaugh": {"phi1_share_pi_zero": {c: float(np.mean(v <= 0)) for c, v in crit(lambda o: margin(o, "RAR")).items()}, "best": best(crit(lambda o: margin(o, "RAR")))},
                       "pressure_without_baryons": {"phi1_share_pi_zero": {c: float(np.mean(v <= 0)) for c, v in crit(lambda o: margin(o, "mu2D", False)).items()}, "best": best(crit(lambda o: margin(o, "mu2D", False)))},
                       "clusters_at_r500": best({**base, "cluster": np.array([float(margin(o, r=o["rsoft"])) for o in by["cluster"]])})}
    # weight of the swept dust from the observed rotation curve itself, no halo model
    w, gb = [], []
    for o in by["sparc"]:
        d = np.loadtxt(os.path.join(BASE, "data", "sparc", o["name"] + "_rotmod.dat"), comments="#", ndmin=2)
        r, v = d[-1, 0], d[-1, 1]
        gn = float(np.interp(r, RR, o["g"]))
        go = v * v / r
        if go > gn:
            w.append(float(push(gn) / ((go * go - gn * gn) / (8 * math.pi * G))))
            gb.append(gn / LAWS["mu2D"][0])
    out["observed_curves"] = {"n": len(w), "push_over_weight": dict(zip(("p10", "median", "p90"), np.percentile(w, (10, 50, 90)).tolist())), "share_above_one": float(np.mean(np.array(w) >= 1)), "median_gN_over_a0": float(np.median(gb))}
    # monotone rules: a galaxy point is dominated if a cluster point has more push and less pressure
    lo, hi = Q["dominance_range_r500"]
    cp = []
    for o in by["cluster"]:
        r = np.geomspace(lo, hi, 60) * o["rsoft"]
        cp.append(np.array([np.interp(np.log(r), np.log(RR), o["g"]), np.interp(np.log(r), np.log(RR), E.pressure_with_baryons(o["halo"], RR, o["g"]))]))
    n = []
    for o in by["sparc"]:
        a, b = np.interp(np.log(o["rtest"]), np.log(RR), o["g"]), np.interp(np.log(o["rtest"]), np.log(RR), E.pressure_with_baryons(o["halo"], RR, o["g"]))
        n.append(sum(bool(np.any((c[0] >= a) & (c[1] <= b))) for c in cp))
    out["dominance"] = {"share_dominated_by_one": float(np.mean(np.array(n) >= 1)), "share_dominated_by_half": float(np.mean(np.array(n) >= 6)), "median_number_of_clusters": float(np.median(n))}
    return out


def piston(a):
    ms, vw = a
    h = E.halo(E.C15.m200(ms))
    s = sweep(ms, vw, 0.35 * h["r200"])
    t = s["table"][s["table"][:, 0] > 0]
    r, p = t.T
    gn = G * baryons(s["mb"], s["rd"], r) / r**2
    pj = np.interp(np.log(r), np.log(RR), E.pressure_with_baryons(h, RR, G * baryons(s["mb"], s["rd"], RR) / RR**2))
    x = r / h["rs"]
    gd = G * h["m200"] * E.mnfw(x) / E.mnfw(h["c"]) / r**2
    wt = ((gn + gd) ** 2 - gn**2) / (8 * math.pi * G)
    ps = np.exp(np.convolve(np.pad(np.log(np.maximum(p, 1e-9)), 4, "edge"), np.ones(9) / 9, "valid"))
    W = push(gn)
    i = np.flatnonzero((W >= ps) & (r > 2 * Q["piston"]["r_start_kpc"]))
    e = i[-1] if len(i) else None
    j = [int(np.argmin(np.abs(np.log(gn / LAWS["mu2D"][0] / y)))) for y in (1.0, 0.1, 0.01)]
    return f"{ms:.1e}|{vw:g}", {"mb": s["mb"], "m200": h["m200"], "edge_kpc": float(r[e]) if e is not None else 0.0, "edge_gN_over_a0": float(gn[e] / LAWS["mu2D"][0]) if e is not None else None,
                               "pressure_over_jeans_at_edge": float(ps[e] / pj[e]) if e is not None else None, "pressure_over_weight_at_edge": float(ps[e] / wt[e]) if e is not None else None,
                               "at_gN_over_a0": {str(y): {"r_kpc": float(r[k]), "push_over_pressure": float(W[k] / ps[k]), "pressure_over_jeans": float(ps[k] / pj[k]), "pressure_over_weight": float(ps[k] / wt[k])} for y, k in zip((1.0, 0.1, 0.01), j)},
                               "profile": {"r": r[::8].tolist(), "P_sim": ps[::8].tolist(), "P_jeans": pj[::8].tolist(), "weight": wt[::8].tolist(), "W": W[::8].tolist()}}


def main():
    o = {"script": "scripts/95_tour36_regle_action_v86.py", "static": static()}
    compile_c()
    q = Q["piston"]
    with mp.get_context("fork").Pool(2) as pool:
        o["piston"] = dict(pool.imap_unordered(piston, [(m, v) for m in q["galaxies_mstar_msun"] for v in q["wall_speeds_km_s"]], chunksize=1))
    return o


if __name__ == "__main__":
    res, fn = (checks(), OUT_C) if sys.argv[1:] == ["checks"] else (main(), OUT)
    if os.path.exists(_EXE):
        os.remove(_EXE)
    with open(fn, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    show = json.loads(json.dumps(res))
    for v in show.get("piston", {}).values():
        v.pop("profile")
    print(json.dumps(show, indent=1))
