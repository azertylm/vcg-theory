#!/usr/bin/env python3
"""Note V44, tour 14, volet 1 : six naines sphéroïdales de la Voie lactée en phase phi = 1 (section 28).

    python scripts/44_tour14_naines_v44.py        # environ 3 min
Sortie : results/tour14_naines_v44.json

Prédiction : solveur du tour 10 (script 32), sphère de Plummer dans un champ externe uniforme, QUMOND, dispersion globale par
le théorème du viriel (indépendante de l'anisotropie). Nuisances de Gemini : Upsilon_V, facteur d'anisotropie, V_MW commune,
distance. chi2 = résidu + a priori, minimisé.
"""
import csv
import importlib.util
import json
import math
import os

import numpy as np
import yaml
from scipy.interpolate import RectBivariateSpline
from scipy.optimize import brentq
from scipy.stats import chi2 as CHI2
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour14_naines_v44.json")


def _load(name, file):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", file))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


F = _load("filtre32", "32_tour10_filtre_amas_v44.py")
K = _load("kids42", "42_tour13_kids_v44.py")
AU = F.audit
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    R14 = yaml.safe_load(fh)["round14"]
P = R14["dwarfs"]
KPC = 1e3 * F.PC
UPS = np.geomspace(*P["upsilon_v"]["bounds"], 7)
GEXT = np.geomspace(1e-12, 5e-11, 13)
NU2D, EXT2D = AU.nu2d, AU.external_field


def nu_mcgaugh(y):
    return 1 / -np.expm1(-np.sqrt(np.asarray(y, float)))


def external(nu):
    """(g_N,ext / a0, nu, d nu / d ln y) from the true external field, for any nu."""
    def f(g, a0):
        x = g / a0
        y = math.exp(brentq(lambda t: math.exp(t) * float(nu(math.exp(t))) - x, -40, 10, xtol=1e-13))
        h = 1e-5
        return y, float(nu(y)), (float(nu(y * (1 + h))) - float(nu(y * (1 - h)))) / (2 * h)
    return f


LAWS = {"mu2D_0.77": (NU2D, EXT2D, F.A0), "mu2D_1.20": (NU2D, EXT2D, float(R14["mcgaugh_a0"])),
        "McGaugh_1.20": (nu_mcgaugh, external(nu_mcgaugh), float(R14["mcgaugh_a0"]))}


def dwarfs():
    with open(os.path.join(BASE, P["file"]), encoding="utf-8") as f:
        rows = list(csv.DictReader(x for x in f if x[0] != "#"))
    return {r["key"]: {"name": r["name"], "L": 10 ** (0.4 * (P["sun_mv"] - float(r["M_V"]))), "a": float(r["rhalf_sph_physical"]) * F.PC,
                       "d": float(r["distance_gc"]), "s": float(r["vlos_sigma"]), "e": (float(r["vlos_sigma_em"]), float(r["vlos_sigma_ep"]))} for r in rows}


def g_ext(v, d):
    return (v * 1e3) ** 2 / (d * KPC)


def sigma(mass, a, g, law="mu2D_0.77", xi=0.0, **kw):
    AU.nu2d, AU.external_field, a0 = LAWS[law]
    try:
        return F.sigma_los(mass * F.GMSUN, a, xi, g, a0, **{"n": 4000, "lmax": 8, "nang": 48, **kw})
    finally:
        AU.nu2d, AU.external_field = NU2D, EXT2D


def surface(w, law, xi=0.0):
    """ln sigma(ln Upsilon, ln g_ext) of one dwarf."""
    z = [[math.log(sigma(u * w["L"], w["a"], g, law, xi)) for g in GEXT] for u in UPS]
    return RectBivariateSpline(np.log(UPS), np.log(GEXT), np.array(z), kx=3, ky=3)


VG = np.arange(60.0, 300.1, 1.0)
UG = np.linspace(*np.log(P["upsilon_v"]["bounds"]), 121)
DG = np.linspace(-0.4, 0.4, 41)


