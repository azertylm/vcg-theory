#!/usr/bin/env python3
"""Note V73, tour 23 : contrôles ajoutés après avoir vu le résultat (section 49).

    python scripts/69_tour23_controles_v44.py          # environ 1 min
Sortie : results/tour23_controles_v44.json
"""
import importlib.util
import json
import math
import os

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour23_controles_v44.json")
_s = importlib.util.spec_from_file_location("pa68", os.path.join(BASE, "scripts", "68_tour23_particules_v44.py"))
P = importlib.util.module_from_spec(_s)
_s.loader.exec_module(P)
R, FAM = P.R, P.FAM
AXES = (("wimp", "sigma_si_cm2"), ("axion", "coupling"), ("ultralight", "mass_ev"), ("sterile", "sin2_2theta"), ("sub_gev", "sigma_e_cm2"), ("sidm", "sigma_over_m"))


def both_edges(L, v, n=1000):
    """Random boxes, both edges of the limited axis free (1 dex, 0.5 dex for the axion coupling), departure shares drawn as in the official test."""
    rng = np.random.default_rng(24)
    keep = {a: list(P.BOX[a][b]) for a, b in AXES}
    pr = np.array(R["prior"][v], float) / 100
    w = np.empty((n, 5))
    for i in range(n):
        for a, b in AXES:
            lo, hi = np.log10(keep[a]) if a == "axion" else keep[a]
            s = 0.5 if a == "axion" else 1.0
            lo, hi = lo + s * rng.standard_normal(), hi + s * rng.standard_normal()
            hi = max(hi, lo + 0.5)
            P.BOX[a][b] = [10**lo, 10**hi] if a == "axion" else [lo, hi]
        q = rng.dirichlet(R["random_boxes"]["dirichlet"] * pr)
        w[i] = P.update(q, R["kappa"][v], L.fractions(v))
    for a, b in AXES:
        P.BOX[a][b] = keep[a]
    return {"first": {k: float(np.mean(np.argmax(w, 1) == i)) for i, k in enumerate(FAM)}, "p10_p50_p90": {k: np.percentile(w[:, i], (10, 50, 90)).tolist() for i, k in enumerate(FAM)}}


def main():
    L = P.Limits()
    f = {v: L.fractions(v) for v in ("gemini", "claude")}
    k = R["kappa"]["claude"]
    out = {"script": "scripts/69_tour23_controles_v44.py"}
    out["equal_priors"] = {"claude": dict(zip(FAM, P.update([20] * 5, k, f["claude"]))), "gemini": dict(zip(FAM, P.update([20] * 5, R["kappa"]["gemini"], f["gemini"])))}
    out["pure_bayes"] = dict(zip(FAM, P.update(R["prior"]["claude"], [1.0] * 5, f["claude"])))
    out["both_edges"] = {v: both_edges(L, v) for v in f}
    # share of the change due to the axion being little searched: what if haloscopes and stars had covered 60 % of its box, like the WIMP?
    g = list(f["claude"])
    g[1] = f["claude"][0]
    out["axion_as_tested_as_wimp"] = dict(zip(FAM, P.update(R["prior"]["claude"], k, g)))
    a, b = np.log10(P.BOX["axion"]["coupling"])
    h, xh = P.above(L.halo, a, b), L.xh
    dx = xh[1] - xh[0]
    lo, hi = -6.0, -1.0                                              # narrower axion mass window, 1 micro-eV to 0.1 eV
    out["axion_window_1ueV_100meV"] = float((h.sum() * dx + math.log10(0.1 / R["axion"]["sn1987a_mass_ev"]["value"])) / (hi - lo))
    out["axion_mass_decades"] = {"haloscopes_touching_the_band": float(np.sum(h > 0) * dx), "ksvz_1.92": float(np.sum(L.halo < math.log10(1.92)) * dx), "dfsz_0.75": float(np.sum(L.halo < math.log10(0.75)) * dx), "box": 10.0}
    # reconstructed curves moved by a fixed amount
    r = {}
    lz, low = L.lz.copy(), L.low.copy()
    for s in (-0.2, 0.2):
        L.lz, L.low = lz + s, low + s
        r[f"lz_{s:+.1f}_dex"] = L.wimp("claude")
    L.lz, L.low = lz, low
    e = {q: v.copy() for q, v in L.e.items()}
    for s in (-1.0, 1.0):
        m = L.xe < math.log10(30)
        L.e = {q: np.where(m, v + s, v) for q, v in e.items()}
        r[f"light_masses_{s:+.0f}_dex"] = {v: L.dark(v) for v in f}
    L.e = e
    out["reconstructed_curves"] = r
    out["base"] = f
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(json.dumps(o, indent=1, ensure_ascii=False))
