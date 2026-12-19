#!/usr/bin/env python3
"""
24_tour5_sidm_importance_v44.py
-------------------------------
Note V44, round 5: the SIDM evidence of script 23 redone (about 15 min on 2 cores; not run by the audit).

In script 23, the Laplace evidence of SIDM is not valid: for many massive galaxies the maximum sits on the edge of
the region where the isothermal matching has a solution (beyond it, the solver finds none and a penalty applies),
so the objective jumps within one Hessian step and the Hessian is meaningless (12 of 62 not positive definite).
Here the evidence of each galaxy is computed by importance sampling, which handles a truncated posterior:
  proposal = multivariate Student t (5 degrees of freedom) centred on the SIDM maximum, scale = 2 x the NFW
  posterior width of the same galaxy (NFW Laplace Hessian, smooth); 4000 draws, more if the effective sample size
  is below 200; draws without an isothermal solution get zero weight (the model does not exist there).
The same estimator is run on NFW, whose Laplace evidence is reliable, as a check.
sigma, tau: the values fitted for each model in script 23; the comparisons use the per-galaxy Laplace evidence of
mu_2D and McGaugh (smooth, checked by nested sampling in rounds 3 and 4).

Reads results/tour5_sidm_cein_v44.json, writes results/tour5_sidm_importance_v44.json.
"""
import importlib.util
import json
import math
import os
import sys
import time
import warnings

import numpy as np
from scipy.special import gammaln

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IN = os.path.join(BASE, "results", "tour5_sidm_cein_v44.json")
OUT = os.path.join(BASE, "results", "tour5_sidm_importance_v44.json")
sys.path.insert(0, os.path.join(BASE, "scripts"))
warnings.filterwarnings("ignore")


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


S23 = _module("s23_tour5", "23_tour5_sidm_cein_v44.py")
T22 = S23.T22
SEED = S23.SEED
NU, SCALE, N0, ESS_MIN, NMAX = 5, 2.0, 4000, 200, 32000
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f} s] {msg}", flush=True)


r6 = T22.r6


def hessian(f, th, gx, spec):
    names = gx.layout(spec)
    steps = np.array([1e-3 * max(gx.sD / gx.D, 0.01) * 10 if n == "fd" else T22.STEP[n] for n in names])
    k = len(th)
    g = lambda t: 0.5 * f(t)
    h = np.zeros((k, k))
    for i in range(k):
        for j in range(i, k):
            ei, ej = np.zeros(k), np.zeros(k)
            ei[i], ej[j] = steps[i], steps[j]
            h[i, j] = h[j, i] = (g(th + ei + ej) - g(th + ei - ej) - g(th - ei + ej) + g(th - ei - ej)) / (4 * steps[i] * steps[j])
    return h


def importance(f, center, cov, rng, bounds, sidm_reset=None):
    """-2 ln Z by importance sampling with a multivariate t proposal; zero weight outside the bounds."""
    k = len(center)
    chol = np.linalg.cholesky(cov)
    logdet = 2 * float(np.sum(np.log(np.diag(chol))))
    lo, hi = np.array([b[0] for b in bounds]), np.array([b[1] for b in bounds])
    lw, n = [], 0
    while True:
        m = N0 if n == 0 else n
        z = rng.standard_normal((m, k))
        w = rng.chisquare(NU, m) / NU
        x = center + (z @ chol.T) / np.sqrt(w)[:, None]
        # log density of the multivariate t
        d = np.linalg.solve(chol, (x - center).T)
        maha = np.sum(d * d, axis=0)
        lq = (gammaln((NU + k) / 2) - gammaln(NU / 2) - 0.5 * k * math.log(NU * math.pi) - 0.5 * logdet
              - 0.5 * (NU + k) * np.log1p(maha / NU))
        for xi, lqi in zip(x, lq):
            if np.any(xi < lo) or np.any(xi > hi):
                lw.append(-np.inf)
                continue
            if sidm_reset is not None:
                sidm_reset()
            v = f(xi)
            lw.append(-0.5 * v - lqi if v < 5e3 else -np.inf)
        n += m
        a = np.array(lw)
        mx = np.max(a)
        wts = np.exp(a - mx)
        ess = wts.sum() ** 2 / max((wts ** 2).sum(), 1e-300)
        if ess >= ESS_MIN or n >= NMAX:
            lnz = mx + math.log(wts.mean())
            frac_invalid = float(np.mean(~np.isfinite(a)))
            return -2 * lnz, float(ess), n, frac_invalid


