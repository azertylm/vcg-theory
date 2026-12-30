#!/usr/bin/env python3
"""Note V99, tour 49, contrôle après coup : la fenêtre du tour 47 (fonctions DBI) avec la simulation à nappes au lieu de l'équation linéaire 4.31.

    python scripts/139_tour49_dbi_sans_lineariser_v99.py          # environ 25 min
    python scripts/139_tour49_dbi_sans_lineariser_v99.py abords   # reprend le résultat et ajoute la vitesse à 400 kpc et la synthèse, 5 min
Sortie : results/tour49_dbi_v99.json

T corrigé = T des nappes depuis z = 49 (3 tirages) x perte linéaire avant z = 49, là où l'équation 4.31 est valable.
"""
import importlib.util
import json
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour49_dbi_v99.json")
_s = importlib.util.spec_from_file_location("t138", os.path.join(BASE, "scripts", "138_tour49_exemples_publies_v99.py"))
B = importlib.util.module_from_spec(_s)
sys.modules["t138"] = B
_s.loader.exec_module(B)
S, M, E, SIM = B.S, B.M, B.E, B.SIM
SEEDS = range(3)


def _job(a):
    p, seed = a
    o = S.run(None if p is None else B.Smooth(p), seed=seed)
    return p, seed, {k: o[k] for k in ("pk", "pk_b", "k", "worst", "bad")}


def main():
    g = json.load(open(os.path.join(BASE, "results", "tour47_un_champ_v97.json"), encoding="utf-8"))["grid"]
    c = M.CRIT
    todo = []
    for q in g:
        if q["pass"]["galaxies"] and q["drift"] <= c["density_drift"]:
            E.set_grid()
            p = (q["inverse_mu_mpc"], q["s_max"])
            t = float(E.transfer(M.DBI(*p), [c["k_large"]], "mond")[0])
            if t > 0.4:
                todo.append((p, t, q))
    with Pool(max(1, os.cpu_count() or 2)) as pool:
        res = pool.map(_job, [(None, s) for s in SEEDS] + [(p, s) for p, _, _ in todo for s in SEEDS], chunksize=1)
    ref, rows = [o for p, _, o in res if p is None], []
    for p, t, q in todo:
        v = [o for a, _, o in res if a == p]
        early = [t / x for x in B.since_start(p, [c["k_large"]])][0]
        nl, small = S.ratio(v, ref, SIM["band"])[0], S.ratio(v, ref, SIM["band_small"])[0]
        r = {"inverse_mu_mpc": p[0], "s_max": p[1], "t_equation_4_31": t, "t_sheets": nl * early, "loss_before_z49": early, "t_sheets_small": small, "clusters": q["clusters"]["n_ok"], "worst": max(o["worst"] for o in v)}
        if r["t_sheets"] >= c["t_large"]:
            E.set_grid()
            kf = M.DBI(*p)
            r["galaxies"] = {str(z): E.galaxies(kf, z) for z in (0.0, 0.5, 1.0, 2.0)}
        rows.append(r)
    return summary({"n_grid": len(g), "n_galaxies_today": sum(q["pass"]["galaxies"] for q in g), "n_simulated": len(rows), "rows": rows})


def verify():
    """Tiny waves against equation 4.31, then the same seed with twice the cells, for two versions of the window."""
    out, box = [], 200.0
    for p in ((0.547723, 1e-05), (5.3954, 5.62341e-06)):
        k = 2 * B.math.pi / box * 6
        a, z = (S.run(m, single=(k, 1e-4), box=box, n=512, steps=2000) for m in (B.Smooth(p), None))
        i = 6
        r = {"case": p, "tiny_wave": float((a["pk"][i] / z["pk"][i]) ** 0.5), "equation_4_31": float(B.since_start(p, [k])[0])}
        for name, n in (("cells_2048", SIM["cells"]), ("cells_4096", 2 * SIM["cells"])):
            r[name] = S.ratio([S.run(B.Smooth(p), seed=0, n=n)], [S.run(None, seed=0, n=n)], SIM["band"])[0]
        out.append(r)
    return out


def summary(r):
    """Velocity at 400 kpc (criterion of round 48, at most 1.10), and what is left of the window."""
    c, cr, rows = M.CRIT, E.CR, r["rows"]
    ok = [q for q in rows if q["t_sheets"] >= c["t_large"]]
    E.set_grid()
    for q in ok:
        q["far"] = {str(z): E.far(M.DBI(q["inverse_mu_mpc"], q["s_max"]), z) for z in cr["far_redshifts"]}
    tidy = [q for q in ok if max(q["far"].values()) <= cr["far_ratio"]]
    crown = [q for q in ok if q not in tidy]
    best = max(tidy, key=lambda q: q["galaxies"]["1.0"])
    n_z = {z: sum(all(q["galaxies"][y] >= cr["share"] for y in ("0.0", "0.5", "1.0", "2.0") if float(y) <= float(z)) for q in tidy) for z in ("0.0", "0.5", "1.0", "2.0")}
    out = {k: r[k] for k in ("n_grid", "n_galaxies_today", "n_simulated")}
    return {**out, "n_window_equation_4_31": sum(q["t_equation_4_31"] >= c["t_large"] for q in rows), "n_window_sheets": len(ok),
            "n_crown": len(crown), "crown_far": [min(max(q["far"].values()) for q in crown), max(max(q["far"].values()) for q in crown)] if crown else None, "n_tidy_since": n_z,
            "best_tidy": {k: best[k] for k in ("inverse_mu_mpc", "s_max", "t_sheets", "t_equation_4_31", "galaxies", "far")},
            "verify": verify(), "n_clusters": sum(q["clusters"] >= c["clusters_min"] for q in ok), "best_t": max(q["t_sheets"] for q in rows), "rows": rows}


if __name__ == "__main__":
    r = M.rnd(summary(json.load(open(OUT, encoding="utf-8"))) if sys.argv[1:] == ["abords"] else main())
    json.dump(r, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in r.items() if k != "rows"}, indent=1))
    for q in r["rows"]:
        print("%7.2f %.2e  4.31 %.3f  nappes %.3f  petit %.3f  amas %d" % (q["inverse_mu_mpc"], q["s_max"], q["t_equation_4_31"], q["t_sheets"], q["t_sheets_small"], q["clusters"]), q.get("galaxies", ""), q.get("far", ""))
