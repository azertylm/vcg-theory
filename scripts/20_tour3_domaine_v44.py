#!/usr/bin/env python3
"""Note V44, round 3: section B of script 19 redone (about 15 min on 2 cores, dynesty; not run by the audit).

Script 19 compared DC14 with a variant that reverts to NFW (dark-matter-only concentration) above
X = log10(M*/M_vir) = -1.3. The variant puts a discontinuity at X = -1.3 (profile shape and
concentration prior both jump). Script 19 fitted it by optimisation and used the Laplace evidence,
which fails there: for several galaxies the optimiser stopped on the discontinuity, at a worse point
than the round-2 maximum, which the variant shares (section 1 below lists them).

Here the evidence of both versions is computed by nested sampling for all 62 galaxies, with the
round-2 sigma_int held fixed, so that the change variant - round 2 is like for like.

Check: the two versions share the region X <= -1.3, so Z_r2 (1 - m_r2) = Z_var (1 - m_var), where m is the
posterior mass above -1.3 in each run. This gives a second estimate of the change, -2 ln(1 - m_r2) + 2 ln(1 - m_var),
which does not difference two independent evidences. Rule fixed before the refined runs: every galaxy whose two
estimates differ by more than 1 is recomputed with 1000 live points (both versions), and the refined direct
difference is kept. Usage: no argument = everything (about 20 min); --refine-only = refinement step on the saved file.

Writes results/tour3_domaine_v44.json.
"""
import importlib.util
import json
import math
import os
import sys
import time
import warnings

import numpy as np
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour3_domaine_v44.json")
sys.path.insert(0, os.path.join(BASE, "scripts"))
warnings.filterwarnings("ignore")


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T19 = _module("t19_tour3", "19_tour3_audit_v44.py")
T18, E11, DC14, MU = T19.T18, T19.E11, T19.DC14, T19.MU
DC, DMV = T18.DC, T18.DMV
SEED = T19.SEED
MAXCALL = 4_000_000
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f} s] {msg}", flush=True)


def r6(x):
    return float(f"{x:.6g}")


def x_of(gx, th):
    return math.log10(gx.mstar(th[0], th[1]) / 10 ** th[3])


# ----------------------------------------------------------------------- variant likelihood (data part)
def resid_variant(gx, th):
    """Same physics as GalaxyNFWAbove.m2lnp (script 19), data residuals only."""
    lyd, fd, inc = th[0], th[1], th[2]
    ms, rr = gx.mstar(lyd, fd), gx.r * fd
    if math.log10(ms / 10 ** th[3]) <= DC["x_max"]:
        return T19.resid(gx, th, DC14)
    gb = gx.gbar(lyd)
    gobs = gx.v ** 2 * 1e6 / (gx.r * E11.KPC) * (math.sin(math.radians(gx.inc)) / math.sin(math.radians(inc))) ** 2 / fd
    m = 10 ** th[3]
    rv = T18.r_vir(m)
    rs = rv / 10 ** th[4]
    v2 = T18.G_KPC * m * T18.enclosed(rr / rs, 1.0, 3.0, 1.0) / T18.enclosed(rv / rs, 1.0, 3.0, 1.0) / rr
    return np.log10(gobs) - np.log10(gb + v2 * 1e6 / (rr * E11.KPC))


