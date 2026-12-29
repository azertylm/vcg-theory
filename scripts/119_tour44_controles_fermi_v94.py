#!/usr/bin/env python3
"""Note V94, tour 44 : contrôles faits APRÈS avoir vu le résultat du script 118 (règle gelée : « signal crédible »).

    python scripts/119_tour44_controles_fermi_v94.py            # environ 3 min
Sortie : results/tour44_controles_fermi_v94.json

1. Mélanges plus nombreux. 2. Sans Willman 1, sans Carina III, sans les deux. 3. Willman 1 peut-être vide, ou facteur J plus faible.
4. Sources ordinaires dont l'intensité ne dépend pas du facteur J. 5. Fausses alertes et puissance de la règle gelée, par simulation.
6. Les galaxies qui devraient briller et ne brillent pas.
"""
import importlib.util
import json
import math
import os

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour44_controles_fermi_v94.json")


def _mod(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


F = _mod("t118", "118_tour44_fermi_v94.py")
LM, LS = F.LM, F.LS


def verdict(T, lj, n=4000, seed=9):
    q, d, p = F.shuffled(T, lj, n, seed), F.duel(T), F.peak(T)
    return {"TS": p[0], "mass_gev": 10 ** LM[p[1]], "sigmav": 10 ** LS[p[2]], "p_shuffle": q["p"], "S_over_C": d["S_over_C"], "ln_S_over_0": d["ln_S_over_0"]}


def duel_flux(T, lj):
    """sources ordinaires : même loi d'intensité pour toutes les galaxies, quel que soit leur facteur J"""
    a, b = F.box()[0].ravel(), F.box()[1].ravel()
    ref = float(np.median(lj))
    s = F.lnmean(T.sum(0)[F.box()] / 2)
    U = F.shift(T, ref - lj)[:, a][:, :, b]                                      # intensité mesurée comme si toutes avaient le même facteur J
    A = np.array([F.lnmean(u / 2) for u in U])
    q = (np.arange(2000) + 0.5) / 2000
    c = F.lnmean(np.array([np.sum(np.logaddexp(np.log1p(-x), math.log(x) + A)) for x in q]))
    return math.exp(s - c)


def simulations(T, lj, m, sv, n=1000, seed=3):
    """fausses alertes (rien, ou sources ordinaires) et puissance (vrai signal) de la règle gelée, sensibilités réelles à la masse préférée"""
    rng = np.random.default_rng(seed)
    sens = F.sensitivities(T, m) * 10 ** (lj - 18)
    bx = np.ix_([0], F.box()[1].ravel())
    o = {}
    for name, a in (("nothing", {"sv": 0.0}), ("eight_ordinary_sources", {"sv": 0.0, "hot": 8}), ("true_signal", {"sv": sv, "scatter": 0.25})):
        r = []
        for _ in range(n):
            U = F.invented(lj, sens, rng=rng, **a)
            d = F.duel(U, bx)
            r.append((F.peak(U)[0], F.shuffled(U, lj, 200, int(rng.integers(1e9)))["p"], d["S_over_C"]))
        r = np.array(r)
        o[name] = {"rule_passed": float(np.mean((r[:, 1] <= 0.01) & (r[:, 2] >= 20))), "p_below_0.01": float(np.mean(r[:, 1] <= 0.01)), "S_over_C_above_20": float(np.mean(r[:, 2] >= 20)), "TS_above_10": float(np.mean(r[:, 0] >= 10)), "TS_above_17": float(np.mean(r[:, 0] >= 17.2)), "median_TS": float(np.median(r[:, 0]))}
    return o


def main():
    d = F.load()
    T, lj, nm = d["bb"].astype(float), d["logj"], [str(x) for x in d["names"]]
    o = {"script": "scripts/119_tour44_controles_fermi_v94.py", "all_20000_shuffles": F.shuffled(T, lj, 20000, 7)}
    w, c = nm.index("Willman_1"), nm.index("Carina_III")
    o["removed"] = {k: verdict(np.delete(T, i, 0), np.delete(lj, i)) for k, i in (("Willman 1", [w]), ("Carina III", [c]), ("Willman 1 et Carina III", [w, c]))}
    o["tau_without_willman_1"] = verdict(np.delete(d["tau"].astype(float), w, 0), np.delete(lj, w))
    p = np.where(np.arange(50) < 30, 0.02, 0.20)
    E = F.may_be_empty(T, p)
    o["may_be_empty"] = {"S_over_C": math.exp(F.lnmean(E.sum(0)[F.box()] / 2) - F.duel(T)["ln_C_over_0"]), "TS": F.peak(E)[0]}
    o["willman_1_J_lower"] = {}
    for z in (0.3, 0.6, 1.0):
        s = np.zeros(50)
        s[w] = -z
        o["willman_1_J_lower"][str(z)] = verdict(F.shift(T, s), lj + s)
    o["S_over_C_with_flux_prior"] = {"all": duel_flux(T, lj), "without_willman_1": duel_flux(np.delete(T, w, 0), np.delete(lj, w)), "benchmark": duel_flux(T[:42], lj[:42]), "measured": duel_flux(T[:30], lj[:30])}
    t0, m0, k0 = F.peak(T)
    o["simulations"] = simulations(T, lj, m0, 10 ** LS[k0])
    order = np.argsort(-lj)[:14]
    o["brightest_expected"] = [{"name": nm[i], "log10_J": float(lj[i]), "J_error_dex": float(d["sj"][i]), "TS_at_common_fit": float(T[i, m0, k0]), "own_best_TS": float(T[i].max()), "own_mass_gev": float(10 ** LM[np.unravel_index(np.argmax(T[i]), T[i].shape)[0]])} for i in order]
    o["special_eight"] = [{"name": nm[i], "log10_J": float(lj[i]), "TS_at_common_fit": float(T[i, m0, k0]), "own_best_TS": float(T[i].max())} for i in range(42, 50)]
    r = np.argsort(np.argsort(lj)), np.argsort(np.argsort(T[:, m0, :].max(1)))
    o["rank_correlation_J_TS"] = float(np.corrcoef(*r)[0, 1])
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    print(json.dumps(o, indent=1))


if __name__ == "__main__":
    main()
