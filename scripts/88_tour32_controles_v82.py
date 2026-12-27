#!/usr/bin/env python3
"""Note V82, tour 32 : contrôles ajoutés après coup, une fois le résultat connu.

    python scripts/88_tour32_controles_v82.py    # environ 6 min, deux processus
Sortie : results/tour32_controles_apres_coup_v82.json

1. KiDS par échantillonnage emboîté (l'échantillonnage d'importance y est peu sûr pour MOND). 2. Gaz fixé exactement à la mesure. 3. Combien de gaz faut-il à MOND ?
4. A priori plus large sur le champ externe. 5. Données fictives tirées des meilleurs ajustements. 6. Ce que chaque modèle paie en a priori étirés.
"""
import importlib.util
import json
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour32_controles_apres_coup_v82.json")
_s = importlib.util.spec_from_file_location("ga87", os.path.join(BASE, "scripts", "87_tour32_gaz_chaud_v82.py"))
W = importlib.util.module_from_spec(_s)
sys.modules["ga87"] = W
_s.loader.exec_module(W)
with open(W.OUT, encoding="utf-8") as fh:
    RES = json.load(fh)


class Fixed(W.Fit):
    """Gas mass fixed: measured value times `heavy` for the three heaviest bins, times `rest` for the others."""

    def __init__(self, name, d, heavy=1.0, rest=1.0, **k):
        super().__init__(name, d, **k)
        self.f = [np.log10(heavy if c["lms"] > W.Q["heavy_above_lms"] else rest) for c in d["curves"]]

    def shift(self, i, o):
        return np.full(len(o["mass"]), self.f[i])


def job(a):
    k = a[0]
    if k == "kids":
        import dynesty
        _, n, mode = a
        f = W.Fit(n, W.data("kids"), mode=mode)
        s = dynesty.NestedSampler(lambda u: float(f.loglike(u)[0]), lambda x: norm.ppf(np.clip(x, 1e-12, 1 - 1e-12)), len(f.p), nlive=500, sample="rwalk", rstate=np.random.default_rng(9))
        s.run_nested(dlogz=0.1, print_progress=False)
        r = s.results
        w = np.exp(r.logwt - r.logz[-1])
        w /= w.sum()
        o = f.values(r.samples)
        return a, {"lnZ": float(r.logz[-1]), "err": float(r.logzerr[-1]), "posterior": {q: [float(w @ v), float(np.sqrt(w @ (v - w @ v) ** 2))] for q, v in o.items()}}
    if k == "fixed":
        _, n, key, h, q = a
        r = Fixed(n, W.data(key), heavy=h, rest=q).fit(n=6000, polish=4)
        return a, {x: r[x] for x in ("lnZ", "chi2_per_n", "ess", "p_value")} | {"e": r["posterior"]["e"]}
    if k == "wide_e":
        keep = list(W.R["log10_e"])
        W.R["log10_e"][1] = 0.8
        r = W.Fit("MOND", W.data()).fit(n=6000, polish=4)
        W.R["log10_e"][:] = keep
        return a, {x: r[x] for x in ("lnZ", "chi2_per_n", "ess")} | {"e": r["posterior"]["e"]}
    _, truth, seed = a                                                                     # synthetic data drawn from the best fit of one model
    d = W.data()
    y = W.Fit(truth, d).predict(np.array([RES["fits"]["official"][truth]["u_mode"]]))[0][0]
    y = y + np.linalg.cholesky(d["C"]) @ np.random.default_rng(300 + seed).standard_normal(len(d["y"]))
    z = {n: W.Fit(n, {**d, "y": y}).fit(n=3000, polish=2, starts=600)["lnZ"] for n in ("LCDM", "MOND")}
    return a, z["LCDM"] - z["MOND"]


HEAVY = (1.0, 2.0, 3.0, 4.0, 6.0, 8.0)


def main():
    W.P.halo_grid(), W.X66.tables(), W.boost("MOND"), W.boost("mu2D")
    js = [("kids", "MOND", "official"), ("kids", "VCG", "official"), ("kids", "LCDM", "official"), ("kids", "MOND", "none"), ("fixed", "VCG", "all", 1.0, 1.0), ("fixed", "MOND", "heavy", 1.0, 1.0), ("wide_e",)]
    js += [("fixed", "MOND", "all", h, 1.0) for h in HEAVY] + [("draw", t, s) for t in ("LCDM", "MOND") for s in range(8)]
    with mp.get_context("fork").Pool(2) as pool:
        q = dict(pool.imap_unordered(job, js, chunksize=1))
    zl = {k: RES["fits"][k]["LCDM"]["lnZ"] for k in ("official", "heavy")}
    o = {"script": "scripts/88_tour32_controles_v82.py", "kids_nested": {f"{n}_{m}": q[("kids", n, m)] for _, n, m in js[:4]}}
    k = {a: v["lnZ"] for a, v in o["kids_nested"].items()}
    o["kids"] = {"d_LM": k["LCDM_official"] - k["MOND_official"], "d_LV": k["LCDM_official"] - k["VCG_official"], "d_VM": k["VCG_official"] - k["MOND_official"], "gas_cost_for_MOND": k["MOND_none"] - k["MOND_official"]}
    o["gas_fixed"] = {"MOND": q[("fixed", "MOND", "all", 1.0, 1.0)] | {"d_LM": zl["official"] - q[("fixed", "MOND", "all", 1.0, 1.0)]["lnZ"]}, "VCG": q[("fixed", "VCG", "all", 1.0, 1.0)] | {"d_LV": zl["official"] - q[("fixed", "VCG", "all", 1.0, 1.0)]["lnZ"]},
                      "MOND_heavy_alone": q[("fixed", "MOND", "heavy", 1.0, 1.0)] | {"d_LM": zl["heavy"] - q[("fixed", "MOND", "heavy", 1.0, 1.0)]["lnZ"]}}
    o["heavy_gas_factor"] = [[h, zl["official"] - q[("fixed", "MOND", "all", h, 1.0)]["lnZ"], q[("fixed", "MOND", "all", h, 1.0)]["chi2_per_n"]] for h in HEAVY]
    o["wide_external_field"] = q[("wide_e",)] | {"d_LM": zl["official"] - q[("wide_e",)]["lnZ"]}
    o["expected_from_best_fits"] = {f"{t}_true": {"mean": float(np.mean([q[("draw", t, s)] for s in range(8)])), "min": float(min(q[("draw", t, s)] for s in range(8))), "max": float(max(q[("draw", t, s)] for s in range(8)))} for t in ("LCDM", "MOND")}
    o["prior_cost"] = {n: float(np.sum(np.square(f["u_mode"]))) for n, f in RES["fits"]["official"].items()}
    m = RES["fits"]["official"]["MOND"]
    g, a = m["posterior"], W.anchors()
    o["gas_wanted_by_MOND_over_measured"] = {f"{10**x:.1e}": float(10 ** (g["gas"][0] + e * g[f"gas{i + 1}"][0])) for i, (x, e) in enumerate(zip(a["lms"], a["err"]))}
    return o


if __name__ == "__main__":
    res = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))
