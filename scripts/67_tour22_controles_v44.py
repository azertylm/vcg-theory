#!/usr/bin/env python3
"""Note V44, tour 22 : contrôles ajoutés après avoir vu le résultat (section 47).

    python scripts/67_tour22_controles_v44.py          # environ 15 min
Sortie : results/tour22_controles_v44.json
"""
import importlib.util
import json
import math
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.stats import chi2 as CHI2

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour22_controles_v44.json")
_s = importlib.util.spec_from_file_location("ce66", os.path.join(BASE, "scripts", "66_tour22_champ_externe_v44.py"))
M = importlib.util.module_from_spec(_s)
_s.loader.exec_module(M)
S = M.S


class Exact(S.Model):
    """Round-21 single-sample model, with the exact QUMOND external field instead of the 1D form (same prior on g_ext)."""

    def typed(self, kind, u, lms, lmg, db, dr, lr):
        if self.name != "MOND+EFE":
            return super().typed(kind, u, lms, lmg, db, dr, lr)
        a, s = S.R21["efe_log10_g_over_a0"]
        le = np.clip(a + s * u[:, self.k0], S.LE[0], S.LE[-1])
        lmb = lmg + (dr if kind == "red" else db)
        c = np.stack([np.broadcast_to(le[:, None], lr.shape), np.broadcast_to(lmb[:, None], lr.shape), lr], -1)
        return np.exp(M.tables()["MOND"](c))


def differences(lo, hi):
    """Model-free: is the profile the same in two environments? chi2 of the difference, samples taken as independent."""
    d, o = M.data(lo, hi), {}
    k = len(d[0]["lr"])
    h = (64 - k - 2) / 63
    for i, j, n in ((0, 1, "poor-mid"), (1, 2, "mid-dense"), (0, 2, "poor-dense")):
        r = d[i]["y"] - d[j]["y"]
        c = float(r @ np.linalg.inv(d[i]["C"] + d[j]["C"]) @ r) * h
        o[n] = {"chi2": c, "n": k, "p_value": float(CHI2.sf(c, k)), "mean_ratio": float(np.exp(np.average(np.log(np.maximum(d[i]["y"], 1e-3) / np.maximum(d[j]["y"], 1e-3)))))}
    return o


def drop(i):
    """The same fit with one sample removed (its precision matrix is set to almost zero)."""
    d = M.data()
    d[i] = dict(d[i], P=d[i]["P"] * 1e-9)
    return d


def order_mock(a):
    """How often does an ordered MOND (or a strict LCDM) universe make the unordered MOND fit put the strongest field in the middle sample?"""
    truth, k = a
    d = M.data()
    rng = np.random.default_rng(6700 + 1000 * (truth == "MOND") + k)
    m = M.Joint(truth, d)
    while True:
        u = rng.standard_normal((1, m.dim))
        if m.ok(u)[0]:
            break
    b = np.sort(rng.uniform(*M.ENV, 3))
    for i, c in enumerate(m.curves(u)):
        d[i]["y"] = c[0] + b[i] * S.two_halo(d[i]["lr"]) + rng.multivariate_normal(np.zeros(len(d[i]["lr"])), d[i]["C"])
    f = M.Joint("MOND", d, efe="efe_wide", order_e=False).fit(6000, seed=k)
    g = M.Joint("MOND", d, efe="efe_wide").fit(6000, seed=k)
    return truth, f["probability_largest_e"]["middle40"], f["lnZ"] - g["lnZ"]


def nested_one(a):
    """Nested-sampling check of the single-sample evidences."""
    import dynesty
    from scipy.stats import norm
    s, n = a
    m = (Exact if n == "MOND+EFE" else S.Model)(n, S.data_b(s))
    q = dynesty.NestedSampler(lambda u: float(m.loglike(np.atleast_2d(u))[0]), lambda x: norm.ppf(np.clip(x, 1e-12, 1 - 1e-12)), m.dim, nlive=400, sample="rwalk", rstate=np.random.default_rng(7))
    q.run_nested(dlogz=0.1, print_progress=False)
    return s, n, float(q.results.logz[-1]), float(q.results.logzerr[-1])


