#!/usr/bin/env python3
"""Note V87, tour 37 : l'élan du Big Bang, l'élan des vides (timescape) et l'énergie des explosions face à l'énergie noire.

    python scripts/97_tour37_elan_v87.py checks    # formules de distance contrôlées, sans lire DESI ni les supernovas
    python scripts/97_tour37_elan_v87.py           # environ 1 min ; données hors dépôt (TOUR12_BAO, TOUR11_SN)
Sorties : results/tour37_controles_v87.json et results/tour37_elan_v87.json

Distances en unités de c / H0. Chaque modèle a au plus un paramètre ; r_d H0 / c et la magnitude absolue sont ajustés analytiquement.
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np
import yaml
from scipy.optimize import minimize_scalar

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour37_elan_v87.json")
OUT_C = os.path.join(BASE, "results", "tour37_controles_v87.json")
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    LIT = yaml.safe_load(fh)
Q = LIT["round37"]
OR = Q["radiation_h2"] / Q["h_reference"] ** 2
ZG = np.concatenate([np.linspace(0, 3, 3001), np.geomspace(3.001, 1200, 3000)])


# --- distances : D_M and D_H in units of c / H0 ----------------------------------------------------------------------------------------

def flrw(om, ok, ol, orad=OR):
    """Friedmann universe; ok is the curvature term (the momentum of the expansion)."""
    e = np.sqrt(orad * (1 + ZG) ** 4 + om * (1 + ZG) ** 3 + ok * (1 + ZG) ** 2 + ol)
    chi = np.r_[0, np.cumsum(0.5 * (1 / e[1:] + 1 / e[:-1]) * np.diff(ZG))]
    dm = np.sinh(math.sqrt(ok) * chi) / math.sqrt(ok) if ok > 1e-9 else chi
    return dm, 1 / e


def lcdm(om):
    return flrw(om, 0.0, 1 - om - OR)


def momentum(om):
    return flrw(om, 1 - om - OR, 0.0)


def milne(_=None):
    return np.sinh(np.log1p(ZG)), 1 / (1 + ZG)


def coasting(_=None):
    return np.log1p(ZG), 1 / (1 + ZG)


def timescape(f0):
    """Tracker solution of Wiltshire: void fraction f0 today, dressed distances. Times in units of 1 / H0 (dressed)."""
    hb = 2 * (2 + f0) / (4 * f0 * f0 + f0 + 4)                          # bare over dressed Hubble rate
    t0 = (2 + f0) / (3 * hb)
    t = np.geomspace(1e-7, 1, 60001) * t0
    f = 3 * f0 * hb * t / (3 * f0 * hb * t + (1 - f0) * (2 + f0))
    z = (2 + f) * f ** (1 / 3) / (3 * f0 ** (1 / 3) * hb * t) - 1
    g = 2 / ((2 + f) * t ** (2 / 3)) * t                                  # integrand in d ln t
    c = np.r_[0, np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(np.log(t)))]
    da = t ** (2 / 3) * (c[-1] - c)
    dm, dh = (1 + z) * da, 6 * t / (4 * f * f + f + 4)
    return np.interp(ZG, z[::-1], dm[::-1]), np.interp(ZG, z[::-1], dh[::-1])


MODELS = {"lcdm": (lcdm, (0.05, 0.6)), "momentum_and_matter": (momentum, (0.0, 0.6)), "momentum_milne": (milne, None), "momentum_flat": (coasting, None), "timescape": (timescape, (0.3, 0.95))}


# --- checks -------------------------------------------------------------------------------------------------------------------------------------

def closed_timescape(f0, z):
    """Closed form of the DES paper (function F of the tracker solution), against the numerical integral."""
    hb = 2 * (2 + f0) / (4 * f0 * f0 + f0 + 4)
    t0, b = (2 + f0) / (3 * hb), 2 * (1 - f0) * (2 + f0) / (9 * f0 * hb)
    k = b ** (1 / 3)
    F = lambda t: 2 * t ** (1 / 3) + k / 6 * math.log((t ** (1 / 3) + k) ** 2 / (t ** (2 / 3) - k * t ** (1 / 3) + k * k)) + k / math.sqrt(3) * math.atan((2 * t ** (1 / 3) - k) / (math.sqrt(3) * k))  # noqa: E731

    def zt(t):
        f = 3 * f0 * hb * t / (3 * f0 * hb * t + (1 - f0) * (2 + f0))
        return (2 + f) * f ** (1 / 3) / (3 * f0 ** (1 / 3) * hb * t) - 1
    from scipy.optimize import brentq
    t = brentq(lambda x: zt(x) - z, 1e-6, t0)
    return (1 + z) * t ** (2 / 3) * (F(t0) - F(t))


def checks():
    o = {"script": "scripts/97_tour37_elan_v87.py"}
    i = lambda d, z: float(np.interp(z, ZG, d))  # noqa: E731
    o["einstein_de_sitter_z1"] = i(flrw(1.0, 0.0, 0.0, 0.0)[0], 1.0) / (2 * (1 - 1 / math.sqrt(2)))
    o["open_empty_over_milne_z2"] = i(flrw(0.0, 1.0, 0.0, 0.0)[0], 2.0) / i(milne()[0], 2.0)
    o["timescape_numeric_over_closed"] = {f"{f}|{z}": i(timescape(f)[0], z) / closed_timescape(f, z) for f in (0.6, 0.76, 0.9) for z in (0.1, 1.0, 2.33)}
    o["timescape_low_z_DM_over_z_DH"] = i(timescape(0.76)[0], 0.002) / (0.002 * i(timescape(0.76)[1], 0.001))
    o["timescape_small_f_over_eds_z1"] = i(timescape(1e-4)[0], 1.0) / (2 * (1 - 1 / math.sqrt(2)))
    o["dressed_omega_m"] = {str(f): 0.5 * (1 - f) * (2 + f) for f in (0.665, 0.791)}
    return o


# --- data ------------------------------------------------------------------------------------------------------------------------------------------------

def load():
    s = importlib.util.spec_from_file_location("lk12", os.path.join(BASE, "scripts", "tour12_likelihoods.py"))
    m = importlib.util.module_from_spec(s)
    sys.modules["lk12"] = m
    s.loader.exec_module(m)
    d = os.path.join(m.BAO, "desi_bao_dr2", "desi_gaussian_bao_ALL_GCcomb_")
    r = [x.split() for x in open(d + "mean.txt", encoding="utf-8") if x.strip() and not x.startswith("#")]
    return {"z": np.array([float(x[0]) for x in r]), "y": np.array([float(x[1]) for x in r]), "q": [x[2] for x in r], "P": np.linalg.inv(np.loadtxt(d + "cov.txt")), "sn": m.Supernovae()}


def bao(d, dm, dh, cmb=False):
    """chi2 with c / (H0 r_d) fitted analytically."""
    a, b = np.interp(d["z"], ZG, dm), np.interp(d["z"], ZG, dh)
    t = np.array([(z * x * x * y) ** (1 / 3) if q.startswith("DV") else x if q.startswith("DM") else y for z, x, y, q in zip(d["z"], a, b, d["q"])])
    y, P = d["y"], d["P"]
    if cmb:
        k = Q["cmb_angle"]
        t, y = np.r_[t, np.interp(k["z_star"], ZG, dm)], np.r_[y, k["dm_star_over_rd"]]
        P = np.block([[P, np.zeros((len(P), 1))], [np.zeros((1, len(P))), np.array([[(k["dm_star_over_rd"] * k["rel_err"]) ** -2]])]])
    s = float(t @ P @ y / (t @ P @ t))
    r = y - s * t
    return float(r @ P @ r), s


def supernovae(d, dm, zmin=None):
    s = d["sn"]
    r = s.mu - 5 * np.log10((1 + s.zh) * np.interp(s.zc, ZG, dm))
    if zmin is None:
        return float(r @ s.P @ r)
    if "Pc" not in d:                                                      # sub-sample: invert the covariance, cut, invert back
        n = len(s.zc)
        z = np.load(os.path.join(os.environ.get("TOUR11_SN", "/home/claude/cosmo/sn_data/DES-Dovekie"), "covtot_inv_000.npz"), allow_pickle=False)
        P = np.zeros((n, n))
        P[np.triu_indices(n)] = z["cov"]
        P = P + P.T - np.diag(np.diag(P))
        k = np.flatnonzero(s.zc > zmin)
        W = np.linalg.inv(np.linalg.inv(P)[np.ix_(k, k)])
        o = W.sum(1)
        d["Pc"], d["kc"] = W - np.outer(o, o) / o.sum(), k
    return float(r[d["kc"]] @ d["Pc"] @ r[d["kc"]])


def total(d, D, w):
    c = 0.0
    if "bao" in w:
        c += bao(d, *D, cmb="cmb" in w)[0]
    if "sn" in w:
        c += supernovae(d, D[0], Q["zmin_control"] if "cut" in w else None)
    return c


SETS = {"official": ("bao", "sn"), "desi": ("bao",), "supernovae": ("sn",), "supernovae_cut": ("sn", "cut"), "with_cmb_angle": ("bao", "sn", "cmb")}


def fit(d, name, w):
    f, b = MODELS[name]
    if b is None:
        return {"chi2": total(d, f(), w), "param": None}
    g = np.linspace(*b, 56)
    c = np.array([total(d, f(x), w) for x in g])
    i = int(np.argmin(c))
    r = minimize_scalar(lambda x: total(d, f(x), w), bounds=(g[max(i - 1, 0)], g[min(i + 1, 55)]), method="bounded", options={"xatol": 1e-5})
    x, v = (float(r.x), float(r.fun)) if r.fun < c[i] else (float(g[i]), float(c[i]))
    s = [y for y in np.linspace(max(b[0], x - 0.08), min(b[1], x + 0.08), 161) if total(d, f(y), w) <= v + 1]
    return {"chi2": v, "param": x, "range_68": [float(min(s)), float(max(s))] if s else [x, x]}


# --- energies ---------------------------------------------------------------------------------------------------------------------------------------------------

def energies():
    """Everything in units of the critical density today, no loss by expansion (generous to the idea)."""
    h = Q["h_reference"]
    H0 = 100 * h * 1e3 / 3.0857e22
    rc = 3 * H0**2 / (8 * math.pi * 6.6743e-11)                            # kg/m^3
    mpc3 = 1.98841e30 / 3.0857e22**3 / rc                                 # Msun/Mpc^3 -> Omega
    s = LIT["round20"]["sfr"]["madau_fragos2017"]
    z = np.linspace(0, LIT["round20"]["z_start"], 20001)
    psi = s["norm"] * (1 + z) ** s["a"] / (1 + ((1 + z) / s["z0"]) ** s["b"])
    e = np.sqrt((1 - Q["omega_lambda"]) * (1 + z) ** 3 + Q["omega_lambda"])
    f = psi / ((1 + z) * H0 * e) / 3.15576e7
    stars = float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(z)))            # Msun/Mpc^3 formed
    n, m = Q["supernovae"], 1.98841e33 * 2.99792458e10**2                  # erg per Msun
    k, v = stars * n["per_msun_formed"] * n["kinetic_erg"] / m * mpc3, stars * n["per_msun_formed"] * n["neutrino_erg"] / m * mpc3
    b = Q["black_holes"]
    bh = lambda r, x: r * x / (1 - x) * mpc3  # noqa: E731
    o = {"stars_formed_msun_mpc3": stars, "omega": {"stars_all_mass": stars * mpc3, "supernova_kinetic": k, "supernova_neutrinos": v, "black_hole_accretion": bh(b["density_msun_mpc3"], b["efficiency"]),
                                                      "black_hole_accretion_max": bh(b["density_max"], b["efficiency_max"])}}
    t = k + v + o["omega"]["black_hole_accretion"]
    tm = k + v + o["omega"]["black_hole_accretion_max"]
    o["explosions_over_dark_energy"], o["explosions_max_over_dark_energy"] = t / Q["omega_lambda"], tm / Q["omega_lambda"]
    o["stars_over_dark_energy"], o["explosions_max_over_dark_matter"] = o["omega"]["stars_all_mass"] / Q["omega_lambda"], tm / Q["omega_dm"]
    r = Q["galaxy_radius_kpc"] * 3.0857e19
    push = (Q["omega_lambda"] - 0.5 * (1 - Q["omega_lambda"])) * H0**2 * r
    o["galaxy"] = {"expansion_push_m_s2": push, "over_a0": push / Q["a0_si"], "cH0_over_2pi_m_s2": 2.99792458e8 * H0 / (2 * math.pi), "cH0_over_2pi_over_a0": 2.99792458e8 * H0 / (2 * math.pi) / Q["a0_si"]}
    return o


def main():
    d = load()
    o = {"script": "scripts/97_tour37_elan_v87.py", "n": {"desi": len(d["y"]), "supernovae": len(d["sn"].zc)}, "fits": {s: {m: fit(d, m, w) for m in MODELS} for s, w in SETS.items()}}
    o["delta_chi2"] = {s: {m: v["chi2"] - f["lcdm"]["chi2"] for m, v in f.items() if m != "lcdm"} for s, f in o["fits"].items()}
    a, b = (timescape(o["fits"][s]["timescape"]["param"]) for s in ("supernovae", "desi"))
    o["timescape_cross"] = {"desi_chi2_at_supernova_best": bao(d, *a)[0], "supernova_chi2_at_desi_best_minus_best": supernovae(d, b[0]) - o["fits"]["supernovae"]["timescape"]["chi2"]}
    # where each model fails: pulls on DESI at the official best fit
    o["desi_pulls"] = {}
    for m in MODELS:
        p = o["fits"]["official"][m]["param"]
        D = MODELS[m][0](p) if p is not None else MODELS[m][0]()
        s = bao(d, *D)[1]
        x, y = np.interp(d["z"], ZG, D[0]), np.interp(d["z"], ZG, D[1])
        t = [(z * u * u * v) ** (1 / 3) if q.startswith("DV") else u if q.startswith("DM") else v for z, u, v, q in zip(d["z"], x, y, d["q"])]
        e = np.sqrt(np.diag(np.linalg.inv(d["P"])))
        o["desi_pulls"][m] = {f"{q[:2]}|{z:g}": float((k - s * v) / w) for z, q, k, v, w in zip(d["z"], d["q"], d["y"], t, e)}
    o["energies"] = energies()
    c = o["delta_chi2"]["official"]["timescape"]
    o["verdict"] = "worse" if c >= 10 else "better" if c <= -6 else "undecided"
    return o


if __name__ == "__main__":
    res, fn = (checks(), OUT_C) if sys.argv[1:] == ["checks"] else (main(), OUT)
    with open(fn, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))
