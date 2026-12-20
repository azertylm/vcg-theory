#!/usr/bin/env python3
"""
26_tour6_controle_tau_v44.py
----------------------------
Note V44, round 6, robustness check added after the results of script 25 (not in the pre-registered protocol).

gNFW drives both update rules of round 6, and its fitted tau (0.025) is well below that of mu_2D (0.042).
Gemini's trap of round 4: a free tau per model can favour the flexible model. Control, as in round 4: gNFW
evaluated with the (sigma, tau) of mu_2D, by nested sampling (settings of round 3), all 62 galaxies;
mu_2D keeps its own (sigma, tau) and its Laplace evidence. About 10 min on 2 cores.

Reads results/tour5_sidm_cein_v44.json and results/tour6_gnfw_dc14libre_v44.json,
writes results/tour6_controle_tau_v44.json.
"""
import importlib.util
import json
import os
import sys
import time
import warnings

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IN5 = os.path.join(BASE, "results", "tour5_sidm_cein_v44.json")
IN6 = os.path.join(BASE, "results", "tour6_gnfw_dc14libre_v44.json")
OUT = os.path.join(BASE, "results", "tour6_controle_tau_v44.json")
sys.path.insert(0, os.path.join(BASE, "scripts"))
warnings.filterwarnings("ignore")


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


S25 = _module("s25_tour6", "25_tour6_gnfw_dc14libre_v44.py")
T22, S23 = S25.T22, S25.S23
T0 = time.time()


def _job(args):
    i, hyp, seed = args
    gx = T22.GALS[i]
    t = time.time()
    r = S25.nested6(gx, "gNFW_bulge", hyp, seed)
    print(f"[{time.time() - T0:7.1f} s] nested {gx.name}: {r['m2lnZ']:.1f} ({time.time() - t:.0f} s)", flush=True)
    return gx.name, r


def main():
    from multiprocessing import get_context
    with open(IN5, encoding="utf-8") as f:
        m = json.load(f)["models"]["mu2D_full"]
    with open(IN6, encoding="utf-8") as f:
        r6json = json.load(f)
    per = r6json["per_galaxy"]
    hyp = {"sig": m["sigma"], "tau": m["tau"], "a0": None}
    T22.GALS = S25.galaxies()
    names = [gx.name for gx in T22.GALS]
    with get_context("fork").Pool(2) as pool:
        res = dict(pool.imap_unordered(_job, [(i, hyp, S25.SEED + 13000 + i) for i in range(len(names))]))
    clean = [n for n in names if n not in S23.EXTREME and per[n]["inclination"] < 80]
    out = {"note": "robustness check added after script 25, not pre-registered",
           "sigma_tau_imposed": {"sigma": T22.r6(hyp["sig"]), "tau": T22.r6(hyp["tau"])},
           "gNFW_total_at_mu2D_tau": T22.r6(sum(res[n]["m2lnZ"] for n in names)),
           "gNFW_total_own_tau": r6json["totals"]["gNFW"],
           "any_hit_maxcall": any(v["hit_maxcall"] for v in res.values())}
    for sname, sub in (("all", names), ("clean_53", clean)):
        out[f"gNFW_vs_mu2D_{sname}"] = S23.summary(np.array([res[n]["m2lnZ"] - per[n]["mu2D"] for n in sub]))
        out[f"gNFW_vs_mu2D_{sname}_own_tau"] = r6json["comparisons"]["all" if sname == "all" else "clean_53"]["gNFW_vs_mu2D"]
    out["per_galaxy"] = {n: T22.r6(res[n]["m2lnZ"]) for n in names}
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(json.dumps({k: v for k, v in out.items() if k != "per_galaxy"}, indent=1))


if __name__ == "__main__":
    main()
