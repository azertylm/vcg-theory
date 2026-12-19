#!/usr/bin/env python3
"""Note V44, round 3: the whole comparison DC14 / mu_2D by nested sampling (about 30 min on 2 cores, dynesty;
not run by the audit).

Script 20 computed the DC14 evidence of all 62 galaxies by nested sampling. This script does the same for
mu_2D (a0 = 0.77e-10, its round-2 sigma_int), with the settings of script 19, so that the comparison no
longer rests on the Laplace approximation for either model.

Reads results/tour3_domaine_v44.json, writes results/tour3_nested_complet_v44.json.
"""
import importlib.util
import json
import math
import os
import sys
import time
import warnings

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IN = os.path.join(BASE, "results", "tour3_domaine_v44.json")
OUT = os.path.join(BASE, "results", "tour3_nested_complet_v44.json")
sys.path.insert(0, os.path.join(BASE, "scripts"))
warnings.filterwarnings("ignore")


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T19 = _module("t19_tour3", "19_tour3_audit_v44.py")
T18, MU, DC14, SEED = T19.T18, T19.MU, T19.DC14, T19.SEED
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f} s] {msg}", flush=True)


def r6(x):
    return float(f"{x:.6g}")


_GALS, _TAB = None, None


def _job(args):
    """One mu_2D nested-sampling run (worker process), with the function of script 19."""
    global _GALS, _TAB
    i, sig, seed = args
    if _GALS is None:
        warnings.filterwarnings("ignore")
        _GALS, _TAB = T19.galaxies("M1"), T19.tables()
    t = time.time()
    r = T19.nested(_GALS[i], MU, sig, _TAB, seed)
    r["seconds"] = round(time.time() - t, 1)
    return i, r


def run():
    from multiprocessing import get_context
    with open(IN, encoding="utf-8") as f:
        dc = {r["name"]: r for r in json.load(f)["nested"]["per_galaxy"]}
    gals = T19.galaxies("M1")
    names = [gx.name for gx in gals]
    res = T18.run_model(gals, MU)
    sig = res["sigma_int"]
    log(f"mu_2D round-2 fit recomputed, sigma_int = {sig:.6f}")
    jobs = [(i, sig, SEED + 1000 + i) for i in range(len(gals))]
    out = {}
    with get_context("fork").Pool(2) as pool:
        for i, r in pool.imap_unordered(_job, jobs):
            out[i] = r
            log(f"nested {names[i]} mu_2D: -2lnZ {r['m2lnZ_nested']:.1f} (Laplace {res['_per_galaxy'][names[i]]['m2lnZ']:.1f}), {r['seconds']} s")
    rows, dz = [], []
    for i, n in enumerate(names):
        mz_l, mz_n = res["_per_galaxy"][n]["m2lnZ"], out[i]["m2lnZ_nested"]
        d = dc[n]["m2lnZ_round2_nested"] - mz_n
        dz.append(d)
        rows.append({"name": n, "mu2D_laplace": r6(mz_l), "mu2D_nested": r6(mz_n), "mu2D_err": r6(out[i]["err_m2lnZ"]),
                     "DC14_laplace": dc[n]["m2lnZ_round2_laplace"], "DC14_nested": dc[n]["m2lnZ_round2_nested"],
                     "delta_nested": r6(d), "hit_maxcall": out[i]["hit_maxcall"]})
    dz = np.array(dz)
    rng = np.random.default_rng(SEED)
    boot = np.array([dz[rng.integers(0, len(dz), len(dz))].sum() for _ in range(10000)])
    mul = np.array([r["mu2D_laplace"] for r in rows])
    mun = np.array([r["mu2D_nested"] for r in rows])
    return {
        "sigma_int": {"mu2D_0.77": r6(sig), "DC14": json.load(open(IN, encoding="utf-8"))["sigma_int_fixed"]},
        "per_galaxy": rows,
        "mu2D_sum_laplace": r6(mul.sum()), "mu2D_sum_nested": r6(mun.sum()),
        "mu2D_laplace_vs_nested_max_abs": r6(np.max(np.abs(mul - mun))),
        "mu2D_largest_differences": [[rows[i]["name"], r6(mun[i] - mul[i])] for i in np.argsort(-np.abs(mun - mul))[:5]],
        "delta_DC14_vs_mu2D_laplace": r6(sum(r["DC14_laplace"] - r["mu2D_laplace"] for r in rows)),
        "delta_DC14_vs_mu2D_nested": r6(dz.sum()),
        "boot_95_nested": [r6(np.percentile(boot, 2.5)), r6(np.percentile(boot, 97.5))],
        "n_gal_prefer_mu2D_nested": int((dz > 0).sum()),
        "any_hit_maxcall": any(r["hit_maxcall"] for r in rows),
    }


def main():
    out = run()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(json.dumps({k: v for k, v in out.items() if k != "per_galaxy"}, indent=1))
    log(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