GALS = None


def _job(args):
    i, hyp_sidm, hyp_nfw = args
    gx = GALS[i]
    rng = np.random.default_rng(SEED + 7000 + i)
    out = {"name": gx.name}
    spn, sps = S23.SPECS["NFW_bulge"], S23.SPECS["SIDM_bulge"]
    # NFW: Laplace and importance sampling at the NFW hyperparameters
    chn = T22.chol(gx, hyp_nfw["sig"], hyp_nfw["tau"])
    thn, fn = T22.fit(gx, spn, None, chn)
    zl, ok, _ = T22.laplace(fn, thn, gx, spn)
    hn = hessian(fn, thn, gx, spn)
    covn = np.linalg.inv(hn)
    zi, ess, n, _ = importance(fn, thn, SCALE ** 2 * covn, rng, gx.bounds4(spn))
    out["NFW"] = {"laplace": zl, "importance": zi, "ess": ess, "n": n, "pd": ok}
    # NFW scale at the SIDM hyperparameters, for the SIDM proposal
    chs = T22.chol(gx, hyp_sidm["sig"], hyp_sidm["tau"])
    thn2, fn2 = T22.fit(gx, spn, None, chs)
    cov2 = np.linalg.inv(hessian(fn2, thn2, gx, spn))
    ths, fs = T22.fit(gx, sps, None, chs)
    zls, oks, _ = T22.laplace(fs, ths, gx, sps)
    sol = gx.sidm_v2(ths, sps, warm=False)
    u_map, sign_map = (sol["u"].copy(), 0.0) if sol else (None, 0.0)
    if sol:
        gx._su, gx._scache = u_map.copy(), None
        gx.sidm_v2(ths, sps)
        sign_map = gx._ssign

    def reset():
        if u_map is not None:
            gx._su, gx._ssign, gx._scache = u_map.copy(), sign_map, None
    before = dict(S23.COUNT)
    zis, esss, ns, finv = importance(fs, ths, SCALE ** 2 * cov2, rng, gx.bounds4(sps), sidm_reset=reset)
    out["SIDM"] = {"laplace": zls, "importance": zis, "ess": esss, "n": ns, "pd": oks, "fraction_without_solution": finv,
                   "m2lnP_map": fs(ths), "nfw_m2lnP_map_same_hyp": fn2(thn2),
                   "solver_failures": S23.COUNT["fail"] - before["fail"], "solver_evals": S23.COUNT["eval"] - before["eval"]}
    log(f"{gx.name}: NFW {zl:.1f}/{zi:.1f} | SIDM Laplace {zls:.1f} importance {zis:.1f} (ess {esss:.0f}, n {ns}, invalid {finv:.2f})")
    return out


def run():
    global GALS
    from multiprocessing import get_context
    with open(IN, encoding="utf-8") as f:
        prev = json.load(f)
    hyp_s = {"sig": prev["models"]["SIDM_bulge"]["sigma"], "tau": prev["models"]["SIDM_bulge"]["tau"]}
    hyp_n = {"sig": prev["models"]["NFW_bulge"]["sigma"], "tau": prev["models"]["NFW_bulge"]["tau"]}
    T22.GALS = GALS = S23.galaxies()
    with get_context("fork").Pool(2) as pool:
        rows = pool.map(_job, [(i, hyp_s, hyp_n) for i in range(len(GALS))])
    log("importance sampling done")
    # MOND-type laws, per galaxy (Laplace, smooth), at their fitted hyperparameters
    mond = {}
    for key in ("mu2D_full", "McGaugh_full"):
        m = prev["models"][key]
        hyp = {"sig": m["sigma"], "tau": m["tau"], "a0": m["a0"]}
        mond[key] = {}
        for gx in GALS:
            ch = T22.chol(gx, hyp["sig"], hyp["tau"])
            th, f = T22.fit(gx, S23.SPECS[key], hyp["a0"], ch)
            mond[key][gx.name] = T22.laplace(f, th, gx, S23.SPECS[key])[0]
    log("MOND-type laws done")
    return analyse(rows, mond, prev)


