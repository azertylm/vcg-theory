#!/usr/bin/env python3
"""Note V44, tour 16, volet A, étape 2 : la règle R1, seuils figés, appliquée aux naines isolées (section 32).

    python scripts/50_tour16_naines_isolees_v44.py        # environ 1 min
Écrit avant la lecture des dispersions. Sortie : results/tour16_naines_isolees_v44.json. Évidences en ln Z.
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour16_naines_isolees_v44.json")
_s = importlib.util.spec_from_file_location("puissance49", os.path.join(BASE, "scripts", "49_tour16_puissance_v44.py"))
Q = importlib.util.module_from_spec(_s)
sys.modules["puissance49"] = Q
_s.loader.exec_module(Q)
T = Q.T


def chi2(w, s, q):
    """Residual and priors, minimised (as in rounds 14 and 15). s: grid of dispersions, q: phase."""
    e = np.where(s > w["s"], w["e"][1], w["e"][0])
    c = (w["s"] - s) ** 2 / (e**2 + (T.SA * s) ** 2)
    pu = T.PU[::2]
    if q:
        return float((c + pu[:, None] + Q.GG[None] ** 2).min())
    t = Q.TG[::2] ** 2
    return float((c + pu[:, None, None] + t[None, :, None] + t[None, None, :]).min())


def compare(W, M, keys):
    """ln Z differences between R1 and the two pure phases, with the jackknife."""
    d = {k: M[k]["lnz"][1] - M[k]["lnz"][0] for k in keys}          # ln Z(phi = 1) - ln Z(phi = 0)
    one, zero = [k for k in keys if W[k]["phase"]], [k for k in keys if not W[k]["phase"]]
    vs = lambda s: (sum(d[k] for k in one if k in s), -sum(d[k] for k in zero if k in s))  # noqa: E731
    a, b = vs(keys)
    jk = {k: vs([x for x in keys if x != k]) for k in keys}
    x = {f"phi{q}": {n: sum(M[k]["chi2"][q] for k in s) / len(s) for n, s in (("phi1_branch", one), ("phi0_branch", zero), ("all", keys)) if s} for q in (0, 1)}
    r1 = (sum(M[k]["chi2"][1] for k in one) + sum(M[k]["chi2"][0] for k in zero)) / len(keys)
    worst = min(min(v) for v in jk.values())
    ok = x["phi1"].get("phi1_branch", 9) <= 2.5 and x["phi0"].get("phi0_branch", 9) <= 2.5
    out = {"n": len(keys), "n_phi1": len(one), "n_phi0": len(zero), "R1_minus_all_phi0": a, "R1_minus_all_phi1": b, "phi1_minus_phi0": a - b, "chi2_per_n": {**x, "R1": r1},
           "jackknife_min": worst, "jackknife_worst": min(jk, key=lambda k: min(jk[k]))}
    m = min(a, b)
    if m >= 5 and worst >= 2 and ok:
        v = "R1 strong"
    elif m >= 2 and worst > 0:
        v = "R1 moderate"
    elif -b >= 5 and a - b >= 5 and x["phi1"]["all"] <= 2.5:
        v = "all phi1"
    elif -a >= 5 and b - a >= 5 and x["phi0"]["all"] <= 2.5:
        v = "all phi0"
    else:
        v = "no update"
    out["verdict"] = v
    return out


def main():
    W = Q.dwarfs(Q.I16["file"])
    out = {"script": "scripts/50_tour16_naines_isolees_v44.py", "dwarfs": {}, "results": {}}
    for lab, mode, law in (("published", "published", "mu2D_0.77"), ("0.4dex", "0.4dex", "mu2D_0.77"), ("McGaugh_1.20", "published", "McGaugh_1.20")):
        M = Q.models(W, mode, law)
        for k, w in W.items():
            M[k]["lnz"] = [float(np.interp(math.log(w["s"]), np.log(Q.SOBS), M[k]["z"][q])) for q in (0, 1)]
            M[k]["chi2"] = [chi2(w, M[k]["s"][q], q) for q in (0, 1)]
            out["dwarfs"].setdefault(k, {"gas": w["gas"], "phase_R1": w["phase"], "sigma_obs": w["s"], "err": w["e"]})[lab] = {
                "delta_lnZ_phi1_minus_phi0": M[k]["lnz"][1] - M[k]["lnz"][0], "tension_phi0": math.sqrt(M[k]["chi2"][0]), "tension_phi1": math.sqrt(M[k]["chi2"][1])}
        out["results"][lab] = {s: compare(W, M, keys) for s, keys in Q.samples(W).items()}
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    for k, v in o["dwarfs"].items():
        print(f"{k:18s} gaz {v['gas']} R1 {v['phase_R1']} obs {v['sigma_obs']} {v['err']} ", {m: tuple(round(x, 2) for x in v[m].values()) for m in ("published", "0.4dex", "McGaugh_1.20")})
    for m, v in o["results"].items():
        for s, x in v.items():
            print(m, s, json.dumps(x))