def chi2_of_v(w, sf, obs, err):
    """Residual + priors on Upsilon, anisotropy and distance, minimised, for every V_MW of VG (the V_MW prior is not included)."""
    pu = ((UG - math.log(P["upsilon_v"]["median"])) / (P["upsilon_v"]["sigma_dex"] * math.log(10))) ** 2
    pd = (DG / P["distance_relative_error"]) ** 2
    sa = P["anisotropy_factor"][1]
    out, arg = np.zeros(len(VG)), []
    for i, v in enumerate(VG):
        g = np.log(g_ext(v, w["d"] * (1 + DG)))
        o = np.argsort(g)
        s = np.exp(sf(UG, g[o]))[:, np.argsort(o)]
        e = np.where(s > obs, err[1], err[0])
        c = (obs - s) ** 2 / (e**2 + (sa * s) ** 2) + pu[:, None] + pd[None]
        j = np.unravel_index(c.argmin(), c.shape)
        out[i] = c[j]
        e = e[j]
        f = 1 + (obs - s[j]) * s[j] / (e**2 / sa**2 + s[j] ** 2)
        arg.append((float(np.exp(UG[j[0]])), float(DG[j[1]]), float(s[j]), float(f)))
    return out, arg


PV = ((VG - P["v_mw_kms"][0]) / P["v_mw_kms"][1]) ** 2


def score(W, law, xi=0.0, sig=None, surf=None):
    out = {"dwarfs": {}}
    tab = {}
    for k, w in W.items():
        obs, err = (w["s"], w["e"]) if sig is None else (sig[k][0], (sig[k][1],) * 2)
        sf = surf[k] if surf else surface(w, law, xi)
        c, arg = chi2_of_v(w, sf, obs, err)
        tab[k] = (c, arg)
        i = int((c + PV).argmin())
        s0 = float(np.exp(sf(math.log(P["upsilon_v"]["median"]), math.log(g_ext(P["v_mw_kms"][0], w["d"])))[0, 0]))
        out["dwarfs"][k] = {"name": w["name"], "sigma_obs": obs, "sigma_nominal": s0, "chi2": float((c + PV)[i]), "tension": math.sqrt((c + PV)[i]), "V_MW": float(VG[i]),
                            "upsilon": arg[i][0], "sigma_best_times_f": arg[i][2] * arg[i][3], "f_anis": arg[i][3]}
    for lab, keys in (("five", P["main_sample"]), ("six", P["main_sample"] + P["secondary"])):
        tot = sum(tab[k][0] for k in keys) + PV
        i = int(tot.argmin())
        n = len(keys)
        out[lab] = {"chi2": float(tot[i]), "dof": n, "p": float(CHI2.sf(tot[i], n)), "sigma_equiv": float(norm.isf(CHI2.sf(tot[i], n) / 2)), "V_MW": float(VG[i]),
                    "upsilon": {k: tab[k][1][i][0] for k in keys}, "share": {k: float(tab[k][0][i]) for k in keys},
                    "n_above_3sigma": int(sum(out["dwarfs"][k]["tension"] >= 3 for k in keys))}
    return out


def nfw_mass_needed(w):
    """M200 (Dutton and Maccio 2014 concentration, z = 0) giving the observed dispersion with the stars, for sigma and its error bars; phi = 0."""
    a = w["a"] / KPC
    r = np.geomspace(1e-4, 200, 6000) * a
    rho = 4 * math.pi * r**3 * 3 / (4 * math.pi * a**3) * (1 + (r / a) ** 2) ** -2.5
    ms = P["upsilon_v"]["median"] * w["L"]

    def s(lm):
        m = ms * r**3 / (r * r + a * a) ** 1.5 + K.m_nfw(r, lm)
        return math.sqrt(np.trapezoid(rho * K.G * m / r, np.log(r)) / 3)
    lim = (6.0, 12.5)
    solve = lambda x: brentq(lambda lm: s(lm) - x, *lim) if s(lim[0]) < x < s(lim[1]) else (lim[0] if x <= s(lim[0]) else lim[1])  # noqa: E731
    lo, mid, hi = (solve(x) for x in (w["s"] - w["e"][0], w["s"], w["s"] + w["e"][1]))
    return {"log10_m200": mid, "range": [lo, hi], "sigma_stars_only": math.sqrt(np.trapezoid(rho * K.G * ms * r**2 / (r * r + a * a) ** 1.5, np.log(r)) / 3)}


def upsilon_needed(w, law):
    """Upsilon_V giving the observed dispersion with V_MW = 175 km/s and f = 1 (no prior, no bound)."""
    g = g_ext(P["v_mw_kms"][0], w["d"])
    f = lambda t: sigma(math.exp(t) * w["L"], w["a"], g, law) - w["s"]  # noqa: E731
    return math.exp(brentq(f, math.log(0.05), math.log(500), xtol=1e-3))


