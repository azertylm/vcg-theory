#!/usr/bin/env python3
"""Note V90, tour 40, volets A et B : les deux bords de la fenêtre des trous noirs du Big Bang.

    python scripts/105_tour40_hawking_subaru_v90.py convert DOSSIER   # copie compacte des spectres de SPI (Zenodo 6505275, CC BY 4.0 ; astropy)
    python scripts/105_tour40_hawking_subaru_v90.py checks            # corps gris et taille des étoiles sur cas connus ; aucune donnée lue
    python scripts/105_tour40_hawking_subaru_v90.py                   # environ 4 min
Sorties : results/tour40_bords_checks_v90.json et results/tour40_bords_v90.json

A. Équation de Teukolsky (lumière, s = 1), G = c = hbar = M = 1. R = Delta^-1 exp(-i int K/Delta) y, d'où
   Delta y'' - 2 i K y' + (2 i omega r - 2 - lambda) y = 0. Transmission = omega / (2 k r_+) |y(r_+)|^2 / |y / r|^2 à l'infini, k = omega - m Omega_H.
B. Éclairs : n x 2 R_E u_T v intégré le long de la visée, étoiles de taille finie (disque uniforme).
"""
import json
import math
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import yaml
from scipy.integrate import solve_ivp

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour40_bords_v90.json")
OUT_C = os.path.join(BASE, "results", "tour40_bords_checks_v90.json")
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    Q = yaml.safe_load(fh)["round40"]
H, S, L = Q["hawking"], Q["subaru"], Q["local_halo"]
C, G, HBAR, KB = 299792458.0, 6.67430e-11, 1.054571817e-34, 1.380649e-23
KEV = 1.602176634e-16
KPC, MSUN, RSUN = 3.0856775814913673e19, 1.98841e30, 6.957e8


# --- A : grey-body factors of light ------------------------------------------------------------------------------------------------------

def eigen(l, m, c, s=1, n=12):
    """Separation constant A of the spin-weighted spheroidal equation, c = a omega (matrix in spherical harmonics)."""
    l0 = max(abs(m), s)
    ls = np.arange(l0, l0 + n + (l - l0))
    X = np.zeros((len(ls), len(ls)))
    for i, k in enumerate(ls):
        X[i, i] = -m * s / (k * (k + 1))
        if i:
            X[i, i - 1] = X[i - 1, i] = math.sqrt((k * k - m * m) * (k * k - s * s) / (k * k * (4 * k * k - 1)))
    M = np.diag([k * (k + 1.0) - s * (s + 1) for k in ls]) - c * c * X @ X + 2 * c * s * X
    return float(np.sort(np.linalg.eigvalsh(M))[l - l0])


def transmission(w, l, m, a, rtol=1e-8):
    """Share of an incoming wave that the hole absorbs ; negative when the spin amplifies it."""
    rp, rm = 1 + math.sqrt(1 - a * a), 1 - math.sqrt(1 - a * a)
    k = w - m * a / (2 * rp)
    if abs(k) < 1e-9:
        return 0.0
    lam = eigen(l, m, a * w) + a * a * w * w - 2 * a * m * w
    K = lambda r: (r * r + a * a) * w - a * m                                 # noqa: E731
    e = 1e-6 * rp
    y1 = (-2 + 2j * w * rp - lam) / (2j * K(rp))
    end = max(300.0, 60 / w)

    def f(x, z):
        r = rp + math.exp(x)
        D = (r - rp) * (r - rm)
        return [z[1] * (r - rp), (2j * K(r) * z[1] - (2j * w * r - 2 - lam) * z[0]) / D * (r - rp)]
    q = solve_ivp(f, (math.log(e), math.log(end - rp)), [1 + 0j + y1 * e, y1], method="DOP853", rtol=rtol, atol=1e-12)
    zin = abs(q.y[0, -1]) / end
    return w / (k * 2 * rp) / zin**2


def rw_transmission(w, l):
    """No spin, by the real Regge-Wheeler equation : an independent check."""
    f = lambda r: 1 - 2 / r                                                  # noqa: E731

    def g(x, z):
        r = 2 + math.exp(x)
        d = (r - 2) / f(r)
        return [z[1] * d, (f(r) * l * (l + 1) / r**2 - w * w) * z[0] * d]
    end = max(400.0, 100 / w)
    e = 1e-7
    q = solve_ivp(g, (math.log(e), math.log(end)), [1 + 0j, -1j * w], method="DOP853", rtol=1e-9, atol=1e-12)
    u, v = q.y[0, -1], q.y[1, -1]
    p = math.sqrt(1 - l * (l + 1) / (end * w) ** 2)
    return 1 / abs((u + 1j * v / (w * p)) / 2) ** 2 / p


