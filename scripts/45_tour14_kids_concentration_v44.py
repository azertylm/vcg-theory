#!/usr/bin/env python3
"""Note V44, tour 14, volet 2 : contrôle LCDM sur KiDS, concentration en nuisance et mélange de masses (section 28).

    python scripts/45_tour14_kids_concentration_v44.py        # environ 1 min
Sortie : results/tour14_kids_v44.json

Même configuration que le contrôle du tour 13 (script 42) : masse de halo libre par tranche, b_eff par tranche dans [0 ; 1,5],
face à la courbe plate (amplitude libre par tranche). En plus : un seul décalage commun de concentration, avec a priori, et un
profil moyenné sur une loi log-normale de M200. Le coût de l'a priori est compris dans le Delta chi2.
"""
import importlib.util
import json
import os

import numpy as np
import yaml
from numpy.polynomial.hermite_e import hermegauss
from scipy.stats import chi2 as CHI2

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour14_kids_v44.json")
_s = importlib.util.spec_from_file_location("kids42b", os.path.join(BASE, "scripts", "42_tour13_kids_v44.py"))
K = importlib.util.module_from_spec(_s)
_s.loader.exec_module(K)
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    R14 = yaml.safe_load(fh)["round14"]
PRIORS = R14["kids_concentration_prior_dex"]
SM, SC = R14["kids_mass_scatter_dex"], R14["halo_concentration_scatter_dex"]
LM = np.arange(10.6, 14.001, 0.02)
DC = np.round(np.arange(-0.70, 0.301, 0.01), 2)
X, W = hermegauss(9)
W = W / W.sum()
RANGES = {"50-800": (50.0, 800.0), "0-800": (0.0, 800.0), "50-300": (50.0, 300.0)}


def mass(r, lm, dc, sm, sc):
    """Enclosed mass of the stack: average of NFW halos over M200 (sm dex) and concentration (sc dex, independent)."""
    ms = [(0.0, 1.0)] if sm == 0 else list(zip(sm * X, W))
    cs = [(0.0, 1.0)] if sc == 0 else list(zip(sc * X, W))
    return sum(a * b * K.m_nfw(r, lm + x, 10 ** (dc + y)) for x, a in ms for y, b in cs)


def table(b, lo, hi, sm, sc):
    """min over M200 and b_eff of chi2, for every common shift DC; also the best M200 and b_eff."""
    R, y, P = K.cut(b, hi, rmin=lo)
    v = np.array([[K.G * (10 ** b["lmb"] + mass(R, x, d, sm, sc)) / R for x in LM] for d in DC])
    c = K.quad_b(v, K.v2_2halo(R), y, P)
    f = c.reshape(len(DC), -1)
    j = f.argmin(1)
    return f.min(1), [(float(LM[i // len(K.BG)]), float(K.BG[i % len(K.BG)])) for i in j], len(R)


def flat(b, lo, hi):
    return float(K.table_decline(b, hi, rmin=lo)[0][int(np.argmin(np.abs(K.SG)))].min())


def fit(sample, rng, sm, sc):
    d = K.load(sample)
    t = [table(b, *rng, sm, sc) for b in d]
    c, n = sum(x[0] for x in t), sum(x[2] for x in t)
    fl = sum(flat(b, *rng) for b in d)
    out = {"flat_chi2": fl, "n_points": n, "standard_concentration": float(c[int(np.argmin(np.abs(DC)))]) - fl}
    for s in list(PRIORS) + [None]:
        tot = c + (0 if s is None else (DC / s) ** 2)
        i = int(tot.argmin())
        k = 2 * len(d) + 1
        out["free" if s is None else f"prior_{s}"] = {"delta_chi2": float(tot[i]) - fl, "delta_chi2_data_only": float(c[i]) - fl, "c_ratio": float(10 ** DC[i]),
                                                      "p_value_data": float(CHI2.sf(c[i], n - k)), "log10_m200": [x[1][i][0] for x in t], "b_eff": [x[1][i][1] for x in t]}
    return out


def main():
    out = {"script": "scripts/45_tour14_kids_concentration_v44.py", "mass_scatter_dex": SM, "concentration_scatter_dex": SC, "results": {}}
    for s in ("All", "LTG", "ETG"):
        out["results"][s] = {r: {lab: fit(s, x, *k) for lab, k in (("single", (0, 0)), ("mass_mixing", (SM, 0)), ("mass_and_c_mixing", (SM, SC)))} for r, x in RANGES.items()}
    g = lambda s: out["results"][s]["50-800"]["mass_mixing"]["prior_0.15"]["delta_chi2"]  # noqa: E731
    out["rules"] = {"All": g("All"), "LTG": g("LTG"), "mine_repair_below_10": bool(g("All") < 10), "mine_confirm_20": bool(g("All") >= 20),
                    "gemini_tension": bool(g("All") >= 20 or g("LTG") >= 12)}
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    for s, a in o["results"].items():
        for r, b in a.items():
            for lab, c in b.items():
                print(s, r, lab, "std %.1f" % c["standard_concentration"], *("%s: %.1f (data %.1f) c=%.2f p=%.2g" % (k, v["delta_chi2"], v["delta_chi2_data_only"], v["c_ratio"], v["p_value_data"]) for k, v in c.items() if isinstance(v, dict)))
    print(o["rules"], o["results"]["All"]["50-800"]["mass_mixing"]["prior_0.15"])
