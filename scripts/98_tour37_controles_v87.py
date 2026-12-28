#!/usr/bin/env python3
"""Note V87, tour 37 : contrôles ajoutés après coup, une fois le résultat connu.

    python scripts/98_tour37_controles_v87.py    # environ 5 s ; données hors dépôt, comme le script 97
Sortie : results/tour37_controles_apres_coup_v87.json

1. Timescape avec les seules distances transversales de DESI, puis les seules distances radiales (sa formule radiale est la plus discutable).
2. Quelle part de l'énergie de l'Univers très jeune faudrait-il changer en matière noire ? rho_DM / rho_rad = (4/3) (rho_DM / s) / T.
"""
import importlib.util
import json
import os
import sys

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour37_controles_apres_coup_v87.json")
_s = importlib.util.spec_from_file_location("el97", os.path.join(BASE, "scripts", "97_tour37_elan_v87.py"))
M = importlib.util.module_from_spec(_s)
sys.modules["el97"] = M
_s.loader.exec_module(M)


def part(d, keep):
    k = [i for i, q in enumerate(d["q"]) if q[:2] in keep]
    return {**d, "z": d["z"][k], "y": d["y"][k], "q": [d["q"][i] for i in k], "P": np.linalg.inv(np.linalg.inv(d["P"])[np.ix_(k, k)])}


def early_share():
    """rho_DM / s from Omega_DM h^2 = 0.12 and s0 = 2891 cm^-3 ; radiation: rho / s = 3 T / 4 (g_rho = g_s)."""
    rs = 0.12 * 1.0537e-5 / 2891.2                                        # GeV
    return {"rho_dm_over_s_GeV": rs, "share_at_T_GeV": {f"{t:g}": 4 / 3 * rs / t for t in (0.15, 1.0, 100.0, 1e6)}}


if __name__ == "__main__":
    d = M.load()
    o = {"script": "scripts/98_tour37_controles_v87.py", "early_share": early_share()}
    for n, k in (("transverse_only", ("DM",)), ("radial_only", ("DH",))):
        e = part(d, k)
        o[n] = {"n": len(e["y"])}
        for s, w in (("desi", ("bao",)), ("official", ("bao", "sn"))):
            f = {m: M.fit(e, m, w) for m in ("lcdm", "momentum_and_matter", "timescape")}
            o[n][s] = {"delta_chi2": {m: f[m]["chi2"] - f["lcdm"]["chi2"] for m in ("momentum_and_matter", "timescape")}, "void_fraction": f["timescape"]["param"], "chi2_lcdm": f["lcdm"]["chi2"]}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    print(json.dumps(o, indent=1))