def analyse(rows, mond, prev):
    names = [r["name"] for r in rows]
    by = {r["name"]: r for r in rows}
    best = prev["best_mond_law"]
    err = S23.T18.read_errors()
    nfw_l = np.array([by[n]["NFW"]["laplace"] for n in names])
    nfw_i = np.array([by[n]["NFW"]["importance"] for n in names])
    sid_i = np.array([by[n]["SIDM"]["importance"] for n in names])
    sid_l = np.array([by[n]["SIDM"]["laplace"] for n in names])
    mu = np.array([mond["mu2D_full"][n] for n in names])
    bm = np.array([mond[best][n] for n in names])
    subsets = {"all": names, "without_5_extreme": [n for n in names if n not in S23.EXTREME],
               "inc_below_85": [n for n in names if err[n]["inc"] < 85]}
    comp = {}
    for s, sub in subsets.items():
        idx = [names.index(n) for n in sub]
        comp[s] = {"SIDM_vs_mu2D": S23.summary((sid_i - mu)[idx]), "SIDM_vs_best_mond": S23.summary((sid_i - bm)[idx]),
                   "NFW_importance_vs_mu2D": S23.summary((nfw_i - mu)[idx])}
    edge = [n for n in names if by[n]["SIDM"]["fraction_without_solution"] > 0.01]
    contains0 = lambda c: c["boot_95"][0] <= 0 <= c["boot_95"][1]
    a = comp["all"]["SIDM_vs_mu2D"]
    verdicts = {"V1_sidm_-300_+20": bool(-300 <= a["delta"] <= 20), "V2_sidm_ci_contains_0": bool(contains0(a))}
    gem = {"G1_sidm_-440_-60": bool(-440 <= a["delta"] <= -60)}
    return {
        "method": {"proposal": f"multivariate t, {NU} dof, centred on the SIDM maximum, scale {SCALE} x NFW posterior width",
                   "draws": N0, "ess_min": ESS_MIN, "max_draws": NMAX},
        "check_nfw": {"sum_laplace": r6(nfw_l.sum()), "sum_importance": r6(nfw_i.sum()),
                      "max_abs_difference": r6(float(np.max(np.abs(nfw_i - nfw_l)))),
                      "min_ess": r6(min(by[n]["NFW"]["ess"] for n in names))},
        "sidm": {"sum_laplace_script23_frame": r6(sid_l.sum()), "sum_importance": r6(sid_i.sum()),
                 "sum_m2lnP_map": r6(sum(by[n]["SIDM"]["m2lnP_map"] for n in names)),
                 "sum_nfw_m2lnP_map_same_hyp": r6(sum(by[n]["SIDM"]["nfw_m2lnP_map_same_hyp"] for n in names)),
                 "n_gal_posterior_touching_no_solution_region": len(edge), "galaxies_touching": edge,
                 "min_ess": r6(min(by[n]["SIDM"]["ess"] for n in names)),
                 "n_laplace_not_pd": int(sum(not by[n]["SIDM"]["pd"] for n in names))},
        "comparisons": comp, "verdicts_redone": verdicts, "gemini_redone": gem,
        "per_galaxy": {n: {"NFW": {k: r6(v) if isinstance(v, float) else v for k, v in by[n]["NFW"].items()},
                           "SIDM": {k: r6(v) if isinstance(v, float) else v for k, v in by[n]["SIDM"].items()},
                           "mu2D_full": r6(mond["mu2D_full"][n]), best: r6(mond[best][n])} for n in names},
    }


def main():
    out = run()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(json.dumps({k: out[k] for k in ("check_nfw", "sidm", "comparisons", "verdicts_redone", "gemini_redone")}, indent=1))
    log(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
