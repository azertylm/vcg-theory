#!/usr/bin/env python3
"""Note V79, tour 29 : contrôles ajoutés après coup, une fois le résultat du script 80 connu.

    python scripts/81_tour29_controles_v79.py    # environ 4 min
Sortie : results/tour29_controles_apres_coup_v79.json

1. Pourquoi l'échantillon réaliste efface P/D : largeur en masse, ou mélange des séparations ? 2. Effet du biais d'Eddington sur P/D.
3. Ce qu'il faudrait améliorer pour le test à trois piles, et combien de galaxies. 4. Rôle du champ externe à travers les fausses paires.
"""
import importlib.util
import json
import math
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour29_controles_apres_coup_v79.json")
_s = importlib.util.spec_from_file_location("tr80", os.path.join(BASE, "scripts", "80_tour29_paire_ou_double_v79.py"))
Q = importlib.util.module_from_spec(_s)
sys.modules["tr80"] = Q
_s.loader.exec_module(Q)
S, B, C = Q.S, Q.B, Q.C
MO = (("MOND", "LCDM"),)
BETTER = {"official": {}, "field_0.1_dex": {"e_sigma": 0.1}, "mass_0.05_dex": {"mass": 0.05}, "pair_halo_0.03": {"q": (1.0, 0.03)}, "all_three": {"e_sigma": 0.1, "mass": 0.05, "q": (1.0, 0.03)}}


def tables(width, seps, rel="table", models=("LCDM", "MOND", "VCG")):
    """Same as Q.build, with another mass width and other separations."""
    x5, w5 = width * B.X5, B.W5
    wd = np.array(seps) ** 0.3 / np.sum(np.array(seps) ** 0.3)
    grid = lambda m: Q.LEG if m != "LCDM" else Q.LEG[Q.IE:Q.IE + 1]  # noqa: E731
    with mp.get_context("fork").Pool(2) as pool:
        q = dict(pool.imap_unordered(Q._pair_job, [(m, float(le), float(x), d, rel) for m in models for le in grid(m) for x in x5 for d in seps], chunksize=4))
        h = dict(pool.imap_unordered(Q._heavy_job, [(m, float(le), x5, w5, rel) for m in models for le in grid(m)], chunksize=1))
    o = {}
    for m in models:
        a = [np.array([sum(u * v * q[(m, float(le), float(x), d, rel)][i] for x, u in zip(x5, w5) for d, v in zip(seps, wd)) for le in grid(m)]) for i in range(3)]
        o[m] = {"P": a[0], "S": a[1], "common": a[2], "D": np.array([h[(m, float(le))] for le in grid(m)])}
    return o


def needed(tab, n, f0, g, z, **k):
    """Factor on the three samples (with Rubin sources) for a given significance in both directions."""
    x = np.geomspace(0.1, 1000, 41)
    v = np.maximum.accumulate([Q.Stacks(tab, {a: b * y for a, b in n.items()}, f0, "both", gain=g, **k).both("MOND", "LCDM")["min"] for y in x])
    return float(np.exp(np.interp(z, v, np.log(x)))) if v[-1] > z else None


def main():
    with open(Q.OUT, encoding="utf-8") as fh:
        A = json.load(fh)
    n, f0 = {k: A["lenses"][k] if k == "pairs" else A["lenses"][k]["now"] for k in ("pairs", "single", "heavy")}, A["false_pairs"]
    g = Q.T.source_gain() * Q.P28["power"]["pairs_gain_rubin"]
    mix = (100.0, 150.0, 200.0, 250.0, 300.0)
    T = {"reference": tables(1e-6, (200.0,)), "separations_only": tables(1e-6, mix), "mass_0.13_only": tables(0.13, (200.0,)), "mass_0.2_only": tables(0.2, (200.0,)), "mass_0.13_and_separations": tables(0.13, mix), "mass_0.2_and_separations": tables(0.2, mix)}
    o = {"script": "scripts/81_tour29_controles_v79.py", "sample": {}}
    for k, t in T.items():
        r = Q.ratios(t, f0)
        o["sample"][k] = {"LCDM": r["LCDM"]["true"], "MOND": r["MOND"]["true"], "VCG": r["VCG"]["true"], "rubin": {u: v["MOND_vs_LCDM"] for u, v in Q.powers(t, n, f0, MO, gain=g).items()}}
    o["mixed_0.13"] = {"now": Q.powers(T["mass_0.13_and_separations"], n, f0), "rubin": Q.powers(T["mass_0.13_and_separations"], n, f0, gain=g)}
    # Eddington: the heavy galaxies are really lighter than their label
    dm = A["lenses"]["differential_eddington_dex"]
    o["eddington"] = {"shift_dex": dm}
    for m in ("MOND", "LCDM", "VCG"):
        a, b = (float(np.interp(math.log(300), S.LRT, Q.heavy(m, Q.LEG[Q.IE], 0.0, x, 0.0, "table"))) for x in (0.0, dm))
        o["eddington"][m] = {"ratio_multiplied_by": a / b}
    e = lambda x: float(np.interp(math.log(300), S.LRT, Q.heavy("MOND", Q.LEG[Q.IE], 0.0, x, 0.0, "table")))  # noqa: E731
    o["mond_slope_with_mass_at_300_kpc"] = math.log10(e(0.05) / e(-0.05)) / 0.1
    # what to improve
    line = {"MOND": T["mass_0.13_and_separations"]["MOND"], **tables(0.13, mix, "line", ("LCDM",))}
    real = T["mass_0.13_and_separations"]
    o["improve"] = {k: {"reference": Q.Stacks(T["reference"], n, f0, "both", gain=g, **v).both("MOND", "LCDM"), "mixed_0.13": Q.Stacks(real, n, f0, "both", gain=g, **v).both("MOND", "LCDM"), "mixed_0.13_line": Q.Stacks(line, n, f0, "both", gain=g, **v).both("MOND", "LCDM")} for k, v in BETTER.items()}
    o["needed_factor"] = {f"{z}_sigma": {a: {k: needed(t, n, f0, g, z, **BETTER[k]) for k in ("official", "all_three")} for a, t in (("mixed_0.13", real), ("mixed_0.13_line", line))} for z in (3, 5)}
    # external field seen through the false pairs
    t = T["reference"]["MOND"]
    at = lambda y: float(np.interp(math.log(300), S.LRT, y))  # noqa: E731
    o["mond_by_field_at_300_kpc"] = {}
    for le in (-3.0, -2.0, -1.5, -1.0):
        i = int(np.argmin(np.abs(Q.LEG - le)))
        P, S_, D = at(t["P"][i]), at(t["S"][i]), at(t["D"][i][Q.D00][0])
        o["mond_by_field_at_300_kpc"][str(round(10**le, 4))] = {"true": P / D, "false_pairs_alone": S_ / D, "observed": ((1 - f0) * P + f0 * S_) / D}
    o["one_galaxy_twice_as_heavy_over_one"] = {m: 2 * at(T["reference"][m]["D"][0 if m == "LCDM" else Q.IE][Q.D00][0 if m == "MOND" else 3]) / at(T["reference"][m]["S"][0 if m == "LCDM" else Q.IE]) for m in T["reference"]}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    print(json.dumps(o, indent=1))


if __name__ == "__main__":
    main()
