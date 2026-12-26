#!/usr/bin/env python3
"""Note V44, tour 15, étape 2 : les règles calées par le script 46, appliquées une seule fois aux satellites d'Andromède (section 30).

    python scripts/47_tour15_andromede_v44.py        # environ 10 min
Entrée : results/tour15_calage_v44.json (seuils figés, commit 89d31fd)        Sortie : results/tour15_andromede_v44.json

phi = 1 : mu_2D en QUMOND avec le champ externe d'Andromède (solveur du tour 10, script 32), nuisances du tour 14.
phi = 0 : halo NFW prédit (Moster et al. 2013 avec dispersion, Dutton et Maccio 2014 avec dispersion) et étoiles.
Même vraisemblance, même Upsilon_V et même facteur d'anisotropie dans les deux phases ; évidences intégrées sur grille.
"""
import csv
import importlib.util
import json
import math
import os
from multiprocessing import Pool

import numpy as np
from scipy.interpolate import RectBivariateSpline
from scipy.stats import chi2 as CHI2
from scipy.stats import fisher_exact

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour15_andromede_v44.json")
_s = importlib.util.spec_from_file_location("regles46", os.path.join(BASE, "scripts", "46_tour15_regles_v44.py"))
C = importlib.util.module_from_spec(_s)
_s.loader.exec_module(C)
N, K, P, R15 = C.N, C.K, C.N.P, C.R15
A = R15["andromeda"]
V0, SV = A["v_m31_kms"]
N.VG = VG = np.arange(20.0, 340.1, 2.0)      # first pass: from 100 km/s, the lower edge was reached (see section 31)
N.PV = PV = ((VG - V0) / SV) ** 2
UG, DG = N.UG, N.DG
SA = P["anisotropy_factor"][1]
LN10 = math.log(10)
PU = ((UG - math.log(P["upsilon_v"]["median"])) / (P["upsilon_v"]["sigma_dex"] * LN10)) ** 2
WU = np.exp(-PU / 2) / np.exp(-PU / 2).sum()
TG = np.linspace(-4, 4, 41)                      # standard normal deviates
WT = np.exp(-TG**2 / 2) / np.exp(-TG**2 / 2).sum()
SC = K.DM["scatter_dex"]
SM = K.MO["scatter_dex"]
LAWS = ("mu2D_0.77", "McGaugh_1.20")


def satellites():
    with open(os.path.join(BASE, A["file"]), encoding="utf-8") as f:
        rows = list(csv.DictReader(x for x in f if x[0] != "#"))
    out = {}
    for r in rows:
        if r["key"] in A["excluded"] or r["name"].lower() in A["excluded"] or r["vlos_sigma_ul"] or not (r["vlos_sigma"] and r["vlos_sigma_em"] and r["M_V"] and r["rhalf_sph_physical"] and r["distance_m31"]):
            continue
        d = float(r["distance_m31"])
        out[r["key"]] = {"name": r["name"], "L": 10 ** (0.4 * (P["sun_mv"] - float(r["M_V"]))), "a": float(r["rhalf_sph_physical"]) * N.F.PC, "d": d, "s": float(r["vlos_sigma"]),
                         "e": (float(r["vlos_sigma_em"]), float(r["vlos_sigma_ep"])), "mhi": 10 ** float(r["mass_HI"]) if r["mass_HI"] else 0.0,
                         "dlos": [float(r["distance"]), float(r["distance_em"] or 0), float(r["distance_ep"] or 0)]}
    return out, len(rows)


def _surface(arg):
    """ln sigma(ln Upsilon, ln g_ext) of one satellite, on its own range of external field."""
    w, law = arg
    g = np.geomspace(N.g_ext(VG[0], w["d"] * 1.4), N.g_ext(VG[-1], w["d"] * 0.6), 19)
    return np.log(g), [[math.log(N.sigma(u * w["L"], w["a"], x, law)) for x in g] for u in N.UPS]