def _one(arg):
    return transmission(*arg)


def spectrum(a, pool, lmax=4, n=56):
    """d2N/dt dE x hbar for one hole : energies in units of hbar c^3 / G M, photons of both helicities."""
    rp = 1 + math.sqrt(1 - a * a)
    T = math.sqrt(1 - a * a) / (4 * math.pi * rp)
    W = a / (2 * rp)
    w = np.geomspace(0.01, 1.6 if a == 0 else 2.6, n)
    jobs, tag = [], []
    for l in range(1, lmax + 1):
        for m in ([0] if a == 0 else range(-l, l + 1)):
            jobs += [(float(x), l, m, a) for x in w]
            tag.append((l, m))
    g = np.array(pool.map(_one, jobs, chunksize=8)).reshape(len(tag), n)
    out = np.zeros(n)
    for (l, m), t in zip(tag, g):
        out += (2 * l + 1 if a == 0 else 1) * t / np.expm1((w - m * W) / T)
    return w, 2 * out / (2 * math.pi)


def photon_rate(E_kev, M_g, spec):
    """Photons per second and per keV from one hole of M_g grams."""
    w, n = spec
    u = HBAR * C**3 / (G * M_g * 1e-3) / KEV                                 # keV per unit of omega
    lo = np.log(np.maximum(n, 1e-300))
    x = np.log(np.asarray(E_kev, float) / u)
    s = (lo[1] - lo[0]) / math.log(w[1] / w[0])
    y = np.where(x < math.log(w[0]), lo[0] + s * (x - math.log(w[0])), np.interp(x, np.log(w), lo, right=-700))
    return np.exp(y) * KEV / HBAR


def d_factor(rs=9.98, rho_s=2.2e-24, lim=47.5):
    """int over |l|, |b| < 47.5 degrees of the column of dark matter, g/cm^2 sr (halo of Berteaud et al. 2022)."""
    R0 = L["sun_kpc"]
    ll, bb = (np.radians((np.arange(-lim, lim, 0.5) + 0.25)),) * 2
    ll, bb = np.meshgrid(ll, bb, indexing="ij")
    cs = np.cos(ll) * np.cos(bb)
    s = np.concatenate([np.linspace(0, 6, 60), np.linspace(6, 11, 400)[1:], np.geomspace(11, 200, 80)[1:]])
    col = np.zeros_like(cs)
    prev = None
    for i, x in enumerate(s):
        r = np.maximum(np.sqrt(R0**2 + x * x - 2 * R0 * x * cs), 1e-3) / rs
        v = rho_s / (r * (1 + r) ** 2)
        if i:
            col += 0.5 * (v + prev) * (x - s[i - 1]) * KPC * 100
        prev = v
    return float(np.sum(col * np.cos(bb)) * math.radians(0.5) ** 2)


def convert(folder):
    from astropy.io import fits
    h = fits.open(os.path.join(folder, "spec_0030-8000keV_NFW.fits.gz"))["SPECTRUM"].data
    r = fits.open(os.path.join(folder, "spectral_response_0030-8000keV.rmf.fits.gz"))
    m, e = r["MATRIX"].data if "MATRIX" in r else r[2].data, r["EBOUNDS"].data
    A = np.zeros((len(m), len(e)))
    for i, x in enumerate(m):
        k, nc, fc = 0, np.atleast_1d(x["N_CHAN"]), np.atleast_1d(x["F_CHAN"])
        for f, c in zip(fc, nc):
            A[i, int(f):int(f) + int(c)] = np.asarray(x["MATRIX"])[k:k + int(c)]
            k += int(c)
    np.savez_compressed(os.path.join(BASE, H["spi_file"]), rate=np.array(h["RATE"], float), err=np.array(h["STAT_ERR"], float), e_lo=np.array(m["ENERG_LO"], float), e_hi=np.array(m["ENERG_HI"], float), response=A, b_lo=np.array(e["E_MIN"], float), b_hi=np.array(e["E_MAX"], float))


