#!/usr/bin/env python3
"""Note V89, tour 39, volet H : la matière noire faite de trous noirs nés dans la première seconde.

    python scripts/103_tour39_trous_noirs_v89.py checks    # noyau des ondes induites : cas plat (0,822 A^2) et pic étroit
    python scripts/103_tour39_trous_noirs_v89.py           # environ 2 min
Sorties : results/tour39_trous_noirs_checks_v89.json et results/tour39_trous_noirs_v89.json

Naissance : part gamma de la masse de l'horizon ; abondance par Press-Schechter (delta = 4/9 (kR)^2 zeta, filtre gaussien, seuil 0,45 à 0,65).
Ondes : Kohri et Terada 2018 (rayonnement). LISA : Robson, Cornish et Liu 2019, avec les binaires de la Galaxie.
"""
import json
import math
import os
import sys

import numpy as np
import yaml
from scipy.optimize import brentq
from scipy.special import erfc

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour39_trous_noirs_v89.json")
OUT_C = os.path.join(BASE, "results", "tour39_trous_noirs_checks_v89.json")
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    Q = yaml.safe_load(fh)["round39"]
P, B = Q["planck2018"], Q["black_holes"]
C, G, HBAR, KB = 299792458.0, 6.67430e-11, 1.054571817e-34, 1.380649e-23
MPC, AU, YR, MSUN = 3.0856775814913673e22, 1.495978707e11, 3.15576e7, 1.98841e30
GEV = 1.602176634e-10
H100 = 1e5 / MPC


def birth(m_g):
    """Temperature, age, wavenumber and energy share at birth for black holes that make all the dark matter."""
    mh = m_g * 1e-3 / B["collapse_share"]                                    # horizon mass, kg
    H = C**3 / (2 * G * mh)                                                  # M_H = (4 pi / 3) rho (c / H)^3 = c^3 / (2 G H)
    rho = 3 * H * H / (8 * math.pi * G)
    a_rad = math.pi**2 / 30 * B["g_star"] * KB**4 / (HBAR**3 * C**5)         # rho = a_rad T^4, kg/m^3
    T = (rho / a_rad) ** 0.25
    a = B["t_cmb_k"] / T * (B["g_star_s_today"] / B["g_star"]) ** (1 / 3)
    k = a * H / C
    rho_dm = P["omega_dm"] * 3 * (100 * P["h"] * 1000 / MPC) ** 2 / (8 * math.pi * G)
    return {"mass_g": m_g, "temperature_gev": T * KB / GEV, "age_s": 1 / (2 * H), "energy_share": rho_dm / a**3 / rho, "k_per_mpc": k * MPC, "frequency_hz": C * k / (2 * math.pi)}


def variance(width):
    """sigma^2 / A of the density contrast smoothed at the best radius, for a log-normal bump of unit area ; also k_peak R."""
    x = np.linspace(-6, 6, 4001) * max(width, 1e-3)
    p = np.exp(-x * x / (2 * width**2)) / (math.sqrt(2 * math.pi) * width)
    kr = np.geomspace(0.3, 6, 300)
    q = kr[:, None] * np.exp(x)[None]
    s = 3 * (np.sin(q / math.sqrt(3)) - q / math.sqrt(3) * np.cos(q / math.sqrt(3))) / (q / math.sqrt(3)) ** 3     # radiation transfer at horizon entry
    y = np.trapezoid(16 / 81 * q**4 * np.exp(-q * q) * s**2 * p, x, axis=1)
    i = int(np.argmax(y))
    return float(y[i]), float(kr[i])


def amplitude(beta, threshold, width):
    """Area A of the bump of curvature ripples needed for the share beta (Press-Schechter : beta = gamma erfc(delta_c / sqrt(2) sigma))."""
    s2, kr = variance(width)
    f = lambda ls: math.log(max(B["collapse_share"] * erfc(threshold / math.sqrt(2) / math.exp(ls)), 1e-300)) - math.log(beta)   # noqa: E731
    s = math.exp(brentq(f, math.log(threshold / 35), math.log(threshold)))
    return s * s / s2, kr