def surfaces(W, law):
    with Pool(2) as p:
        t = p.map(_surface, [(w, law) for w in W.values()], chunksize=1)
    return {k: RectBivariateSpline(np.log(N.UPS), g, np.array(z), kx=3, ky=3) for k, (g, z) in zip(W, t)}


def lnlike(s, w):
    """Split normal, the anisotropy factor being marginalised in quadrature."""
    lo, hi = (np.sqrt(e**2 + (SA * s) ** 2) for e in w["e"])
    return 0.5 * math.log(2 / math.pi) - np.log(lo + hi) - 0.5 * ((w["s"] - s) / np.where(s > w["s"], hi, lo)) ** 2


def lnz1(w, sf, rel=None):
    """ln evidence in phi = 1 for every V_M31 of VG (marginalised over Upsilon and distance)."""
    wd = np.exp(-0.5 * (DG / (rel or P["distance_relative_error"])) ** 2)
    wd /= wd.sum()
    out = []
    for v in VG:
        g = np.log(N.g_ext(v, w["d"] * (1 + DG)))
        o = np.argsort(g)
        s = np.exp(sf(UG, g[o]))[:, np.argsort(o)]
        out.append(math.log(float((np.exp(lnlike(s, w)) * WU[:, None] * wd[None]).sum())))
    return np.array(out)


def halo_dispersion(w, mode):
    """sigma (Upsilon, halo-mass deviate, concentration deviate) in phi = 0: stars + NFW halo, virial theorem."""
    a = w["a"] / N.KPC
    r = np.geomspace(1e-4, 200, 3000) * a
    rho = 3 / a**3 * r**3 * (1 + (r / a) ** 2) ** -2.5
    W = rho * K.G / r
    st = np.trapezoid(W * r**3 / (r * r + a * a) ** 1.5, np.log(r)) / 3
    lms = np.linspace(7.8, 13.5, 58)
    tab = np.array([[np.trapezoid(W * K.m_nfw(r, x, 10 ** (SC * t)), np.log(r)) / 3 for t in TG] for x in lms])
    lstar = np.log10(np.exp(UG) * w["L"])
    if mode == "published":
        grid = np.linspace(lstar.min() - 0.7, lstar.max() + 0.7, 80)
        lm = np.interp(lstar[:, None] + SM * TG[None], grid, [K.log_m200(x) for x in grid])
    else:
        lm = np.array([K.log_m200(x) for x in lstar])[:, None] + 0.4 * TG[None]
    lt = np.log(tab)
    h = np.stack([np.interp(lm, lms, lt[:, j]) for j in range(len(TG))], axis=-1)
    return np.sqrt(np.exp(h) + st * (np.exp(UG) * w["L"])[:, None, None])


def phase0(w, mode):
    s = halo_dispersion(w, mode)
    p = WU[:, None, None] * WT[None, :, None] * WT[None, None, :]
    e = np.where(s > w["s"], w["e"][1], w["e"][0])
    c = (w["s"] - s) ** 2 / (e**2 + (SA * s) ** 2) + PU[:, None, None] + (TG**2)[None, :, None] + (TG**2)[None, None, :]
    i = len(UG) // 2
    j = int(np.abs(UG - math.log(P["upsilon_v"]["median"])).argmin())
    return {"lnZ": math.log(float((np.exp(lnlike(s, w)) * p).sum())), "sigma_nominal": float(s[j, 20, 20]), "tension": math.sqrt(float(c.min())), "i": i}


def shared(z1, keys):
    """ln of the integral over the common V_M31 of the product of the phi = 1 evidences."""
    if not keys:
        return 0.0
    t = sum(z1[k] for k in keys) - PV / 2 - math.log(np.exp(-PV / 2).sum())
    return float(t.max() + math.log(np.exp(t - t.max()).sum()))


