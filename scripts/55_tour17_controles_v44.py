#!/usr/bin/env python3
"""Note V44, tour 17, contrôles ajoutés après avoir vu les résultats du script 54 (section 35). Ils ne comptent pas pour le verdict.

    python scripts/55_tour17_controles_v44.py        # environ 1 min 30
Sortie : results/tour17_controles_v44.json. Évidences en ln Z.

1. Cœur partout (pente 0, mêmes V_max et r_max, marées) sur la Voie lactée : la piste du tour 16.
2. Le modèle A, sans rien changer, sur les 34 satellites d'Andromède.   3. Le modèle A sans marées sur les naines isolées du tour 16, face à mu_2D.
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour17_controles_v44.json")
_s = importlib.util.spec_from_file_location("duel54", os.path.join(BASE, "scripts", "54_tour17_duel_v44.py"))
D = importlib.util.module_from_spec(_s)
sys.modules["duel54"] = D
_s.loader.exec_module(D)
M, T, N, Q, M5, R17 = D.M, D.T, D.N, D.Q, D.M.M5, D.R17


def main():
    d = json.load(open(D.OUT, encoding="utf-8"))
    out = {"script": "scripts/55_tour17_controles_v44.py", "status": "added after the results of script 54"}
    W, mh = M.satellites(R17["file"], R17["log_lv_main"]), float(R17["mw_m200"])
    c = {k: M5.score(w, mh, "core") for k, w in W.items()}
    out["core_everywhere_mw"] = {"minus_A": sum(v["lnZ"] for v in c.values()) - d["models"]["dc14_tides"]["lnZ"], "minus_nfw_tides": sum(v["lnZ"] for v in c.values()) - d["models"]["nfw_tides"]["lnZ"],
                                 "chi2_per_n": sum(v["tension"] ** 2 for v in c.values()) / len(c), "n_overestimated": sum(v["sigma_nominal"] > W[k]["s"] for k, v in c.items()),
                                 "satellites": {k: {"sigma": v["sigma_nominal"], "tension": v["tension"], "minus_A": v["lnZ"] - d["satellites"][k]["A"]["lnZ"]} for k, v in c.items()}}
    S, _ = T.satellites()
    m31 = float(M5.R["m31_m200"])
    ref = json.load(open(M5.OUT, encoding="utf-8"))["variants"]
    s = {k: D.score_a(w, m31) for k, w in S.items()}
    n = {k: D.score_a(w, m31, dc14=False) for k, w in S.items()}
    g = sum(s[k]["lnZ"] - n[k]["lnZ"] for k in S)
    out["model_A_m31"] = {"chi2_per_n": sum(v["tension"] ** 2 for v in s.values()) / len(s), "gain_over_nfw_tides": g, "nfw_tides_chi2_per_n": sum(v["tension"] ** 2 for v in n.values()) / len(n),
                          "nfw_tides_chi2_per_n_script_51": ref["main"]["chi2_per_n"], "minus_phi1": ref["main"]["minus_phi1"] + g, "n_overestimated": sum(v["sigma"] > S[k]["s"] for k, v in s.items())}
    I = Q.dwarfs(Q.I16["file"])  # noqa: E741
    mod = Q.models(I)
    r = {}
    for k, w in I.items():
        x, p, _, nom = M.grid_a({**w, "d": 1e3}, mh, tides=False)
        y = np.sqrt(x**2 + Q.gas_dispersion2(w))
        za = math.log(float((np.exp(T.lnlike(y, w)) * p).sum()))
        z0, z1 = (float(np.interp(math.log(w["s"]), np.log(Q.SOBS), mod[k]["z"][q])) for q in (0, 1))
        r[k] = {"gamma": nom["gamma"], "phi1_minus_A": z1 - za, "A_minus_nfw": za - z0}
    main_ = Q.samples(I)["main"]
    gas, dry = [k for k in main_ if I[k]["gas"]], [k for k in main_ if not I[k]["gas"]]
    f = lambda q, ks: sum(r[k][q] for k in ks)  # noqa: E731
    out["model_A_isolated"] = {"dwarfs": r, "gas_phi1_minus_A": f("phi1_minus_A", gas), "no_gas_A_minus_phi1": -f("phi1_minus_A", dry), "A_minus_all_phi1": -f("phi1_minus_A", main_),
                               "A_minus_R1": -f("phi1_minus_A", gas) + f("A_minus_nfw", dry), "gas_A_minus_nfw": f("A_minus_nfw", gas)}
    out["model_A_isolated"]["gas_phi1_minus_A_without_IC1613_Phoenix"] = f("phi1_minus_A", [k for k in gas if k not in ("IC 1613", "Phoenix")])
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    for k, v in o.items():
        print(k, json.dumps(v, ensure_ascii=False))