def hawking(pool):
    z = np.load(os.path.join(BASE, H["spi_file"]))
    D = d_factor()
    e = np.sqrt(z["e_lo"] * z["e_hi"])
    dE = z["e_hi"] - z["e_lo"]
    o = {"d_factor_g_cm2_sr": D, "spins": {}}
    for a in H["spins"]:
        sp = spectrum(a, pool)
        r = {"photon_power": float(np.trapezoid(sp[0] * sp[1], sp[0]))}
        M = np.geomspace(3e16, 5e18, 60)
        f95, best = [], []
        for m in M:
            fl = photon_rate(e, m, sp) * D / (4 * math.pi * m)                # photons / cm^2 / s / keV for f = 1
            p = (fl * dE) @ z["response"]
            iv = 1 / z["err"] ** 2
            s2 = 1 / np.sum(p * p * iv)
            b = float(np.sum(p * z["rate"] * iv) * s2)
            best.append(b)
            f95.append(max(b, 0) + 1.645 * math.sqrt(s2))
        f95 = np.array(f95)
        i = int(np.argmax(f95 > 1))
        r["m_min_g"] = float(np.exp(np.interp(0, np.log(f95[i - 1:i + 1]), np.log(M[i - 1:i + 1])))) if i else None
        r["f95"] = {f"{m:.2e}": float(f) for m, f in zip(M[::6], f95[::6])}
        r["best_f"] = {f"{m:.2e}": float(f) for m, f in zip(M[::6], best[::6])}
        r["horizon_temperature_kev_at_1e17_g"] = HBAR * C**3 / (G * 1e14) / KEV * math.sqrt(1 - a * a) / (4 * math.pi * (1 + math.sqrt(1 - a * a)))
        o["spins"][str(a)] = r
    o["spin_gain"] = o["spins"]["0.9"]["m_min_g"] / o["spins"]["0.0"]["m_min_g"]
    o["bins"] = {"kev": np.sqrt(z["b_lo"] * z["b_hi"]).tolist(), "rate_over_error": (z["rate"] / z["err"]).tolist()}
    return o


# --- B : Subaru towards Andromeda ----------------------------------------------------------------------------------------------------------

def amp_point(u):
    return (u * u + 2) / (u * np.sqrt(u * u + 4))


def amp_disc(u, rho, n=60):
    """Magnification of a uniform disc of radius rho (Einstein units) at distance u."""
    if rho < 1e-3:
        return float(amp_point(u))
    x, w = np.polynomial.legendre.leggauss(n)
    r = rho * np.sqrt((x + 1) / 2)                                           # equal areas
    t = (np.arange(n) + 0.5) * math.pi / n
    R, T = np.meshgrid(r, t, indexing="ij")
    d = np.sqrt(np.maximum(R * R + u * u - 2 * R * u * np.cos(T), 1e-12))
    return float((w / 2) @ amp_point(d).mean(1))


_U = None


def u_table():
    """Largest impact parameter with amplification above the threshold, as a function of the source size rho."""
    global _U
    if _U is None:
        from scipy.optimize import brentq
        rho = np.concatenate([[0.0], np.geomspace(0.01, 3.0, 60)])
        u = []
        for p in rho:
            g = lambda x, p=p: amp_disc(x, p) - S["amplification"]           # noqa: E731
            u.append(brentq(g, 1e-6, 4.0) if g(1e-6) > 0 else 0.0)
        _U = rho, np.array(u)
    return _U


def wave_peak(M_g):
    """Largest amplification of a point source allowed by diffraction, pi w / (1 - exp(-pi w)), w = 8 pi G M / lambda c^2."""
    w = 8 * math.pi * G * M_g * 1e-3 / (S["wavelength_m"] * C**2)
    return math.pi * w / -math.expm1(-math.pi * w)


