#!/usr/bin/env python3
"""Note V100, tour 50, contrôles après coup : une recherche plus large, avec la forêt Lyman-alpha dès le départ, et la famille logarithmique.

    python scripts/145_tour50_recherche_elargie_v100.py          # environ 35 min, après les scripts 141 à 143
    python scripts/145_tour50_recherche_elargie_v100.py officielle  # 20 s : forêt Lyman-alpha pour les neuf réglages propres de la recherche officielle
Sortie : results/tour50_elargi_v100.json. Hors audit : CLASS modifié (CLASS_KDBI) et données du tour 11.

Les meilleurs points de la recherche officielle étaient au bord de la grille. On élargit donc la grille, on garde les réglages qui laissent galaxies et abords
propres, puis on calcule la forêt Lyman-alpha pour tous, à paramètres cosmologiques fixes. Les quatre meilleurs ont droit à la simulation et au fond cosmologique.
"""
import importlib.util
import itertools
import json
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = importlib.util.spec_from_file_location("t142", os.path.join(BASE, "scripts", "142_tour50_cosmologie_v100.py"))
L = importlib.util.module_from_spec(_s)
sys.modules["t142"] = L
_s.loader.exec_module(L)
F, T, RES = L.F, L.T, L.RES
GRID = {"s1": [1.5e-6, 2e-6, 2.5e-6, 3e-6], "n1": [3.0, 5.0, 8.0, 12.0], "s2": [3e-6, 5e-6, 7e-6], "n2": [20.0, 30.0, 45.0, 60.0, 90.0], "p": [6.0, 12.0]}
OLD = json.load(open(RES("tour49_cmb_v99.json"), encoding="utf-8"))["cold"]
P0 = OLD["p"]


def _ly(p):
    return p, L.lyman(P0, None if p is None else L.write_table(p, "w%d" % (abs(hash(tuple(p))) % 10**12)))


def main():
    ps = list(itertools.product(*GRID.values()))
    log = json.load(open(RES("tour50_logarithme_v100.json"), encoding="utf-8"))
    with Pool(max(1, os.cpu_count() or 2)) as pool:
        ok = [(p, r, t) for p, r, t in pool.map(F._static, ps, chunksize=2) if t]
        print(len(ps), len(ok), flush=True)
        logs = [tuple(q["p"]) for q in log["rows"] if q["ok_static"]]
        ly = dict((None if p is None else tuple(p), q) for p, q in pool.map(_ly, [None, *(p for p, _, _ in ok), *logs], chunksize=1))
        ref = ly[None]["chi2"]
        row = lambda p: {"p": p, "delta_chi2_lyman": ly[tuple(p)]["chi2"] - ref, "delta2": ly[tuple(p)]["delta2"], "slope": ly[tuple(p)]["slope"]}  # noqa: E731
        two = sorted([{**row(p), "linear_0.2": t["0.2"], "galaxies": r["galaxies"], "far": r["far"]} for p, r, t in ok], key=lambda q: q["delta_chi2_lyman"])
        one = sorted([row(p) for p in logs], key=lambda q: q["delta_chi2_lyman"])
        best = [tuple(q["p"]) for q in two[:4]]
        seeds = F.Q["search"]["seeds"]
        res = pool.map(F._run, [(p, s, {}) for p in [None, *best] for s in seeds], chunksize=1)
        fits = [*best, tuple(log["best"][0]["p"])]
        path = {p: L.write_table(p, f"f{i}") for i, p in enumerate(fits)}
        jac = T.slopes(P0, None)
        fit = {m: q for m, q in pool.imap_unordered(T._fit, [(path[p], P0, jac, 5) for p in fits], chunksize=1)}
    cold = L.lyman(P0)["chi2"]
    last = []
    for p in fits:
        q = fit[path[p]]
        ly_fit = L.lyman(q["p"], path[p])
        last.append({"p": p, "delta_chi2_background": q["chi2"] - OLD["chi2"], "lyman": ly_fit, "delta_chi2_lyman": ly_fit["chi2"] - cold, **({} if p not in best else F.growth(res, p, seeds))})
        print(last[-1], flush=True)
    return {"grid": GRID, "n_grid": len(ps), "n_static": len(ok), "n_lyman": sum(q["delta_chi2_lyman"] < 4 for q in two), "two_stage": two, "logarithm": one, "final": last}


def official():
    """Lyman-alpha for every form of the official search that passes tests 2 and 3, same fixed cosmology."""
    ps = [tuple(q["p"]) for q in json.load(open(RES("tour50_recherche_v100.json"), encoding="utf-8"))["linear_of_all_static"]]
    old = json.load(open(RES("tour50_recherche_v100.json"), encoding="utf-8"))
    g = F.Q["grid"]
    both = set(itertools.product(*GRID.values())) & set(itertools.product(*(g[k] for k in GRID)))
    with Pool(max(1, os.cpu_count() or 2)) as pool:
        ly = dict((None if p is None else tuple(p), q) for p, q in pool.map(_ly, [None, *ps], chunksize=1))
    r = json.load(open(RES("tour50_elargi_v100.json"), encoding="utf-8"))
    r["official"] = [{"p": p, "delta_chi2_lyman": ly[p]["chi2"] - ly[None]["chi2"]} for p in ps]
    r["n_distinct"] = r["n_grid"] + old["n_grid"] - len(both)
    r["n_distinct_static"] = r["n_static"] + len(ps) - sum(p in both for p in ps)
    return r


if __name__ == "__main__":
    if sys.argv[1:] == ["officielle"]:
        r = json.loads(json.dumps(F.M.rnd(official()), default=float))
        json.dump(r, open(RES("tour50_elargi_v100.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(r["n_distinct"], r["n_distinct_static"], r["official"])
        sys.exit()
    r = json.loads(json.dumps(F.M.rnd(main()), default=float))
    json.dump(r, open(RES("tour50_elargi_v100.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(r["n_grid"], r["n_static"], r["n_lyman"])
    for q in r["two_stage"][:12] + r["logarithm"][:3] + r["final"]:
        print(q)
