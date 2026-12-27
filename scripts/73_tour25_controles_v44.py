#!/usr/bin/env python3
"""Note V75, tour 25 : contrôles ajoutés après coup, une fois le résultat du script 72 connu (section 53).

    python scripts/73_tour25_controles_v44.py    # environ 3 min
Sortie : results/tour25_controles_apres_coup_v44.json

1. Ce qui cache la VCG : champ externe mieux connu, voisinage mieux connu, plancher plus bas, tout à la fois.
2. Lentillage et satellites ajustés ensemble, avec les mêmes nuisances.
3. Baisse de la vitesse entre 250 et 800 kpc, selon le champ externe.
4. Chance de dépasser 5 sigma, si le modèle vrai est celui indiqué, pour une analyse puis pour deux analyses indépendantes.
"""
import importlib.util
import json
import math
import multiprocessing as mp
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import least_squares
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour25_controles_apres_coup_v44.json")
_s = importlib.util.spec_from_file_location("p72", os.path.join(BASE, "scripts", "72_tour25_puissance_v44.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)
C0 = T.NU["log10_e"][0]
WHAT = {"official": {}, "e_known_0.2": {"log10_e": [C0, 0.2]}, "e_known_0.1": {"log10_e": [C0, 0.1]}, "environment_known": {"env": [-0.2, 0.2]},
        "floor_2": {"floor": 0.02}, "e_0.1_floor_2": {"log10_e": [C0, 0.1], "floor": 0.02}, "e_0.1_environment": {"log10_e": [C0, 0.1], "env": [-0.2, 0.2]},
        "all_three": {"log10_e": [C0, 0.1], "env": [-0.2, 0.2], "floor": 0.02}}
CASES = [("1", "VCG", "MOND"), ("1", "LCDM", "VCG"), ("1", "VCG", "LCDM"), ("2", "VCG", "MOND"), ("2", "LCDM", "VCG"), ("2", "VCG", "LCDM"), ("1", "VCG", "mu2D"), ("1", "mu2D", "VCG")]


def _job(a):
    (s, t, w), k = a
    return a, T.Lensing(T.SIG[s], **WHAT[k]).power(t, w)


def joint(a):
    """Lensing (signature 2) and satellites together: same M*, baryons, blue halo and external field; independent systematic floors."""
    truth, wrong = a
    L, S = T.Lensing(T.SIG["2"]), T.Satellites()
    y, v = L.signal(truth, T.P0), S.signal(truth, np.zeros(7))
    W = np.linalg.inv(np.linalg.cholesky(L.cov(y)))
    U = np.linalg.inv(np.linalg.cholesky(np.diag(v**2 / (2 * S.n)) + S.floor**2 * np.outer(v, v) * S.q))
    c, r = T.R19["common_mass_prior_dex"], T.R19["red_blue_prior_dex"][0]

    def f(x):
        p = x[:9]
        q = np.array([p[0], p[1], (c * p[3] - 0.5 * r * p[4]) / math.hypot(c, 0.5 * r), p[5], p[6], x[9], x[10]])
        return np.r_[W @ (y - L.signal(wrong, p)), U @ (v - S.signal(wrong, q)), p[T.GAUSS], x[9:]]
    lo, hi = np.r_[-5.0, -5, 0, -5, -5, -5, -5, -1, -1, -5, -5], np.r_[5.0, 5, 1, 5, 5, 5, 5, 1, 1, 5, 5]
    rng, best = np.random.default_rng(73), np.inf
    for e in np.linspace(-2.5, 2.5, 21):
        x0 = np.r_[0.6 * rng.standard_normal(2), rng.uniform(0.1, 0.9), 0.6 * rng.standard_normal(3), e, rng.uniform(-0.9, 0.9, 2), 0.5 * rng.standard_normal(2)]
        best = min(best, 2 * least_squares(f, x0, bounds=(lo, hi), diff_step=2e-3, x_scale=np.r_[1.0, 1, 0.3, 1, 1, 1, 1, 0.5, 0.5, 1, 1]).cost)
    return f"{truth}_true_{wrong}_rejected", math.sqrt(best)


def main():
    o = {"script": "scripts/73_tour25_controles_v44.py", "what_hides_it": {k: {} for k in WHAT}}
    with mp.Pool(2) as pool:
        for ((s, t, w), k), z in pool.imap_unordered(_job, [(c, k) for k in WHAT for c in CASES]):
            o["what_hides_it"][k][f"{s}/{t}_true_{w}_rejected"] = z
        o["lensing_and_satellites"] = dict(pool.map(joint, [("LCDM", "VCG"), ("VCG", "MOND"), ("VCG", "LCDM"), ("MOND", "VCG")], chunksize=1))
    with open(T.OUT, encoding="utf-8") as fh:
        b = json.load(fh)["binaries"]["official"]
    o["velocity_drop_250_800"] = {}
    for e in (-4.0, C0, -1.5):                                       # e = g_ext / 1.2e-10 m/s^2
        u = np.array([0, 0, 0, 0, (e - C0) / T.NU["log10_e"][1], 0, 0.0])
        v = {m: np.sqrt(np.interp(np.log([250.0, 800.0]), T.S.LG, T.v2_model(m, u))) for m in T.MODELS}
        o["velocity_drop_250_800"][str(e)] = {m: float(1 - x[1] / x[0]) for m, x in v.items()}
    p = lambda z: float(norm.sf(T.R["threshold_sigma"] - z))  # noqa: E731
    z = {"LCDM_true_lensing": o["what_hides_it"]["official"]["2/LCDM_true_VCG_rejected"], "LCDM_true_lensing_and_satellites": o["lensing_and_satellites"]["LCDM_true_VCG_rejected"],
         "MOND_true_lensing_and_satellites": o["lensing_and_satellites"]["MOND_true_VCG_rejected"], **{f"newton_true_binaries_{x}_kau": b[x]["DR5"] for x in ("8.3", "9.5", "14")}}
    o["chance_of_5_sigma"] = {k: {"Z": v, "one_analysis": p(v), "two_independent": p(v) ** 2} for k, v in z.items()}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    for k, v in o["what_hides_it"].items():
        print(f"{k:20s}", {a.replace("_true_", ":").replace("_rejected", ""): round(x, 2) for a, x in sorted(v.items())})
    print(json.dumps({k: o[k] for k in ("lensing_and_satellites", "velocity_drop_250_800", "chance_of_5_sigma")}, indent=1))


if __name__ == "__main__":
    main()