def nested_dc14(gx, sig, tab, seed, variant, nlive=300):
    """-2 ln Z of DC14 (round 2) or of the variant, by nested sampling (same settings as script 19)."""
    import dynesty
    grid, lmv, smv = tab
    bnd = gx.bounds(DC14)
    mu0 = [math.log10(gx.yd0), 1.0, gx.inc]
    w = [T18.PRI["log_upsilon_dex"], gx.sD / gx.D, gx.sinc]

    def ptf(u):
        th = np.empty(5)
        for k in range(3):
            th[k] = T19.trunc_ppf(u[k], mu0[k], w[k], *bnd[k])
        lms = math.log10(gx.mstar(th[0], th[1]))
        th[3] = T19.trunc_ppf(u[3], float(np.interp(lms, grid, lmv)), float(np.interp(lms, grid, smv)), *bnd[3])
        xr = lms - th[3]
        if variant and xr > DC["x_max"]:
            c0 = math.log10(T18.cvir_dmo(th[3]))
        else:
            x = min(max(xr, DC["x_min"]), DC["x_max"])
            c0 = math.log10(T18.cvir_dmo(th[3]) * (1 + DC["conc_amp"] * math.exp(DC["conc_slope"] * (x + DC["conc_shift"]))))
        th[4] = T19.trunc_ppf(u[4], c0, DMV["scatter_dex"], *bnd[4])
        return th

    def loglike(th):
        d = resid_variant(gx, th) if variant else T19.resid(gx, th, DC14)
        return -0.5 * T19.white(d, gx, sig)

    s = dynesty.NestedSampler(loglike, ptf, 5, nlive=nlive, sample="rslice", rstate=np.random.default_rng(seed))
    s.run_nested(dlogz=0.1, maxcall=MAXCALL, print_progress=False)
    r = s.results
    lnmass = sum(math.log(norm.cdf((bnd[k][1] - mu0[k]) / w[k]) - norm.cdf((bnd[k][0] - mu0[k]) / w[k])) for k in range(3))
    xs = np.array([x_of(gx, t) for t in r.samples])
    wt = np.exp(r.logwt - r.logz[-1])
    wt /= wt.sum()
    return {"m2lnZ": -2 * (float(r.logz[-1]) + lnmass), "err": 2 * float(r.logzerr[-1]), "n_calls": int(np.sum(r.ncall)),
            "hit_maxcall": bool(np.sum(r.ncall) >= MAXCALL), "posterior_mass_above_-1.3": float(wt[xs > DC["x_max"]].sum())}


_GALS, _TAB = None, None


def _job(args):
    global _GALS, _TAB
    i, sig, seed, variant, nlive = args
    if _GALS is None:
        warnings.filterwarnings("ignore")
        _GALS, _TAB = T19.galaxies("M1"), T19.tables()
    t = time.time()
    r = nested_dc14(_GALS[i], sig, _TAB, seed, variant, nlive)
    r["seconds"] = round(time.time() - t, 1)
    return i, variant, r


