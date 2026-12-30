#!/usr/bin/env python3
"""Note V98, tour 48 : contrôles ajoutés après coup.

    python scripts/133_tour48_controles_v98.py          # environ 9 min
    python scripts/133_tour48_controles_v98.py groupes  # partie D seule, 1 min
Sortie : results/tour48_controles_apres_coup_v98.json

A. Les escaliers qui passent : toutes les époques de z = 0 à 3, autre position des marches, résolution doublée, valeur de J_Y, 200 et 800 kpc, amas.
B. La règle de la profondeur : seuil libre, corrélation, verdict tiré des ajustements MOND de Bílek et al., jeux séparés, erreurs publiées.
D. Un escalier peut-il aussi donner leur poussière aux 16 groupes ?
C. Les filaments : part des galaxies qui tiennent encore la poussière si le grand puits décale s de 1 ou 2 écarts types.
"""
import importlib.util
import json
import math
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour48_controles_apres_coup_v98.json")


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


E = _load("t131", "131_tour48_escalier_v98.py")
D = _load("t132", "132_tour48_profondeur_v98.py")
M, CR, ST = E.M, E.CR, E.ST
ZS = [round(0.125 * i, 3) for i in range(25)]                        # z = 0 to 3


def shifted(a, z_top, phase):
    """Same staircase, first step at X^phase instead of X^(1/2)."""
    old = E.edges
    E.edges = lambda x, zt: [q * x ** (phase - 0.5) for q in old(x, zt)]
    kf = E.stairs(*a, z_top)
    E.edges = old
    return kf


def const_jy(kf, ks, j):
    """Growth with a constant |J_Y| = j at every epoch."""
    f = M.pressure_ratio
    M.pressure_ratio = lambda q, k, jy: f(q, k, np.full(len(M.AA), j))
    t = E.transfer(kf, ks)
    M.pressure_ratio = f
    return [float(v) for v in t]


def far_at(kf, z, kpc):
    old = CR["far_kpc"]
    CR["far_kpc"] = kpc
    v = E.far(kf, z)
    CR["far_kpc"] = old
    return v


def _stairs(q):
    a, zt = (q["spacing"], q["height"], q["width"]), q["z_top"]
    kf = E.stairs(*a, zt)
    out = {"spacing": a[0], "height": a[1], "width": a[2], "z_top": zt, "n_steps": len(E.edges(a[0], zt)), "t_large": q["t_cosmic"][0]}
    out["share_by_z"] = {str(z): E.galaxies(kf, z) for z in ZS}
    out["far_by_z"] = {str(z): E.far(kf, z) for z in (0.0, 0.125, 0.25, 0.375, 0.5)}
    out["far_radii"] = {str(k): far_at(kf, 0.25, k) for k in (200.0, 800.0)}
    out["clusters"] = M.clusters(kf)
    E.set_grid(a[2], max(2.5, zt + 1))
    out["jy"] = {str(j): const_jy(kf, [0.2, 1.0], j) for j in (1.0, 0.99, 0.95, 0.9, 0.8, 0.5)}
    out["phase"] = {}
    for p in (0.1, 0.3, 0.7, 0.9):
        kp = shifted(a, zt, p)
        out["phase"][str(p)] = {"t": [float(v) for v in E.transfer(kp, [0.2, 1.0])], "galaxies": min(E.galaxies(kp, z) for z in CR["redshifts"]), "far": max(E.far(kp, z) for z in CR["far_redshifts"])}
    # twice as many steps in time
    E.set_grid(a[2] / 2, max(2.5, zt + 1))
    out["t_large_double_steps"] = float(E.transfer(kf, [0.2])[0])
    E.set_grid()
    return out


def rule():
    s, rows = D.compare()
    u = {n: q for n, q in rows.items() if q["score"]}
    d, y = np.array([q["depth"] for q in u.values()]), np.array([q["measured"] for q in u.values()])
    dec = np.array([q["decided"] for q in u.values()])
    lr = np.log([q["ratio"] for q in u.values()])
    rank = lambda v: np.argsort(np.argsort(v))  # noqa: E731
    out = {"spearman_depth_ratio": float(np.corrcoef(rank(d), rank(lr))[0, 1]), "spearman_g_ratio": float(np.corrcoef(rank(np.array([q["g_over_a0"] for q in u.values()])), rank(lr))[0, 1])}
    t = np.r_[d.min() / 2, np.sort(d)]
    sc = [float(np.mean(((d[dec] <= x) * 1) == y[dec])) for x in t]
    i = int(np.argmax(sc))
    out["best_threshold"], out["best_share"] = float(t[i]), sc[i]
    for name, sets in (("groups_only", ("group",)), ("ellipticals_only", ("xray", "gc")), ("without_gc", ("group", "xray"))):
        v = [q for q in u.values() if q["set"] in sets and q["decided"]]
        out[name] = {"n": len(v), "right": sum(q["phase"] == q["measured"] for q in v), "missing": sum(q["measured"] == 0 for q in v)}
    # Bilek's own MOND fits: stellar M/L that MOND asks for, against the highest stellar population value (Salpeter)
    mm, g = M.LIT["round48_masses"]["gc_mond_ml"], D.P["gc_galaxies"]
    b = {n: {"ml_mond": mm[n], "ml_min": v[3], "ml_max": v[4], "over_max": mm[n] / v[4], "phase": rows[n]["phase"], "score": rows[n]["score"], "measured": 0 if mm[n] > v[4] else 1} for n, v in g.items()}
    v = [q for q in b.values() if q["score"]]
    out["bilek_mond"] = {"rows": b, "n": len(v), "right": sum(q["phase"] == q["measured"] for q in v), "missing": sum(q["measured"] == 0 for q in v)}
    w = [q for n, q in u.items() if q["set"] != "gc" and q["decided"]]
    n = len(w) + len(v)
    r = sum(q["phase"] == q["measured"] for q in w) + out["bilek_mond"]["right"]
    miss = sum(q["measured"] == 0 for q in w) + out["bilek_mond"]["missing"]
    out["with_bilek_mond"] = {"n": n, "right": r, "share": r / n, "all_phi0": miss / n}
    out["deep_without_missing_mass"] = sorted([n for n, q in u.items() if q["set"] == "group" and q["measured"] == 1])
    out["shallow_with_missing_mass"] = sorted([n for n, q in u.items() if q["phase"] == 1 and q["measured"] == 0 and q["decided"]])
    # satellites of the Milky Way are the best known case against the rule: shallow wells, missing mass (note V67) ; not counted here
    return out


