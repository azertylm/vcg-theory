#!/usr/bin/env python3
"""Note V85, tour 35 : contrôle ajouté après coup, une fois le résultat connu.

    python scripts/94_tour35_controles_v85.py    # quelques secondes
Sortie : results/tour35_controles_apres_coup_v85.json

Quelle part de la fuite simulée faut-il pour décrire KiDS ? KiDS = A x [MICE vraie + f x (MICE brouillée - MICE vraie)], au-delà de 200 kpc.
"""
import importlib.util
import json
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.stats import chi2 as CHI2

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour35_controles_apres_coup_v85.json")
_s = importlib.util.spec_from_file_location("mi93", os.path.join(BASE, "scripts", "93_tour35_mice_v85.py"))
M = importlib.util.module_from_spec(_s)
sys.modules["mi93"] = M
_s.loader.exec_module(M)


def share(rng, bins=(0, 1, 2, 3)):
    k, t, n = M.P.kids(*rng), M.on_kids("true", rng), M.on_kids("noisy", rng)
    j = np.flatnonzero(np.isin(np.repeat(np.arange(4), [len(c["R"]) for c in k["curves"]]), bins))
    y, a, b, W = k["y"][j], t["y"][j], n["y"][j], np.linalg.inv(n["C"][np.ix_(j, j)])

    def best(f):
        m = a + f * (b - a)
        A = float(m @ W @ y / (m @ W @ m))
        r = y - A * m
        return float(r @ W @ r), A
    g = np.linspace(-1.0, 2.0, 3001)
    c = np.array([best(f)[0] for f in g])
    i = int(np.argmin(c))
    s = g[c <= c[i] + 1]
    return {"f": float(g[i]), "f_68": [float(s[0]), float(s[-1])], "amplitude": best(g[i])[1], "chi2": float(c[i]), "n": len(j), "p": float(CHI2.sf(c[i], len(j) - 2)), "chi2_no_leak": best(0.0)[0], "chi2_full_leak": best(1.0)[0]}


if __name__ == "__main__":
    q = M.Q
    o = {"script": "scripts/94_tour35_controles_v85.py", "outer": share(q["control_range_kpc"]), "outer_300": share([300.0, 800.0]), "by_bin": {str(b + 1): share(q["control_range_kpc"], (b,)) for b in range(4)}}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    print(json.dumps(o, indent=1))
