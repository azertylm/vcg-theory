#!/usr/bin/env python3
"""Note V100, tour 50, contrôle après coup : le frein plus doux de la simulation est-il réel, ou un effet de la dimension unique ?

    python scripts/144_tour50_saturation_v100.py          # environ 20 min
Sortie : results/tour50_saturation_v100.json

Témoin : une matière noire froide ordinaire, dont les vagues de départ sont déjà réduites par l'équation linéaire 4.31. Si ce témoin finit aussi haut que
la vraie simulation, le gain n'est pas de la physique du khronon : des structures déjà effondrées ne grandissent plus, et cachent le retard.
"""
import importlib.util
import json
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour50_saturation_v100.json")
_s = importlib.util.spec_from_file_location("t143", os.path.join(BASE, "scripts", "143_tour50_controles_v100.py"))
K = importlib.util.module_from_spec(_s)
sys.modules["t143"] = K
_s.loader.exec_module(K)
F, S, M, E, SIM, C = K.F, K.S, K.M, K.E, K.SIM, K.C
FIELD = S.field
KS = np.geomspace(0.01, 2.2, 40)
SEEDS = range(4)
BANDS = {"0.15-0.25": "band", "0.03-0.07": "band_large", "0.8-1.2": "band_small"}
CASES = [(1.0, 10.0), (1.0, 5.0)]


def kfun(p):
    return M.DBI(*p) if len(p) == 2 and p[0] > 1e-3 else F.table(p)


def reduced(p):
    """Initial displacement of cold dark matter multiplied by the linear transfer of the khronon dust today."""
    E.set_grid()
    t = np.array(E.transfer(kfun(p), list(KS), "mond"))

    def field(seed, ns, box, k_max, amp=1.0, single=None):
        q, psi = FIELD(seed, ns, box, k_max, amp, single)
        f, k = np.fft.rfft(psi), 2 * np.pi / box * np.arange(ns // 2 + 1)
        return q, np.fft.irfft(f * np.interp(np.log(np.maximum(k, 1e-9)), np.log(KS), t), ns)
    return field


def _job(a):
    kind, p, x = a
    if kind == "sphere":
        C.Sphere = K.SphereForm
        o = C.sphere(p, *x)
        return a, {k: o[k] for k in ("contrast", "contrast_half")}
    S.field = reduced(p) if kind == "reduced" else FIELD
    o = S.run(None if kind == "reduced" else K.medium(p), seed=x)
    return a, {k: o[k] for k in ("pk", "k")}


def main():
    s = json.load(open(K.RES("recherche"), encoding="utf-8"))["final"][0]["p"]
    log = json.load(open(K.RES("logarithme"), encoding="utf-8"))["best"][0]["p"]
    ps = {"search_1": tuple(s), "form_1": tuple(F.Q["forms"]["form_1"]), "log_best": tuple(log), **K.DBI}
    jobs = [("cold", None, k) for k in SEEDS] + [(n, p, k) for p in ps.values() for n in ("full", "reduced") for k in SEEDS]
    jobs += [("sphere", p, c) for p in [None, *ps.values()] for c in CASES]
    with Pool(max(1, os.cpu_count() or 2)) as pool:
        res = pool.map(_job, jobs, chunksize=1)
    get = lambda n, p: [o for (a, b, _), o in res if a == n and b == p]  # noqa: E731
    out = {}
    for n, p in ps.items():
        E.set_grid()
        out[n] = {"p": p, "linear_0.2": float(E.transfer(kfun(p), [0.2], "mond")[0]),
                  **{w: {b: S.ratio(get(w, p), get("cold", None), SIM[k])[0] for b, k in BANDS.items()} for w in ("full", "reduced")},
                  "sphere": [{"delta": c[0], "radius": c[1], **{q: next(o for (a, b, x), o in res if a == "sphere" and b == p and x == c)[q] / next(o for (a, b, x), o in res if a == "sphere" and b is None and x == c)[q] for q in ("contrast", "contrast_half")}} for c in CASES]}
    return out


if __name__ == "__main__":
    r = M.rnd(main())
    json.dump(r, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for n, q in r.items():
        print(n, q)
