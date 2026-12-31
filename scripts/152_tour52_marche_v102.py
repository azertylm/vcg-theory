#!/usr/bin/env python3
"""Note V102, tour 52, volet B : jusqu'où s peut-il monter avant z = 3 sans abîmer la forêt Lyman-alpha ?

    python scripts/152_tour52_marche_v102.py      # environ 20 min
Sortie : results/tour52_marche_v102.json. Hors audit : CLASS modifié (CLASS_KDBI).

Une marche douce est ajoutée à la fonction de Gemini, à cinq époques. On cherche la plus grande hauteur qui passe les épreuves 5 et 5 bis.
"""
import importlib.util
import json
import math
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.special import erf

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = importlib.util.spec_from_file_location("t146", os.path.join(BASE, "scripts", "146_tour51_fonctions_v101.py"))
G = importlib.util.module_from_spec(_s)
sys.modules["t146"] = G
_s.loader.exec_module(G)
M = G.F.M
Q = M.LIT["round52"]["step"]
L = None


def worst(z, ds):
    """Largest of the two chi2 differences with a step of height ds centred at redshift z."""
    n3 = (1 + z) ** 3
    f = lambda n: G.shape(G.NEW, n) + 0.5 * ds * (1 + erf(np.log(n / n3) / (math.sqrt(2) * Q["width"])))  # noqa: E731
    r = G.forest(L, G.OLD("tour49_cmb_v99.json")["cold"]["p"], L.write_table(None, f"step_{z}_{ds:.3e}", f))
    return max(r["delta_5"], r["delta_5b"]), r


def highest(z):
    lo, hi = 1e-10, 1e-5
    a, b = worst(z, lo)[0], worst(z, hi)[0]
    if a > Q["limit"] or b < Q["limit"]:
        return z, {"height": None, "low": a, "high": b}
    for _ in range(9):
        m = math.sqrt(lo * hi)
        lo, hi = (m, hi) if worst(z, m)[0] < Q["limit"] else (lo, m)
    r = worst(z, lo)[1]
    return z, {"height": lo, "delta_5": r["delta_5"], "delta_5b": r["delta_5b"], "power_ratio": r["power_ratio"]}


def depth(m, z):
    """Central depth of a halo at redshift z, NFW with the concentration that Gemini takes (3.5), in units of c^2."""
    rc = 3 * M.H0**2 / (8 * math.pi * M.G) * (M.OM * (1 + z) ** 3 + M.OL)
    r = (3 * m / (800 * math.pi * rc)) ** (1 / 3)
    c = 3.5
    return M.G * m / r * c / (math.log(1 + c) - c / (1 + c)) / M.CL**2


def main():
    global L
    L = G.cosmology()
    with Pool(int(os.environ.get("PROCS", os.cpu_count() or 1))) as p:
        r = dict(p.imap_unordered(highest, Q["z"], chunksize=1))
    out = {"steps": {str(z): r[z] for z in Q["z"]}, "haloes": {f"{m:.0e}": {str(z): depth(m, z) for z in Q["z"]} for m in (1e8, 1e9, 1e10, 1e11)}}
    out["halo_over_step"] = {m: {z: v / out["steps"][z]["height"] for z, v in q.items() if out["steps"][z]["height"]} for m, q in out["haloes"].items()}
    g = Q["gemini"]
    out["ratio_to_gemini"] = {z: out["steps"][str(float(z))]["height"] / math.sqrt(v[0] * v[1]) for z, v in g.items() if out["steps"][str(float(z))]["height"]}
    return out


if __name__ == "__main__":
    r = json.loads(json.dumps(main(), default=float))
    json.dump(r, open(os.path.join(BASE, "results", "tour52_marche_v102.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(r, indent=1))