def events(M_g, radii, eff, wave=False):
    if wave and wave_peak(M_g) < S["amplification"]:
        return 0.0
    m, Ds = M_g * 1e-3, S["distance_kpc"]
    l, b = np.radians(S["l_b_deg"])
    x = np.concatenate([np.geomspace(1e-4, 0.5, 200), 1 - np.geomspace(0.5, 1e-5, 260)[1:]])
    d = x * Ds
    r_mw = np.sqrt(L["sun_kpc"] ** 2 + d * d - 2 * L["sun_kpc"] * d * math.cos(l) * math.cos(b)) / L["r_s_kpc"]
    q = L["sun_kpc"] / L["r_s_kpc"]
    rho0 = L["density_gev_cm3"] * 1.78266192e-27 * 1e6 * q * (1 + q) ** 2
    A = S["andromeda"]
    r_a = np.hypot(Ds - d, S["impact_kpc"]) / A["r_s_kpc"]
    halos = [(rho0 / (r_mw * (1 + r_mw) ** 2), L["v_circ_km_s"]), (A["rho_s_msun_kpc3"] * MSUN / KPC**3 / (r_a * (1 + r_a) ** 2), A["v_circ_km_s"])]
    RE = np.sqrt(4 * G * m / C**2 * d * (1 - x) * KPC)
    lo, hi = radii
    Rs = np.array([lo]) if lo == hi else np.geomspace(lo, hi, 9)
    rt, ut = u_table()
    tot = 0.0
    for R in Rs:
        u = np.interp(R * RSUN * x / RE, rt, ut, right=0.0)
        for rho, vc in halos:
            v = math.sqrt(math.pi / 2) * vc / math.sqrt(2) * 1000            # mean speed across the line of sight
            th = 2 * u * RE / v / 3600                                        # duration, hours
            ok = (th > S["duration_hours"][0]) & (th < S["duration_hours"][1])
            tot += np.trapezoid(rho / m * 2 * RE * u * v * ok, d * KPC) / len(Rs)
    return float(tot * sum(S["stars_millions"]) * 1e6 * S["hours"] * 3600 * eff)


def subaru():
    M = np.geomspace(1e21, 1e27, 121)
    o = {}
    e = S["efficiency"]
    for k, (rad, eff, w) in {"official": ("official", "official", False), "with_diffraction": ("official", "official", True), "stars_2_to_5": ("small", "official", False), "stars_of_one_sun": ("one", "official", False), "efficiency_0.3": ("official", "low", False), "efficiency_0.7": ("official", "high", False)}.items():
        n = np.array([events(m, S["radii_rsun"][rad], e[eff], w) for m in M])
        i = int(np.argmax(n > S["events_95"]))
        t = {"m_max_g": float(np.exp(np.interp(math.log(S["events_95"]), np.log(np.maximum(n[i - 1:i + 1], 1e-12)), np.log(M[i - 1:i + 1])))), "largest_number": float(n.max()), "at_g": float(M[int(np.argmax(n))])}
        if k == "official":
            t["events"] = {f"{m:.1e}": float(x) for m, x in zip(M[::10], n[::10])}
        o[k] = t
    return o


def checks():
    o = {"script": "scripts/105_tour40_hawking_subaru_v90.py"}
    with mp.get_context("fork").Pool(2) as p:
        s = spectrum(0.0, p, n=70)
        o["photon_power_no_spin"] = {"value": float(np.trapezoid(s[0] * s[1], s[0])), "expected": H["page_photon_power"]}
        w = np.linspace(0.30, 0.499, 60)
        a = 0.9999
        g = np.array(p.map(_one, [(float(x), 1, 1, a) for x in w * 2 * a / (2 * (1 + math.sqrt(1 - a * a)))]))
        o["largest_amplification_extreme_spin"] = {"value": float(-g.min()), "expected": H["superradiance_max"]}
    o["two_equations_agree"] = [transmission(x, l, 0, 0.0) / rw_transmission(x, l) for x, l in ((0.1, 1), (0.25, 1), (0.4, 1), (0.4, 2))]
    o["eigenvalue_small_c"] = {"value": eigen(1, 1, 0.01), "expected": 0.0 - 2 * 0.01 * 0.5}
    o["disc_centre"] = {"value": amp_disc(1e-6, 1.0), "expected": math.sqrt(5.0)}
    o["threshold_point_source"] = {"u": float(u_table()[1][0]), "expected": 1.0}
    o["largest_star_size"] = {"rho": float(u_table()[0][np.nonzero(u_table()[1])[0][-1]]), "expected_below": 2 / math.sqrt(S["amplification"] ** 2 - 1)}
    return o


def main():
    with mp.get_context("fork").Pool(2) as p:
        o = {"script": "scripts/105_tour40_hawking_subaru_v90.py", "hawking": hawking(p)}
    o["subaru"] = subaru()
    lo, hi = o["hawking"]["spins"]["0.0"]["m_min_g"], o["subaru"]["official"]["m_max_g"]
    a, b = 1e17, 1e22
    o["open_decades_1e17_to_1e22"] = math.log10(min(hi, b) / max(lo, a))
    o["open_decades_total"] = math.log10(hi / lo)
    return o


if __name__ == "__main__":
    if sys.argv[1:2] == ["convert"]:
        convert(sys.argv[2])
        sys.exit()
    res, fn = (checks(), OUT_C) if sys.argv[1:] == ["checks"] else (main(), OUT)
    with open(fn, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))