# ----------------------------------------------------------------------- run
def run():
    from multiprocessing import get_context
    gals = T19.galaxies("M1")
    err = T18.read_errors()
    gv = [T19.GalaxyNFWAbove(g, err[g["name"]], "M1") for g in E11.sparc_control()]
    names = [gx.name for gx in gals]
    res = {m: T18.run_model(gals, m) for m in (MU, DC14)}
    sig = res[DC14]["sigma_int"]
    log(f"round-2 fits recomputed, sigma_int DC14 = {sig:.6f}")

    # 0. the variant likelihood used here is the one of script 19
    th_test = gals[0].fit(DC14, sig)
    for th in (th_test, np.array([th_test[0], th_test[1], th_test[2], math.log10(gals[0].mstar(th_test[0], th_test[1])) + 1.0, 1.0])):
        assert np.allclose(resid_variant(gals[0], th), gv[0].m2lnp(th, DC14, sig)[2], rtol=0, atol=1e-10)

    # 1. the script-19 variant: maxima at the same sigma, against the round-2 maxima
    maxima, failures, beyond = [], [], []
    for g2, g3 in zip(gals, gv):
        t2, t3 = g2.fit(DC14, sig), g3.fit(DC14, sig)
        p2_in_variant, p3 = g3.m2lnp(t2, DC14, sig)[0], g3.m2lnp(t3, DC14, sig)[0]
        z3 = g3.laplace(t3, DC14, sig)
        maxima.append({"name": g2.name, "x_round2": r6(x_of(g2, t2)), "x_variant": r6(x_of(g3, t3)),
                       "m2lnP_round2_max_in_variant": r6(p2_in_variant), "m2lnP_variant_max": r6(p3),
                       "variant_hessian_pd": bool(z3[1])})
        if p3 > p2_in_variant + 0.01:
            failures.append(g2.name)
        if x_of(g2, t2) > DC["x_max"] - 0.1:
            beyond.append(g2.name)
    log(f"section 1: {len(failures)} optimiser failures in the script-19 variant: {failures}")

    # 2. nested sampling, both versions, all galaxies, fixed sigma
    jobs = [(i, sig, SEED + 100 + 2 * i + int(v), v, 300) for i in range(len(gals)) for v in (False, True)]
    out = {}
    with get_context("fork").Pool(2) as pool:
        for i, v, r in pool.imap_unordered(_job, jobs):
            out[(i, v)] = r
            log(f"nested {names[i]} {'variant' if v else 'round 2'}: -2lnZ {r['m2lnZ']:.1f}, "
                f"mass above -1.3 {r['posterior_mass_above_-1.3']:.3f}, {r['seconds']} s")
    rows = []
    for i, n in enumerate(names):
        a, b = out[(i, False)], out[(i, True)]
        rows.append({"name": n, "m2lnZ_mu2D_laplace": r6(res[MU]["_per_galaxy"][n]["m2lnZ"]),
                     "m2lnZ_round2_laplace": r6(res[DC14]["_per_galaxy"][n]["m2lnZ"]),
                     "m2lnZ_round2_nested": r6(a["m2lnZ"]), "m2lnZ_variant_nested": r6(b["m2lnZ"]),
                     "change": r6(b["m2lnZ"] - a["m2lnZ"]), "err_change": r6(math.hypot(a["err"], b["err"])),
                     "mass_above_round2": r6(a["posterior_mass_above_-1.3"]), "mass_above_variant": r6(b["posterior_mass_above_-1.3"]),
                     "hit_maxcall": a["hit_maxcall"] or b["hit_maxcall"]})
    return summarize({
        "sigma_int_fixed": r6(sig),
        "variant_likelihood_matches_script19": True,
        "round2_maxima_above_-1.4": beyond,
        "script19_variant_audit": {"delta_reported": -822.867, "n_optimizer_failures": len(failures), "failures": failures,
                                   "n_variant_hessian_not_pd": sum(not m["variant_hessian_pd"] for m in maxima), "maxima": maxima},
        "nested": {"per_galaxy": rows}})


def shared_change(r):
    m2 = min(r["mass_above_round2"], 1 - 1e-12)
    mv = min(r["mass_above_variant"], 1 - 1e-12)
    return -2 * math.log(1 - m2) + 2 * math.log(1 - mv)


def summarize(out):
    rows = out["nested"]["per_galaxy"]
    for r in rows:
        r["change"] = r6(r["m2lnZ_variant_nested"] - r["m2lnZ_round2_nested"])
        r["shared_region_change"] = r6(shared_change(r))
        r.setdefault("refined", False)
    names = [r["name"] for r in rows]
    ch = np.array([r["m2lnZ_variant_nested"] - r["m2lnZ_round2_nested"] for r in rows])
    sh = np.array([shared_change(r) for r in rows])
    lap = np.array([r["m2lnZ_round2_laplace"] for r in rows])
    nes = np.array([r["m2lnZ_round2_nested"] for r in rows])
    mu = np.array([r["m2lnZ_mu2D_laplace"] for r in rows])
    dz2 = lap - mu
    dzv = dz2 + ch
    rng = np.random.default_rng(SEED)
    boot = np.array([dzv[rng.integers(0, len(dzv), len(dzv))].sum() for _ in range(10000)])
    order = np.argsort(-np.abs(ch))
    out["nested"].update({
        "sum_round2_laplace": r6(lap.sum()), "sum_round2_nested": r6(nes.sum()),
        "laplace_vs_nested_round2_max_abs": r6(np.max(np.abs(lap - nes))),
        "laplace_vs_nested_round2_largest": [[names[i], r6(nes[i] - lap[i])] for i in np.argsort(-np.abs(nes - lap))[:3]],
        "change_variant_minus_round2": r6(ch.sum()), "err_change": r6(math.sqrt(sum(r["err_change"] ** 2 for r in rows))),
        "change_shared_region_estimate": r6(sh.sum()),
        "largest_changes": [[names[i], r6(ch[i])] for i in order[:6]],
        "n_refined": sum(r["refined"] for r in rows), "refined": [r["name"] for r in rows if r["refined"]],
        "n_disagree_after": int(sum(abs(c - h) > 1.0 for c, h in zip(ch, sh))),
        "disagree_after": [[n, r6(c), r6(h)] for n, c, h in zip(names, ch, sh) if abs(c - h) > 1.0],
        "n_mass_above_gt_half_round2": int(sum(r["mass_above_round2"] > 0.5 for r in rows)),
        "mass_above_gt_half_round2": [r["name"] for r in rows if r["mass_above_round2"] > 0.5],
        "n_mass_above_gt_5pct_round2": int(sum(r["mass_above_round2"] > 0.05 for r in rows)),
        "delta_round2_vs_mu2D": r6(dz2.sum()),
        "delta_variant_vs_mu2D": r6(dzv.sum()), "boot_95": [r6(np.percentile(boot, 2.5)), r6(np.percentile(boot, 97.5))],
        "n_gal_prefer_mu2D": int((dzv > 0).sum()), "any_hit_maxcall": any(r["hit_maxcall"] for r in rows)})
    out["S6_nfw_above_changes_lt_100_corrected"] = bool(abs(ch.sum()) < 100 and abs(sh.sum()) < 100)
    return out