def chi2_set(W, surf, keys):
    if not keys:
        return {"chi2": 0.0, "n": 0}
    tab = {k: N.chi2_of_v(W[k], surf[k], W[k]["s"], W[k]["e"])[0] for k in keys}
    tot = sum(tab.values()) + PV
    i = int(tot.argmin())
    return {"chi2": float(tot[i]), "n": len(keys), "per_n": float(tot[i]) / len(keys), "p": float(CHI2.sf(tot[i], len(keys))), "V_M31": float(VG[i]), "share": {k: float(tab[k][i]) for k in keys}}


def main():
    W, nrows = satellites()
    keys = list(W)
    cal = json.load(open(C.OUT, encoding="utf-8"))
    objs = [{**C.obj(w["name"], "m31", C.UPS * w["L"], w["mhi"], w["a"] / N.KPC, N.g_ext(V0, w["d"])), "key": k, "L_V": w["L"]} for k, w in W.items()]
    out = {"script": "scripts/47_tour15_andromede_v44.py", "rows": nrows, "n": len(W), "satellites": {}}
    surf = {law: surfaces(W, law) for law in LAWS}
    z1 = {law: {k: lnz1(W[k], surf[law][k]) for k in keys} for law in LAWS}
    z0 = {m: {k: phase0(W[k], m) for k in keys} for m in ("published", "0.4dex")}
    one = {k: chi2_set(W, surf["mu2D_0.77"], [k]) for k in keys}
    for o in objs:
        k, w = o["key"], W[o["key"]]
        s1 = math.exp(float(surf["mu2D_0.77"][k](math.log(C.UPS), math.log(o["g_ext"]))[0, 0]))
        out["satellites"][k] = {**{x: o[x] for x in ("name", "L_V", "mbar", "rh_kpc", "f_hi", "ratio", "sigma_b", "f_halo", "g_ext")}, "d_m31": w["d"], "sigma_obs": w["s"], "err": w["e"],
                                "sigma_phi1": s1, "tension_phi1": math.sqrt(one[k]["chi2"]), "sigma_phi0": z0["published"][k]["sigma_nominal"], "tension_phi0": z0["published"][k]["tension"],
                                "tension_phi0_0.4dex": z0["0.4dex"][k]["tension"], "delta_2lnZ_phi1_minus_phi0": -2 * (shared(z1["mu2D_0.77"], [k]) - z0["published"][k]["lnZ"])}
    bright = [k for k in keys if W[k]["L"] >= R15["bright_lv"]]
    faint = [k for k in keys if k not in bright]
    out["all_phi1"] = {law: {"all": chi2_set(W, surf[law], keys), "bright": chi2_set(W, surf[law], bright), "faint": chi2_set(W, surf[law], faint)} for law in LAWS}

    def m2lnz(sel, mode, law="mu2D_0.77"):
        return -2 * (shared(z1[law], sel) + sum(z0[mode][k]["lnZ"] for k in keys if k not in sel))
    base = {m: m2lnz([], m) for m in z0}
    out["evidence"] = {"all_phi0": base, "all_phi1_minus_all_phi0": {law: {m: m2lnz(keys, m, law) - base[m] for m in z0} for law in LAWS}}
    c = R15["criteria"]
    ok = np.array([math.sqrt(one[k]["chi2"]) < 2 for k in keys])
    out["compatible_phi1_2sigma"] = int(ok.sum())
    out["below_phi0_3sigma"] = {t: int(sum(v[f] >= 3 and v["sigma_obs"] < v["sigma_phi0"] for v in out["satellites"].values())) for t, f in (("published", "tension_phi0"), ("0.4dex", "tension_phi0_0.4dex"))}
    out["above_phi0_3sigma"] = {t: int(sum(v[f] >= 3 and v["sigma_obs"] > v["sigma_phi0"] for v in out["satellites"].values())) for t, f in (("published", "tension_phi0"), ("0.4dex", "tension_phi0_0.4dex"))}

    def judge(ph, passes):
        sel = [k for k, h in zip(keys, ph) if h]
        x = chi2_set(W, surf["mu2D_0.77"], sel)
        d = {m: m2lnz(sel, m) - base[m] for m in z0}
        mt = max([math.sqrt(one[k]["chi2"]) for k in sel], default=0.0)
        nontriv = len(sel) >= c["n1_min"] and len(sel) >= c["n1_fraction"] * len(keys)
        gain = bool(sel) and d["published"] <= c["delta_2lnz"] and x["per_n"] <= c["chi2_per_n1"] and mt < c["max_tension"]
        t = [[int((ph & ok).sum()), int((ph & ~ok).sum())], [int((~ph & ok).sum()), int((~ph & ~ok).sum())]]
        bal = 0.5 * (t[0][0] / max(ok.sum(), 1) + t[1][1] / max((~ok).sum(), 1))
        return {"n1": len(sel), "selected": [W[k]["name"] for k in sel], "chi2_n1": x.get("per_n"), "max_tension": mt, "delta_2lnZ_vs_all_phi0": d, "delta_2lnZ_vs_all_phi1": m2lnz(sel, "published") - m2lnz(keys, "published"),
                "condition_1": passes, "condition_2": bool(nontriv), "condition_3": bool(gain), "useful": bool(passes and nontriv and gain),
                "binary": {"table": t, "balanced_accuracy": float(bal), "fisher_p": float(fisher_exact(t, alternative="greater")[1])}}
    out["rules"] = {}
    for r in C.RULES:
        v = cal["rules"][r]
        out["rules"][r] = {"thresholds": v["thresholds"], **judge(C.apply(r, v["thresholds"], objs), v["passes_calibration"])}
        s = v["start"]
        out["rules"][r]["start_thresholds"] = judge(C.apply(r, R15["start_thresholds"][r], objs), bool(min(s["raw"], s["balanced"]) >= c["accuracy"] and s["tdg_errors"] <= c["max_tdg_errors"]))
        if r in cal["newtonian_ratio_variant"]:
            q = cal["newtonian_ratio_variant"][r]
            out["rules"][r]["newtonian_ratio"] = judge(C.apply(r, q["thresholds"], C.newtonian_ratio(objs)), bool(min(q["raw"], q["balanced"]) >= c["accuracy"] and q["tdg_errors"] <= c["max_tdg_errors"]))
    best = np.array([shared(z1["mu2D_0.77"], [k]) > z0["published"][k]["lnZ"] for k in keys])
    out["oracle"] = judge(best, False)
    # variant: distance error from the published line-of-sight distance errors (at most 40 % on the distance to Andromeda)
    rel = {k: min(0.4, max(P["distance_relative_error"], 0.5 * (w["dlos"][1] + w["dlos"][2]) / w["d"])) for k, w in W.items()}
    zr = {k: lnz1(W[k], surf["mu2D_0.77"][k], rel[k]) for k in keys}
    out["evidence"]["variant_los_distance_errors_published"] = -2 * (shared(zr, keys)) - base["published"]
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(o["rows"], o["n"])
    for v in o["satellites"].values():
        print(f"{v['name'][:22]:22s} L {v['L_V']:.2e} rh {v['rh_kpc']:.2f} d {v['d_m31']:.0f} fHI {v['f_hi']:.3f} r {v['ratio']:.3f} S {v['sigma_b']:.2f} fh {v['f_halo']:.4f} | obs {v['sigma_obs']} {v['err']} | phi1 {v['sigma_phi1']:.1f} ({v['tension_phi1']:.1f}s) phi0 {v['sigma_phi0']:.1f} ({v['tension_phi0']:.1f}s, {v['tension_phi0_0.4dex']:.1f}s) D {v['delta_2lnZ_phi1_minus_phi0']:.1f}")
    for law, v in o["all_phi1"].items():
        print(law, {n: {a: b for a, b in x.items() if a != "share"} for n, x in v.items()})
    for k in ("evidence", "compatible_phi1_2sigma", "below_phi0_3sigma", "above_phi0_3sigma"):
        print(k, o[k])
    for r, v in o["rules"].items():
        print(r, json.dumps(v))
    print("oracle", json.dumps(o["oracle"]))
