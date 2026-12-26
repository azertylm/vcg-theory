#!/usr/bin/env python3
"""Note V44, tour 17, étape 2 : matière noire complète (A) contre mu_2D (B) sur les satellites de la Voie lactée (section 34).

    python scripts/54_tour17_duel_v44.py        # environ 2 min
Écrit avant la lecture des dispersions. Sortie : results/tour17_duel_v44.json. Évidences en ln Z.
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np
from scipy.stats import spearmanr

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour17_duel_v44.json")
_s = importlib.util.spec_from_file_location("modeles53", os.path.join(BASE, "scripts", "53_tour17_modeles_v44.py"))
M = importlib.util.module_from_spec(_s)
sys.modules["modeles53"] = M
_s.loader.exec_module(M)
T, N, Q, R17 = M.T, M.N, M.Q, M.R17
B = np.linspace(0, R17["binaries"]["max_inflation"], 7)
WB = np.array([0.5, 1, 1, 1, 1, 1, 0.5]) / 6


def like(s, w, binaries):
    """Likelihood of one satellite for model dispersions s ; upper limits as half-Gaussians ; binaries marginalised below 1e4 Lsun."""
    def one(x):
        if "ul" in w:
            return np.exp(-0.5 * (1.96 * x / w["ul"]) ** 2)
        return np.exp(T.lnlike(x, w))
    if binaries and w["L"] < 10 ** R17["binaries"]["below_log_lv"] * (1 - 1e-9):
        return sum(q * one(s * (1 + b)) for q, b in zip(WB, B))
    return one(s)


def score_a(w, mh, binaries=False, **kw):
    s, p, c, nom = M.grid_a(w, mh, **kw)
    out = {"lnZ": math.log(float((like(s, w, binaries) * p).sum())), "sigma": nom["sigma"]}
    if "s" in w:
        e = np.where(s > w["s"], w["e"][1], w["e"][0])
        out["tension"] = math.sqrt(float(((w["s"] - s) ** 2 / (e**2 + (T.SA * s) ** 2) + c).min()))
    return out


def lnz_b(W, surf, binaries=False):
    """ln Z of model B for every host velocity, one row per satellite."""
    out = {}
    for k, w in W.items():
        s, p = M.table_b(w, surf[k], M.VG)
        out[k] = np.log((like(s, w, binaries) * p[None]).sum((1, 2)) + 1e-300)
    return out


def shared(z, keys):
    t = sum(z[k] for k in keys) + np.log(M.WV)
    return float(t.max() + math.log(np.exp(t - t.max()).sum()))


def chi2_b(W, surf):
    tab = {k: N.chi2_of_v(w, surf[k], w["s"], w["e"])[0] for k, w in W.items()}
    tot = sum(tab.values()) + M.PV
    i = int(tot.argmin())
    return {"chi2_per_n": float(tot[i]) / len(W), "V_MW": float(M.VG[i]), "tension": {k: math.sqrt(float((t + M.PV).min())) for k, t in tab.items()}}


def verdict(d, xa, xb, unexplained):
    if d >= 5 and xa <= 2.5 and not unexplained:
        return "A strong"
    if (2 <= d < 5 or d >= 5) and xa <= 3.5:
        return "A moderate"
    if d <= -5 and xb <= 2.5:
        return "B strong"
    if xa > 3.5:
        return "A fails"
    return "no update"


def main():
    W = M.satellites(R17["file"], R17["log_lv_main"])
    mh = float(R17["mw_m200"])
    v1, v2 = (float(x) for x in R17["mw_m200_variants"])
    t = json.load(open(M.OUT, encoding="utf-8"))
    assert list(W) == list(t["satellites"])
    surf = {law: T.surfaces(W, law) for law in T.LAWS}
    zb = {law: lnz_b(W, surf[law]) for law in T.LAWS}
    xb = {law: chi2_b(W, surf[law]) for law in T.LAWS}
    lb = {law: shared(zb[law], list(W)) for law in T.LAWS}
    out = {"script": "scripts/54_tour17_duel_v44.py", "n": len(W), "models": {}, "satellites": {}}
    sc = {}
    for lab, a in (("dc14_tides", (mh,)), ("nfw_tides", (mh, {"dc14": False})), ("dc14_no_tides", (mh, {"tides": False})), ("nfw_no_tides", (mh, {"dc14": False, "tides": False})),
                   ("mw_0.7e12", (v1,)), ("mw_1.5e12", (v2,)), ("0.4dex", (mh, {"mode": "0.4dex"}))):
        sc[lab] = {k: score_a(w, a[0], **(a[1] if len(a) > 1 else {})) for k, w in W.items()}
        z = sum(v["lnZ"] for v in sc[lab].values())
        out["models"][lab] = {"lnZ": z, "chi2_per_n": sum(v["tension"] ** 2 for v in sc[lab].values()) / len(W), "n_overestimated": sum(v["sigma"] > W[k]["s"] for k, v in sc[lab].items()), "n_above_3sigma": sum(v["tension"] >= 3 for v in sc[lab].values()),
                              "minus_B": z - lb["mu2D_0.77"], "minus_McGaugh": z - lb["McGaugh_1.20"]}
    for law in T.LAWS:
        nom = {k: float(np.exp(surf[law][k](math.log(Q.C.UPS), math.log(N.g_ext(M.V0, w["d"])))[0, 0])) for k, w in W.items()}
        out["models"][law] = {"lnZ": lb[law], "chi2_per_n": xb[law]["chi2_per_n"], "V_MW": xb[law]["V_MW"], "n_underestimated": sum(nom[k] < W[k]["s"] for k in W), "n_above_3sigma": sum(x >= 3 for x in xb[law]["tension"].values())}
        for k in W:
            out["satellites"].setdefault(k, {"sigma_obs": W[k]["s"], "err": W[k]["e"], "L_V": W[k]["L"], "d_mw": W[k]["d"]})[law] = {"sigma": nom[k], "tension": xb[law]["tension"][k]}
    per = R17["pericentres_kpc"]["values"]
    for k in W:
        out["satellites"][k].update({"A": sc["dc14_tides"][k], "A_nfw": sc["nfw_tides"][k], "r_peri": per.get(k), "delta_lnZ_A_minus_B": sc["dc14_tides"][k]["lnZ"] - shared(zb["mu2D_0.77"], [k])})
    a = out["models"]["dc14_tides"]
    un = [k for k, v in sc["dc14_tides"].items() if v["tension"] > 4 and not (v["sigma"] > W[k]["s"] and per.get(k, 1e9) < R17["explained_below_kpc"])]
    out["main"] = {"A_minus_B": a["minus_B"], "chi2_per_n_A": a["chi2_per_n"], "chi2_per_n_B": out["models"]["mu2D_0.77"]["chi2_per_n"], "dc14_gain": a["lnZ"] - out["models"]["nfw_tides"]["lnZ"], "unexplained_above_4sigma": un,
                   "verdict": verdict(a["minus_B"], a["chi2_per_n"], out["models"]["mu2D_0.77"]["chi2_per_n"], un)}
    lo = {k: sum(sc["dc14_tides"][j]["lnZ"] for j in W if j != k) - shared(zb["mu2D_0.77"], [j for j in W if j != k]) for k in W}
    out["main"]["leave_one_out"] = lo
    srt = np.array(t["mocks"]["A_true"]["lnZ_A_sorted"])
    out["main"]["fraction_of_A_mocks_below_data"] = float(np.mean(srt <= a["lnZ"]))
    ks = [k for k in W if k in per]
    r = spearmanr([math.log(W[k]["s"] / sc["dc14_tides"][k]["sigma"]) for k in ks], [math.log(per[k]) for k in ks])
    out["pericentre"] = {"n": len(ks), "rho": float(r[0]), "p": float(r[1])}
    out["extended"] = {}
    for lab, lim, bi in (("binaries", False, True), ("no_binaries", False, False), ("binaries_and_limits", True, True)):
        X = M.satellites(R17["file"], R17["log_lv_extended"], limits=lim)
        sf = T.surfaces(X, "mu2D_0.77")
        zA = {k: score_a(w, mh, binaries=bi) for k, w in X.items()}
        zB = lnz_b(X, sf, bi)
        out["extended"][lab] = {"n": len(X), "A_minus_B": sum(v["lnZ"] for v in zA.values()) - shared(zB, list(X))}
        if lab == "no_binaries":
            out["extended"]["chi2_per_n_A_no_binaries"] = sum(v["tension"] ** 2 for v in zA.values()) / len(X)
            out["extended"]["chi2_per_n_B_no_binaries"] = chi2_b(X, sf)["chi2_per_n"]
            out["extended"]["satellites"] = {k: {"sigma_obs": X[k]["s"], "A": zA[k]["sigma"], "tension_A": zA[k]["tension"]} for k in X if k not in W}
        if lim:
            out["extended"]["limits"] = {k: {"ul": X[k]["ul"], "A": zA[k]["sigma"], "B": float(np.exp(sf[k](math.log(Q.C.UPS), math.log(N.g_ext(M.V0, X[k]["d"])))[0, 0]))} for k in X if "ul" in X[k]}
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    for k, v in o["satellites"].items():
        print(f"{k:20s} obs {v['sigma_obs']} {v['err']} | A {v['A']['sigma']:.1f} ({v['A']['tension']:.1f}) NFW {v['A_nfw']['sigma']:.1f} ({v['A_nfw']['tension']:.1f}) dZ {v['A']['lnZ'] - v['A_nfw']['lnZ']:+.2f} | B {v['mu2D_0.77']['sigma']:.2f} ({v['mu2D_0.77']['tension']:.1f}) McG {v['McGaugh_1.20']['sigma']:.2f} ({v['McGaugh_1.20']['tension']:.1f}) | A-B {v['delta_lnZ_A_minus_B']:.1f} peri {v['r_peri']}")
    for k in ("models", "main", "pericentre", "extended"):
        print(k, json.dumps(o[k], ensure_ascii=False, indent=None))