def refine(out):
    """Galaxies whose two estimates differ by more than 1: both versions again with 1000 live points."""
    from multiprocessing import get_context
    rows = out["nested"]["per_galaxy"]
    if any("m2lnZ_mu2D_laplace" not in r for r in rows):
        res = T18.run_model(T19.galaxies("M1"), MU)
        for r in rows:
            r["m2lnZ_mu2D_laplace"] = r6(res["_per_galaxy"][r["name"]]["m2lnZ"])
    names = [gx.name for gx in T19.galaxies("M1")]
    todo = [names.index(r["name"]) for r in rows if not r.get("refined") and abs(r["change"] - shared_change(r)) > 1.0]
    log(f"refinement (1000 live points): {[names[i] for i in todo]}")
    sig = out["sigma_int_fixed"]
    jobs = [(i, sig, SEED + 5000 + 2 * i + int(v), v, 1000) for i in todo for v in (False, True)]
    res = {}
    with get_context("fork").Pool(2) as pool:
        for i, v, r in pool.imap_unordered(_job, jobs):
            res[(i, v)] = r
            log(f"refined {names[i]} {'variant' if v else 'round 2'}: -2lnZ {r['m2lnZ']:.2f}, "
                f"mass above -1.3 {r['posterior_mass_above_-1.3']:.4f}, {r['seconds']} s")
    for i in todo:
        r = next(x for x in rows if x["name"] == names[i])
        a, b = res[(i, False)], res[(i, True)]
        r["first_pass"] = {k: r[k] for k in ("m2lnZ_round2_nested", "m2lnZ_variant_nested", "mass_above_round2", "mass_above_variant")}
        r.update({"m2lnZ_round2_nested": r6(a["m2lnZ"]), "m2lnZ_variant_nested": r6(b["m2lnZ"]),
                  "err_change": r6(math.hypot(a["err"], b["err"])),
                  "mass_above_round2": r6(a["posterior_mass_above_-1.3"]), "mass_above_variant": r6(b["posterior_mass_above_-1.3"]),
                  "hit_maxcall": a["hit_maxcall"] or b["hit_maxcall"], "refined": True})
    return summarize(out)


def main():
    if "--refine-only" in sys.argv:
        with open(OUT, encoding="utf-8") as f:
            out = json.load(f)
    else:
        out = run()
        with open(OUT, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=2, ensure_ascii=False)
    out = refine(out)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    nb = out["nested"]
    print(json.dumps({k: v for k, v in nb.items() if k != "per_galaxy"}, indent=1))
    print("S6 corrected:", out["S6_nfw_above_changes_lt_100_corrected"], "| failures:", out["script19_variant_audit"]["failures"])
    log(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