def kernel(u, v):
    d = u * u + v * v - 3
    with np.errstate(divide="ignore", invalid="ignore"):
        lg = np.log(np.abs((3 - (u + v) ** 2) / (3 - (u - v) ** 2)))
    lg = np.where(np.isfinite(lg), lg, 0.0)
    return 0.5 * (3 * d / (4 * u**3 * v**3)) ** 2 * ((-4 * u * v + d * lg) ** 2 + (math.pi * d) ** 2 * (u + v > math.sqrt(3)))


def omega_induced(kk, spec, nt=1500, ns=600, tmax=300.0):
    """Share of the energy in waves at birth, wavenumbers kk in units of the peak. Variables t = u + v - 1, s = u - v (t on log grid)."""
    c = math.sqrt(3) - 1                                                     # logarithmic singularity at t = sqrt(3) - 1
    e = np.geomspace(1e-9, c, nt // 2)
    t = np.unique(np.concatenate([np.geomspace(1e-6, c, nt // 2), c - e[e < c * 0.999], c + np.geomspace(1e-9, tmax, nt)]))
    x, w = np.polynomial.legendre.leggauss(ns)
    T, S = np.meshgrid(t, x, indexing="ij")
    u, v = (T + S + 1) / 2, (T - S + 1) / 2
    g = (T * (2 + T) * (S * S - 1) / ((1 - S + T) * (1 + S + T))) ** 2       # ((4 v^2 - (1 + v^2 - u^2)^2) / (4 u v))^2
    K = g * kernel(u, v)
    out = []
    for k in np.atleast_1d(kk):
        f = K * spec(k * u) * spec(k * v)
        out.append(4 / 24 * 0.5 * np.trapezoid(f @ w, t))                    # Omega = (1/24) x^2 P_h, P_h = 4 int, du dv = dt ds / 2
    return np.array(out)


def lisa(f):
    q, s = B["lisa"], B["lisa_confusion"]
    po = q["p_oms_m"] ** 2 * (1 + (2e-3 / f) ** 4)
    pa = q["p_acc_ms2"] ** 2 * (1 + (4e-4 / f) ** 2) * (1 + (f / 8e-3) ** 4)
    sn = 10 / (3 * q["arm_m"] ** 2) * (po + 2 * (1 + np.cos(f / q["f_star_hz"]) ** 2) * pa / (2 * np.pi * f) ** 4) * (1 + 0.6 * (f / q["f_star_hz"]) ** 2)
    sc = s["a"] * f ** (-7 / 3) * np.exp(-(f ** s["alpha"]) + s["beta"] * f * np.sin(s["kappa"] * f)) * (1 + np.tanh(s["gamma"] * (s["f_knee_hz"] - f)))
    return 2 * np.pi**2 / 3 * f**3 * (sn + sc) / H100**2                     # Omega h^2 of the noise


KG = np.geomspace(1e-4, 30, 160)
_C = {}


def shape(width):
    if width not in _C:
        spec = lambda q: np.exp(-np.log(q) ** 2 / (2 * width**2)) / (math.sqrt(2 * math.pi) * width)     # noqa: E731
        _C[width] = omega_induced(KG, spec)
    return _C[width]


def today():
    return B["omega_r_h2"] * (B["g_star"] / 3.363) * (B["g_star_s_today"] / B["g_star"]) ** (4 / 3)


def snr(f_peak, A, width):
    f = np.geomspace(2e-5, 0.5, 6000)
    w = np.exp(np.interp(np.log(f / f_peak), np.log(KG), np.log(np.maximum(shape(width), 1e-60)), left=-200, right=-200)) * A * A * today()
    return float(math.sqrt(B["lisa"]["years"] * YR * np.trapezoid((w / lisa(f)) ** 2, f))), float(w.max())


def neighbours(m_g):
    rho = B["local_density_gev_cm3"] * GEV / C**2 * 1e6                       # kg / m^3
    n = rho / (m_g * 1e-3)
    v = B["speed_km_s"] * 1000
    re = 6.371e6
    foc = 1 + (11186.0 / v) ** 2
    dn = 0.554 * n ** (-1 / 3)
    m = m_g * 1e-3
    return {"mass_g": m_g, "diameter_m": 4 * G * m / C**2, "inside_neptune_orbit": 4 / 3 * math.pi * (30.07 * AU) ** 3 * n, "mean_nearest_au": dn / AU, "inside_earth_moon_sphere_per_century": n * v * math.pi * (3.844e8) ** 2 * 100 * YR,
            "years_between_hits_on_earth": 1 / (n * v * math.pi * re**2 * foc) / YR, "lifetime_over_age_of_universe": (m_g / B["hawking_t0_g"]) ** 3, "hawking_temperature_k": HBAR * C**3 / (8 * math.pi * G * m * KB)}


def checks():
    o = {"script": "scripts/103_tour39_trous_noirs_v89.py"}
    o["flat_spectrum"] = {"value": float(omega_induced(1.0, lambda q: np.ones_like(q))[0]), "expected": 0.8222}
    w = 0.02                                                                 # narrow bump against the exact line : u = v = 1 / k
    spec = lambda q: np.exp(-np.log(q) ** 2 / (2 * w**2)) / (math.sqrt(2 * math.pi) * w)     # noqa: E731
    k = np.array([0.3, 0.6, 1.5])
    x = 1 / k
    line = 4 / 24 * ((4 * x * x - 1) / (4 * x * x)) ** 2 * kernel(x, x) * x * x
    o["narrow_bump"] = {"k": k.tolist(), "ratio_to_exact_line": (omega_induced(k, spec, 6000, 1200, 30.0) / line).tolist()}
    ae = 1 / (1 + P["z_eq"])                                                 # second route : from matter-radiation equality, radiation part only
    om = B["omega_r_h2"] * H100**2 / ae**4
    m0, a0 = 1e20, None
    q = birth(m0)
    a0 = math.sqrt(math.sqrt(om) / (C**3 / (2 * G * m0 * 1e-3 / B["collapse_share"]))) * ae * (B["g_star"] / 3.363) ** 0.25 * (B["g_star_s_today"] / B["g_star"]) ** (1 / 3)
    o["wavenumber_two_routes"] = {"direct_per_mpc": q["k_per_mpc"], "from_equality_per_mpc": a0 * C**3 / (2 * G * m0 * 1e-3 / B["collapse_share"]) / C * MPC}
    f = np.geomspace(1e-4, 0.1, 4000)
    h = lisa(f)
    o["lisa_best"] = {"omega_h2": float(h.min()), "at_hz": float(f[int(np.argmin(h))])}
    return o


def main():
    o = {"script": "scripts/103_tour39_trous_noirs_v89.py", "birth": [], "neighbours": [neighbours(m) for m in (1e17, 1e18, 1e19, 1e20, 1e21, 1e22)], "omega_today_factor": today()}
    th, wd = B["threshold"], B["width"]
    worst = None
    for m in np.geomspace(*B["window_g"], 11):
        b = birth(m)
        r = {**b, "cases": []}
        for w in wd:
            for t in th:
                A, kr = amplitude(b["energy_share"], t, w)
                fp = b["frequency_hz"] * kr                                  # peak of the ripples, R = 1 / (a H)
                s, om = snr(fp, A, w)
                c = {"width": w, "threshold": t, "amplitude": A, "over_ordinary_ripples": A / 2.1e-9, "peak_hz": fp, "omega_h2_max": om, "snr": s, "amplitude_cut_to_hide": math.sqrt(s / B["snr_min"])}
                r["cases"].append(c)
                worst = s if worst is None else min(worst, s)
        o["birth"].append(r)
    o["lowest_snr"] = worst
    o["testable"] = bool(worst >= B["snr_min"])
    b = birth(1e20)
    A, _ = amplitude(b["energy_share"], 0.55, 0.5)
    e = 1e-3
    s2, _ = variance(0.5)
    f = lambda a: erfc(0.55 / math.sqrt(2 * a * s2))                         # noqa: E731
    o["fine_tuning_dlnf_dlnA"] = float((math.log(f(A * (1 + e))) - math.log(f(A * (1 - e)))) / (2 * e))
    return o


if __name__ == "__main__":
    res, fn = (checks(), OUT_C) if sys.argv[1:] == ["checks"] else (main(), OUT)
    with open(fn, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1)[:9000])