def filament_effect():
    t = _load("t130", "130_tour47_controles_v97.py")
    d = t.depths()
    r = json.load(open(os.path.join(BASE, "results", "tour48_escalier_v98.json"), encoding="utf-8"))["dbi"]
    return [{"inverse_mu_mpc": q["inverse_mu_mpc"], "hold": q["hold"], "shift_over_hold": q["shift_rms"] / q["hold"], "share_held": {str(n): float(np.mean(d < q["hold"] - n * q["shift_rms"])) for n in (0, 1, 2)}} for q in r]


def group_dust(kf):
    """Dust at rest in the 16 groups today: ratio R once the dust is counted with the baryons."""
    ob, tot, (_, rows) = D.objects(), D.totals(), D.compare()
    names = [n for n in ob if ob[n]["set"] == "group"]
    r = np.array([np.geomspace(1e-3, 5.0, 360) for _ in names])
    gb = np.array([np.exp(np.interp(np.log(a), np.log(D.R), np.log(M.G * ob[n]["mb"] / D.R**2))) for n, a in zip(names, r)])
    sup = np.array([1.5 * tot[n] * M.OD / M.OM for n in names])       # supply: 1.5 times the mass inside r_Delta, adopted
    z = E.settle(kf, 0.0, r, gb, sup, D.GE)
    md = M.at(r, z["m"], np.array([ob[n]["rm"] for n in names]))
    mb, ra = np.array([rows[n]["m_baryons"] for n in names]), np.array([rows[n]["ratio"] for n in names])
    new = ra / (1 + md / mb)
    good = lambda v: int(np.sum((v < 1.5) & (v > 1 / 1.5)))  # noqa: E731
    return {"n": len(names), "good_without_dust": good(ra), "median_without_dust": float(np.median(ra)), "good": good(new), "median_ratio": float(np.median(new)), "supply_exhausted": int(z["full"].sum())}


def _groups(a):
    x, d, zt = a
    q = E.score((x, d, 0.01), z_top=zt)
    return {"spacing": x, "height": d, "width": 0.01, "z_top": zt, "n_steps": q["n_steps"], "held_depth": q["n_steps"] * d, "t": q["t_cosmic"], "galaxies": q["galaxies"], "far": q["far"], "pass": all(q["pass"].values()),
            "groups": group_dust(E.stairs(x, d, 0.01, zt))}


def group_stairs(p):
    return p.map(_groups, [(x, d, zt) for x, zt in ((1.5, 10.0), (2.0, 10.0), (2.0, 20.0)) for d in (1e-6, 1.2e-6, 1.5e-6, 1.8e-6, 2.2e-6, 3e-6)], chunksize=1)


if __name__ == "__main__":
    if sys.argv[1:] == ["groupes"]:
        M.objects(), M.displacement()
        with Pool(max(1, os.cpu_count() or 2)) as p:
            g = group_stairs(p)
        res = json.load(open(OUT, encoding="utf-8"))
        res["group_stairs"] = M.rnd(g)
        json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        for q in res["group_stairs"]:
            print(q["spacing"], q["height"], q["z_top"], "%.1e" % q["held_depth"], q["pass"], q["groups"])
        sys.exit()
    z = json.load(open(os.path.join(BASE, "results", "tour48_escalier_v98.json"), encoding="utf-8"))
    good = [{**q, "z_top": ST["z_top"]} for q in z["rows"] if all(q["pass"].values())] + [{**q, "z_top": ST["z_top_control"]} for q in z["rows_z10"] if all(q["pass"].values())]
    M.objects(), M.displacement()
    with Pool(max(1, os.cpu_count() or 2)) as p:
        rows = p.map(_stairs, good, chunksize=1)
        g = group_stairs(p)
    res = M.rnd({"stairs": rows, "rule": rule(), "filaments": filament_effect(), "group_stairs": g})
    json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for q in res["stairs"]:
        sh = q["share_by_z"]
        print(q["spacing"], q["height"], q["width"], q["z_top"], "T", q["t_large"], q["t_large_double_steps"], "| min share z<=2:", min(v for k, v in sh.items() if float(k) <= 2), "z<=3:", min(sh.values()), "| far max", max(q["far_by_z"].values()), q["far_radii"], "| jy", {k: v[0] for k, v in q["jy"].items()}, "| amas", q["clusters"])
        print("   phase", q["phase"])
    print(json.dumps({k: res[k] for k in ("rule", "filaments")}, indent=1, ensure_ascii=False))
