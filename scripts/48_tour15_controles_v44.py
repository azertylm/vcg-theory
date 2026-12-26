#!/usr/bin/env python3
"""Note V44, tour 15, contrôles ajoutés après avoir vu les résultats du script 47 (section 31). Ils ne comptent pas pour le verdict.

    python scripts/48_tour15_controles_v44.py        # environ 5 min
Sortie : results/tour15_controles_v44.json

1. chi2 de « tout en phi = 0 ».   2. mu_2D sans champ externe.   3. Sans les quatre elliptiques naines (rotation, noyau).
4. Calage sans les amas globulaires (classe ajoutée par Claude).   5. Témoins : satellites tirés de phi = 1, puis de phi = 0.
"""
import csv
import importlib.util
import json
import math
import os
import sys

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour15_controles_v44.json")
_s = importlib.util.spec_from_file_location("andromede47", os.path.join(BASE, "scripts", "47_tour15_andromede_v44.py"))
T = importlib.util.module_from_spec(_s)
sys.modules["andromede47"] = T
_s.loader.exec_module(T)
N, C, P = T.N, T.C, T.P
DE = ("M 32", "NGC 147", "NGC 185", "NGC 205")
NMOCK = 200


def mocks(W, surf, seed=15):
    """-2 ln Z (all phi = 1) + 2 ln Z (all phi = 0) and chi2-like statistics on data drawn from each phase, same objects and errors."""
    rng = np.random.default_rng(seed)
    keys = list(W)
    vg = T.VG[::4]
    pv = np.exp(-0.5 * ((vg - T.V0) / T.SV) ** 2)
    pv /= pv.sum()
    ug, wu, dg = T.UG[::3], T.WU[::3] / T.WU[::3].sum(), T.DG[::2]
    wd = np.exp(-0.5 * (dg / P["distance_relative_error"]) ** 2)
    wd /= wd.sum()
    s1 = {k: np.stack([np.exp(surf[k](ug[:, None], np.log(N.g_ext(v, W[k]["d"] * (1 + dg)))[None], grid=False)) for v in vg]) for k in keys}
    s0 = {k: T.halo_dispersion(W[k], "published")[::3, ::2, ::2] for k in keys}
    wt = T.WT[::2] / T.WT[::2].sum()
    p0 = wu[:, None, None] * wt[None, :, None] * wt[None, None, :]

    def delta(obs):
        lz1, lz0 = np.zeros(len(vg)), 0.0
        for k in keys:
            w = {"s": obs[k], "e": W[k]["e"]}
            lz1 += np.log((np.exp(T.lnlike(s1[k], w)) * wu[None, :, None] * wd[None, None]).sum((1, 2)) + 1e-300)
            lz0 += math.log(float((np.exp(T.lnlike(s0[k], w)) * p0).sum()) + 1e-300)
        t = lz1 + np.log(pv)
        return -2 * (t.max() + math.log(np.exp(t - t.max()).sum())) + 2 * lz0
    out = {"data": delta({k: W[k]["s"] for k in keys})}
    for phase in (1, 0):
        d = []
        for _ in range(NMOCK):
            iv, obs = rng.choice(len(vg), p=pv), {}
            for k in keys:
                iu, f = rng.choice(len(ug), p=wu), 1 + T.SA * rng.standard_normal()
                if phase:
                    s = s1[k][iv, iu, rng.choice(len(dg), p=wd)]
                else:
                    s = s0[k][iu, rng.choice(len(wt), p=wt), rng.choice(len(wt), p=wt)]
                e = W[k]["e"]
                obs[k] = max(0.1, f * s + rng.standard_normal() * 0.5 * (e[0] + e[1]))
            d.append(delta(obs))
        out[f"phi{phase}_true"] = {"mean": float(np.mean(d)), "std": float(np.std(d)), "min": float(min(d)), "max": float(max(d)), "n": NMOCK}
    return out


def main():
    W, _ = T.satellites()
    keys = list(W)
    surf = T.surfaces(W, "mu2D_0.77")
    z1 = {k: T.lnz1(W[k], surf[k]) for k in keys}
    z0 = {m: {k: T.phase0(W[k], m) for k in keys} for m in ("published", "0.4dex")}
    out = {"script": "scripts/48_tour15_controles_v44.py", "status": "added after the results of script 47", "n": len(keys)}
    out["phi0_chi2"] = {m: {"chi2": sum(z[k]["tension"] ** 2 for k in keys), "per_n": sum(z[k]["tension"] ** 2 for k in keys) / len(keys), "n_above_3sigma": sum(z[k]["tension"] >= 3 for k in keys)} for m, z in z0.items()}
    x = T.chi2_set(W, surf, keys)
    out["phi1_direction"] = {"tension_above_3": [W[k]["name"] for k in keys if T.chi2_set(W, surf, [k])["chi2"] >= 9], "V_M31_best": x["V_M31"], "chi2_from_V_prior": ((x["V_M31"] - T.V0) / T.SV) ** 2}
    pu = T.PU
    iso = {}
    for law in T.LAWS:
        c = {}
        for k in keys:
            w = W[k]
            s = np.exp(np.interp(T.UG, np.log(N.UPS), [math.log(N.sigma(u * w["L"], w["a"], 1e-15, law)) for u in N.UPS]))
            e = np.where(s > w["s"], w["e"][1], w["e"][0])
            c[k] = float(((w["s"] - s) ** 2 / (e**2 + (T.SA * s) ** 2) + pu).min())
        iso[law] = {"chi2": sum(c.values()), "per_n": sum(c.values()) / len(c), "n_above_3sigma": sum(v >= 9 for v in c.values())}
    out["no_external_field"] = iso
    sub = [k for k in keys if W[k]["name"] not in DE]
    x = T.chi2_set(W, surf, sub)
    out["without_four_dE"] = {"n": len(sub), "phi1_per_n": x["per_n"], **{f"delta_{m}": -2 * (T.shared(z1, sub) - sum(z0[m][k]["lnZ"] for k in sub)) for m in z0}}
    objs = [o for o in C.calibration() if o["class"] != "globular"]
    sat = [C.obj(w["name"], "m31", C.UPS * w["L"], w["mhi"], w["a"] / N.KPC, N.g_ext(T.V0, w["d"])) for w in W.values()]
    keep, C.CLASSES0 = C.CLASSES0, tuple(c for c in C.CLASSES0 if c != "globular")
    try:
        out["calibration_without_globulars"] = {}
        for r in C.RULES:
            p, q, z = C.calibrate(r, objs)
            sel = [o["name"] for o, h in zip(sat, C.apply(r, (p, q), sat)) if h]
            out["calibration_without_globulars"][r] = {"thresholds": [p, q], **z, **C.accuracy(C.apply(r, (p, q), objs), objs), "start_raw": C.accuracy(C.apply(r, C.R15["start_thresholds"][r], objs), objs)["raw"], "m31_phi1": sel}
    finally:
        C.CLASSES0 = keep
    with open(os.path.join(BASE, T.A["file"]), encoding="utf-8") as f:
        rows = list(csv.DictReader(x for x in f if x[0] != "#"))
    out["left_out"] = {r["name"]: ("spiral" if r["key"] in T.A["excluded"] or r["name"].lower() in T.A["excluded"] else "upper limit" if r["vlos_sigma_ul"] else "no dispersion" if not r["vlos_sigma"] else "missing value") for r in rows if r["key"] not in W}
    out["mocks"] = mocks(W, surf)
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    for k, v in o.items():
        print(k, json.dumps(v, ensure_ascii=False))