def no_external_field(W, law):
    """Added after the results: the most favourable case for the law, no external field at all."""
    out, tot = {}, 0.0
    pu = ((UG - math.log(P["upsilon_v"]["median"])) / (P["upsilon_v"]["sigma_dex"] * math.log(10))) ** 2
    for k, w in W.items():
        s = np.exp(np.interp(UG, np.log(UPS), [math.log(sigma(u * w["L"], w["a"], 1e-15, law)) for u in UPS]))
        e = np.where(s > w["s"], w["e"][1], w["e"][0])
        c = float(((w["s"] - s) ** 2 / (e**2 + (P["anisotropy_factor"][1] * s) ** 2) + pu).min())
        out[k] = math.sqrt(c)
        tot += c if k in P["main_sample"] else 0
    return {"tension": out, "chi2_five": tot}


def main():
    W = dwarfs()
    out = {"script": "scripts/44_tour14_naines_v44.py", "a0": F.A0}
    w = W["draco_1"]
    m, g = 2 * w["L"], g_ext(175, w["d"])
    fine, base = sigma(m, w["a"], g, n=8000, lmax=12, nang=72), sigma(m, w["a"], g)
    out["checks"] = {"grid_draco": base / fine - 1}
    out["scores"] = {}
    surf = {}
    for law in LAWS:
        surf[law] = {k: surface(x, law) for k, x in W.items()}
        out["scores"][law] = score(W, law, surf=surf[law])
    out["scores"]["mu2D_0.77_sigma_V30.4"] = score(W, "mu2D_0.77", sig=P["sigma_v304"], surf=surf["mu2D_0.77"])
    # filter xi and AQUAL, at Upsilon = 2 and V_MW = 175 km/s
    out["filter"], out["aqual"] = {}, {}
    for k, x in W.items():
        g, m = g_ext(P["v_mw_kms"][0], x["d"]), P["upsilon_v"]["median"] * x["L"]
        s0 = sigma(m, x["a"], g)
        sn = sigma(m, x["a"], g, newton=True)
        out["filter"][k] = {"newton": sn, "xi_0": s0, "change_9.5_kau": sigma(m, x["a"], g, xi=9.5 * F.KAU) / s0 - 1, "change_40_pc": sigma(m, x["a"], g, xi=40 * F.PC) / s0 - 1}
        ye, ne, sl = EXT2D(g, F.A0)
        X = g / F.A0
        h = 1e-5
        L = (math.log(AU.mu2d(X * (1 + h))) - math.log(AU.mu2d(X * (1 - h)))) / (2 * h)
        out["aqual"][k] = {"g_ext_over_a0": X, "g_int_over_a0": float((s0 * 1e3) ** 2 * 3 / x["a"] / F.A0), "sigma_QUMOND_limit": sn * math.sqrt(ne + sl / 3),
                           "sigma_AQUAL_limit": sn * math.sqrt(math.atan(math.sqrt(L)) / math.sqrt(L) / float(AU.mu2d(X))),
                           "sigma_isolated": sigma(m, x["a"], 1e-15)}
    out["upsilon_needed"] = {law: {k: upsilon_needed(x, law) for k, x in W.items()} for law in ("mu2D_0.77", "McGaugh_1.20")}
    out["no_external_field"] = {law: no_external_field(W, law) for law in ("mu2D_0.77", "McGaugh_1.20")}
    out["phi0_halo"] = {k: nfw_mass_needed(x) for k, x in W.items()}
    s = out["scores"]["mu2D_0.77"]["five"]
    q = out["scores"]["McGaugh_1.20"]["five"]
    T = R14["thresholds_gemini"]
    out["rules"] = {"refuted": bool(s["chi2"] >= T["chi2_refute_5"] and s["n_above_3sigma"] >= T["n_dwarfs_3sigma"]), "survives": bool(s["chi2"] <= T["chi2_survive_5"]),
                    "mcgaugh_refuted": bool(q["chi2"] >= T["chi2_refute_5"] and q["n_above_3sigma"] >= T["n_dwarfs_3sigma"]),
                    "phi0_halos_outside_1e8_1e11": int(sum(not 8 <= out["phi0_halo"][k]["log10_m200"] <= 11 for k in P["main_sample"]))}
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(o["checks"])
    for law, s in o["scores"].items():
        print(law, {v["name"]: (round(v["sigma_nominal"], 2), v["sigma_obs"], round(v["tension"], 2), round(v["upsilon"], 2), v["V_MW"], round(v["f_anis"], 2)) for v in s["dwarfs"].values()})
        for n in ("five", "six"):
            print("   ", n, {a: (round(b, 6) if isinstance(b, float) else b) for a, b in s[n].items()})
    for k in ("filter", "aqual", "upsilon_needed", "no_external_field", "phi0_halo", "rules"):
        print(k, json.dumps(o[k]))