def main():
    d = M.data()
    with open(M.OUT, encoding="utf-8") as fh:
        R = json.load(fh)
    z0 = {k: v["lnZ"] for k, v in R["official"]["fits"].items()}
    out = {"script": "scripts/67_tour22_controles_v44.py", "model_free": {"50-800": differences(50, 800), "300-800": differences(300, 800), "50-300": differences(50, 300)}}
    out["without"] = {s: M.compare(drop(i)) for i, s in enumerate(M.SAMPLES)}
    out["environment"] = {n: M.compare(d, env=e) for n, e in (("0_3", (0.0, 3.0)), ("-1_6", (-1.0, 6.0)), ("0_1", (0.0, 1.0)))}
    out["50-500"] = M.compare(M.data(hi=500))
    q = {"official": z0["MOND"], "gemini_unordered": M.Joint("MOND", d, order_e=False).fit()["lnZ"], "wide_ordered": M.Joint("MOND", d, efe="efe_wide").fit()["lnZ"],
         "wide_unordered": R["mond_wide_unordered"]["lnZ"]}
    out["order_cost"] = dict(q, LCDM=z0["LCDM"], cost_wide=q["wide_unordered"] - q["wide_ordered"], LCDM_minus_unordered=z0["LCDM"] - q["wide_unordered"])
    out["round21_exact"] = {}
    for s in ("clean1", "low30", "clean2", "middle40", "high30", "kids_photometric", "injection_spec", "injection_noisy"):
        x = S.data_b(s)
        f = {"LCDM": S.Model("LCDM", x).fit(), "MOND": S.Model("MOND", x).fit(), "EFE_1D": S.Model("MOND+EFE", x).fit(), "EFE_exact": Exact("MOND+EFE", x).fit()}
        out["round21_exact"][s] = {"lnZ": {k: v["lnZ"] for k, v in f.items()}, "chi2": {k: v["chi2"] for k, v in f.items()}, "ess": {k: v["ess"] for k, v in f.items()},
                                   "log10_e": {k: f[k]["posterior"]["log10_gext_over_a0"] for k in ("EFE_1D", "EFE_exact")}, "LCDM-exact": f["LCDM"]["lnZ"] - f["EFE_exact"]["lnZ"],
                                   "LCDM-1D": f["LCDM"]["lnZ"] - f["EFE_1D"]["lnZ"]}
    with mp.get_context("fork").Pool(2) as p:
        r = p.map(order_mock, [(t, k) for t in ("MOND", "LCDM") for k in range(40)], chunksize=2)
        for s, n, z, e in p.map(nested_one, [(s, n) for s in ("clean1", "low30", "middle40", "high30") for n in ("LCDM", "MOND+EFE")], chunksize=1):
            out["round21_exact"][s].setdefault("nested", {})[n] = [z, e]
    w = R["mond_wide_unordered"]["probability_largest_e"]["middle40"]
    out["order_mocks"] = {t: {"fraction_mid_largest_at_least_as_sure": float(np.mean([x[1] >= w for x in r if x[0] == t])), "fraction_cost_at_least_as_large": float(np.mean([x[2] >= out["order_cost"]["cost_wide"] for x in r if x[0] == t])),
                              "median_cost": float(np.median([x[2] for x in r if x[0] == t])), "n": 40} for t in ("MOND", "LCDM")}
    return out


def show(o):
    print(json.dumps(o["model_free"], indent=1))
    for g in ("without", "environment"):
        for k, r in o[g].items():
            print(g, k, r["order"], {a: round(b, 2) for a, b in r.items() if isinstance(b, float)}, {n: (round(f["chi2"], 1), [round(b, 2) for b in f["environment"]]) for n, f in r["fits"].items()})
    r = o["50-500"]
    print("50-500", r["order"], {a: round(b, 2) for a, b in r.items() if isinstance(b, float)})
    print(json.dumps(o["order_cost"]), json.dumps(o["round21_exact"], indent=1), json.dumps(o["order_mocks"]))
    print("FIN")


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    show(o)
