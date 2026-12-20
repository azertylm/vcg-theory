#!/usr/bin/env python3
"""
25_tour6_gnfw_dc14libre_v44.py
------------------------------
Note V44, round 6. Protocol and predictions W1-W7 committed before this script was written
(docs/NOTE_V44_PARIS_CHIFFRES.md, section 12, commit 4e7dca5).

AI-assisted calculations, not peer-reviewed. Do not use python -I.

Frame of rounds 4 and 5 (scripts 22 and 23, imported): 62 galaxies, rule M1, separate bulge, correlated
residuals k = 2 R_d, sigma and tau per model by maximum likelihood (3 alternating passes).
  gNFW         rho = rho_s / [(r/r_s)^g (1 + r/r_s)^(3-g)], g uniform on [0, 1.5]; c_-2 = R200 / r_-2 with
               r_-2 = (2 - g) r_s; priors of NFW on M200 (Moster) and c_-2 (Dutton and Maccio, 0.11 dex).
  DC14 X free  alpha, beta, gamma and the concentration factor of DC14 at X uniform on [-4.1, -1.3] instead of
               log10(M*/M_vir); M_vir prior of DC14.
  DC14         itself, for a comparison at equal method.
Evidence of these three models by nested sampling (dynesty, settings of round 3), all 62 galaxies; mu_2D and
McGaugh by Laplace (checked to 0.1 % in rounds 3 to 5).
SIDM: prior mass of the region where the isothermal matching exists (600 prior draws per galaxy), to bracket
the zero-weight choice of script 24.

Usage: python scripts/25_tour6_gnfw_dc14libre_v44.py   (about 1 h on 2 cores; writes results/tour6_gnfw_dc14libre_v44.json)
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
OUT = os.path.join(BASE, "results", "tour6_gnfw_dc14libre_v44.json")
IN5 = os.path.join(BASE, "results", "tour5_sidm_cein_v44.json")
IN5S = os.path.join(BASE, "results", "tour5_sidm_importance_v44.json")
sys.path.insert(0, os.path.join(BASE, "scripts"))
warnings.filterwarnings("ignore")


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


S23 = _module("s23_tour5", "23_tour5_sidm_cein_v44.py")
T22, T18, T19, E11, H16 = S23.T22, S23.T18, S23.T19, S23.E11, S23.H16
DC, DMV, PRI = T22.DC, T22.DMV, T22.PRI
SEED = PRI["seed"]
G_LO, G_HI = 0.0, 1.5
X_LO, X_HI = DC["x_min"], DC["x_max"]
N_PRIOR_SIDM = 600
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f} s] {msg}", flush=True)


r6 = T22.r6
T22.STEP.update({"gam": 1e-3, "xf": 1e-3})
T22.SPECS.update({"gNFW_bulge": dict(kind="halo", profile="gNFW", bulge=True),
                  "DC14free_bulge": dict(kind="halo", profile="DC14free", bulge=True)})
SPECS = T22.SPECS


def v2_gnfw(rr, lm, lc, g):
    m = 10 ** lm
    r200 = (3 * m / (4 * math.pi * 200 * H16.RHO_C)) ** (1 / 3)
    rs = r200 / 10 ** lc / (2 - g)
    rr = np.asarray(rr)
    return H16.G_KPC * m * T18.enclosed(rr / rs, 1.0, 3.0, g) / T18.enclosed(r200 / rs, 1.0, 3.0, g) / rr


def v2_dc14_x(rr, lm, lc, x):
    m = 10 ** lm
    rv = T18.r_vir(m)
    a, b, g = T18.dc14_shape(x)
    rs = rv / 10 ** lc / ((2 - g) / (b - 2)) ** (1 / a)
    rr = np.asarray(rr)
    return H16.G_KPC * m * T18.enclosed(rr / rs, a, b, g) / T18.enclosed(rv / rs, a, b, g) / rr


def conc_factor(x):
    xc = min(max(x, DC["x_min"]), DC["x_max"])
    return 1 + DC["conc_amp"] * math.exp(DC["conc_slope"] * (xc + DC["conc_shift"]))


class Galaxy6(S23.Galaxy5):
    EXTRA = {"gNFW": "gam", "DC14free": "xf"}

    def layout(self, spec):
        names = super().layout(spec)
        if spec["kind"] == "halo" and spec["profile"] in self.EXTRA:
            names.append(self.EXTRA[spec["profile"]])
        return names

    def gmod(self, th, spec, a0):
        if spec["kind"] == "halo" and spec["profile"] in self.EXTRA:
            names = self.layout(spec)
            gb = self.gbar4(th, spec)
            lm, lc, ex = th[names.index("lm")], th[names.index("lc")], th[-1]
            rr = self.r * th[1]
            v2 = v2_gnfw(rr, lm, lc, ex) if spec["profile"] == "gNFW" else v2_dc14_x(rr, lm, lc, ex)
            return gb + v2 * 1e6 / (rr * E11.KPC)
        return super().gmod(th, spec, a0)

    def prior4(self, th, spec):
        if spec["kind"] == "halo" and spec["profile"] in self.EXTRA:
            names = self.layout(spec)
            base, pulls = T22.Galaxy4.prior4(self, th[: names.index("lm")], dict(spec, kind="none"))
            lm, lc, ex = th[names.index("lm")], th[names.index("lc")], th[-1]
            ms = self.mstar4(th, spec)
            lm200 = H16.log_m200_from_mstar(ms)
            if spec["profile"] == "gNFW":
                lm0, sm, lc0, width = lm200, H16.sigma_log_m(lm200), math.log10(H16.c200(lm)), G_HI - G_LO
            else:
                lm0, sm = T18.m200_to_mvir(lm200), H16.sigma_log_m(lm200)
                lc0, width = math.log10(T18.cvir_dmo(lm) * conc_factor(ex)), X_HI - X_LO
            extra = [((lm - lm0) / sm, sm), ((lc - lc0) / DMV["scatter_dex"], DMV["scatter_dex"])]
            tot = base + float(sum(p * p + math.log(2 * math.pi * w * w) for p, w in extra)) + 2 * math.log(width)
            return tot, pulls + [p for p, _ in extra]
        return super().prior4(th, spec)

    def bounds4(self, spec):
        b = super().bounds4(spec)
        if spec["kind"] == "halo" and spec["profile"] in self.EXTRA:
            b.append((G_LO, G_HI) if spec["profile"] == "gNFW" else (X_LO, X_HI))
        return b

    def starts4(self, spec):
        if spec["kind"] == "halo" and spec["profile"] == "gNFW":
            return [s + [g] for s in T22.Galaxy4.starts4(self, dict(spec, profile="NFW")) for g in (1.0, 0.3)]
        if spec["kind"] == "halo" and spec["profile"] == "DC14free":
            out = []
            for s in T22.Galaxy4.starts4(self, dict(spec, profile="DC14")):
                ms = self.mstar4(np.array(s), spec)
                xp = min(max(math.log10(ms / 10 ** s[-2]), X_LO), X_HI)
                out += [s + [xp], s + [-2.7]]
            return out
        return super().starts4(spec)


# ======================================================================= nested sampling (dynesty)
_TAB = None


def _tables():
    grid = np.arange(5.0, 12.5001, 0.002)
    lm200 = np.array([H16.log_m200_from_mstar(10 ** x) for x in grid])
    lmv = np.array([T18.m200_to_mvir(v) for v in lm200])
    sm = np.array([H16.sigma_log_m(v) for v in lm200])
    return grid, lm200, lmv, sm


def nested6(gx, key, hyp, seed):
    import dynesty
    global _TAB
    if _TAB is None:
        _TAB = _tables()
    grid, lm2t, lmvt, smt = _TAB
    spec = SPECS[key]
    names = gx.layout(spec)
    bnd = gx.bounds4(spec)
    prof = spec["profile"]
    mu0 = {"lyd": math.log10(gx.yd0), "fd": 1.0, "inc": gx.inc, "lyb": T22.LYB0}
    w = {"lyd": PRI["log_upsilon_dex"], "fd": gx.sD / gx.D, "inc": gx.sinc, "lyb": T22.LYB_W}
    fixed = [i for i, n in enumerate(names) if n in mu0]
    i_m, i_c = names.index("lm"), names.index("lc")
    ch = T22.chol(gx, hyp["sig"], hyp["tau"])

    def ptf(u):
        th = np.empty(len(u))
        for i in fixed:
            th[i] = T19.trunc_ppf(u[i], mu0[names[i]], w[names[i]], *bnd[i])
        ms = gx.mstar4(th, spec)
        lms = math.log10(ms)
        centre = lm2t if prof == "gNFW" else lmvt
        th[i_m] = T19.trunc_ppf(u[i_m], float(np.interp(lms, grid, centre)), float(np.interp(lms, grid, smt)), *bnd[i_m])
        if prof == "gNFW":
            th[-1] = G_LO + (G_HI - G_LO) * u[-1]
            c0 = math.log10(H16.c200(th[i_m]))
        elif prof == "DC14free":
            th[-1] = X_LO + (X_HI - X_LO) * u[-1]
            c0 = math.log10(T18.cvir_dmo(th[i_m]) * conc_factor(th[-1]))
        else:
            c0 = math.log10(T18.cvir_dmo(th[i_m]) * conc_factor(lms - th[i_m]))
        th[i_c] = T19.trunc_ppf(u[i_c], c0, DMV["scatter_dex"], *bnd[i_c])
        return th

    def loglike(th):
        return -0.5 * T19.corr_data(gx.resid4(th, spec, None), ch)

    s = dynesty.NestedSampler(loglike, ptf, len(names), nlive=300, sample="rslice", rstate=np.random.default_rng(seed))
    s.run_nested(dlogz=0.1, maxcall=4_000_000, print_progress=False)
    r = s.results
    lnmass = sum(math.log(norm.cdf((bnd[i][1] - mu0[names[i]]) / w[names[i]]) - norm.cdf((bnd[i][0] - mu0[names[i]]) / w[names[i]]))
                 for i in fixed)
    wt = np.exp(r.logwt - r.logz[-1])
    wt /= wt.sum()
    post = {}
    if prof in ("gNFW", "DC14free"):
        post = {"extra_mean": float(np.sum(wt * r.samples[:, -1])),
                "extra_sd": float(np.sqrt(np.sum(wt * (r.samples[:, -1] - np.sum(wt * r.samples[:, -1])) ** 2)))}
    return {"m2lnZ": -2 * (float(r.logz[-1]) + lnmass), "err": 2 * float(r.logzerr[-1]),
            "hit_maxcall": bool(np.sum(r.ncall) >= 4_000_000), **post}


# ======================================================================= SIDM: prior mass of the matching region
def sidm_prior_mass(gx, rng):
    spec = SPECS["SIDM_bulge"]
    names = gx.layout(spec)
    bnd = gx.bounds4(spec)
    ok = 0
    for _ in range(N_PRIOR_SIDM):
        th = np.empty(len(names))
        th[0] = T19.trunc_ppf(rng.random(), math.log10(gx.yd0), PRI["log_upsilon_dex"], *bnd[0])
        th[1] = T19.trunc_ppf(rng.random(), 1.0, gx.sD / gx.D, *bnd[1])
        th[2] = gx.inc
        if "lyb" in names:
            th[3] = T19.trunc_ppf(rng.random(), T22.LYB0, T22.LYB_W, *bnd[3])
        lm0 = H16.log_m200_from_mstar(gx.mstar4(th, spec))
        th[names.index("lm")] = T19.trunc_ppf(rng.random(), lm0, H16.sigma_log_m(lm0), *bnd[names.index("lm")])
        th[names.index("lc")] = T19.trunc_ppf(rng.random(), math.log10(H16.c200(th[names.index("lm")])), DMV["scatter_dex"],
                                              *bnd[names.index("lc")])
        ok += gx.sidm_v2(th, spec, warm=False) is not None
    return ok / N_PRIOR_SIDM


# ======================================================================= jobs
def galaxies():
    err = T18.read_errors()
    return [Galaxy6(g, err[g["name"]]) for g in E11.sparc_control()]


def _fit_job(args):
    key, fixed, tag = args
    t = time.time()
    r = T22.run_spec(key, fixed)
    log(f"{tag}: Laplace -2lnZ {r['m2lnZ']:.1f} ({time.time() - t:.0f} s)")
    return tag, r


def _nested_job(args):
    i, key, hyp, seed = args
    gx = T22.GALS[i]
    t = time.time()
    r = nested6(gx, key, hyp, seed)
    r["seconds"] = round(time.time() - t, 1)
    log(f"nested {gx.name} {key}: {r['m2lnZ']:.1f} ({r['seconds']} s)")
    return gx.name, key, r


def _sidm_job(i):
    gx = T22.GALS[i]
    p = sidm_prior_mass(gx, np.random.default_rng(SEED + 9000 + i))
    log(f"SIDM prior mass {gx.name}: {p:.3f}")
    return gx.name, p


def run():
    from multiprocessing import get_context
    with open(IN5, encoding="utf-8") as f:
        prev = json.load(f)
    T22.GALS = galaxies()
    names = [gx.name for gx in T22.GALS]
    ctx = get_context("fork")
    with ctx.Pool(2) as pool:
        fits = dict(pool.imap_unordered(_fit_job, [(k, None, k) for k in ("gNFW_bulge", "DC14free_bulge")]))
    log("hyperparameters of gNFW and DC14 X free done")
    hyp = {k: fits[k]["hyp"] for k in fits}
    hyp["DC14_bulge"] = {"sig": prev["models"]["DC14_bulge"]["sigma"], "tau": prev["models"]["DC14_bulge"]["tau"], "a0": None}
    # Laplace references, per galaxy, at the hyperparameters of round 5
    lap = {}
    for key in ("mu2D_full", "McGaugh_full", "DC14_bulge"):
        m = prev["models"][key]
        a0 = m["a0"]
        lap[key] = {}
        for gx in T22.GALS:
            ch = T22.chol(gx, m["sigma"], m["tau"])
            th, f = T22.fit(gx, SPECS[key], a0, ch)
            lap[key][gx.name] = T22.laplace(f, th, gx, SPECS[key])[0]
    lap["gNFW_bulge"] = {n: v["m2lnZ"] for n, v in fits["gNFW_bulge"]["_per"].items()}
    lap["DC14free_bulge"] = {n: v["m2lnZ"] for n, v in fits["DC14free_bulge"]["_per"].items()}
    log("Laplace references done")
    jobs = [(i, k, hyp[k], SEED + 11000 + 3 * i + j) for i in range(len(names))
            for j, k in enumerate(("gNFW_bulge", "DC14free_bulge", "DC14_bulge"))]
    nested = {}
    with ctx.Pool(2) as pool:
        for n, k, r in pool.imap_unordered(_nested_job, jobs):
            nested.setdefault(k, {})[n] = r
    log("nested sampling done")
    with ctx.Pool(2) as pool:
        pmass = dict(pool.imap_unordered(_sidm_job, range(len(names))))
    log("SIDM prior mass done")
    return analyse(nested, lap, hyp, fits, pmass, names, prev)


def analyse(nested, lap, hyp, fits, pmass, names, prev):
    err = T18.read_errors()
    inc = {n: err[n]["inc"] for n in names}
    ext = S23.EXTREME
    subsets = {"all": names, "clean_53": [n for n in names if n not in ext and inc[n] < 80],
               "without_5_extreme": [n for n in names if n not in ext], "inc_below_85": [n for n in names if inc[n] < 85]}
    with open(IN5S, encoding="utf-8") as f:
        sidm5 = json.load(f)["per_galaxy"]
    z = {"gNFW": {n: nested["gNFW_bulge"][n]["m2lnZ"] for n in names},
         "DC14free": {n: nested["DC14free_bulge"][n]["m2lnZ"] for n in names},
         "DC14": {n: nested["DC14_bulge"][n]["m2lnZ"] for n in names},
         "mu2D": lap["mu2D_full"], "McGaugh": lap["McGaugh_full"],
         "SIDM_zero_weight": {n: sidm5[n]["SIDM"]["importance"] for n in names},
         "SIDM_renormalised": {n: sidm5[n]["SIDM"]["importance"] + 2 * math.log(max(pmass[n], 1.0 / N_PRIOR_SIDM)) for n in names}}
    best = min(("mu2D", "McGaugh"), key=lambda k: sum(z[k].values()))
    pairs = {"gNFW_vs_mu2D": ("gNFW", "mu2D"), "DC14free_vs_mu2D": ("DC14free", "mu2D"), "DC14_vs_mu2D": ("DC14", "mu2D"),
             "gNFW_vs_DC14": ("gNFW", "DC14"), "DC14free_vs_DC14": ("DC14free", "DC14"), "gNFW_vs_best_mond": ("gNFW", best),
             "DC14free_vs_best_mond": ("DC14free", best), "DC14_vs_best_mond": ("DC14", best),
             "SIDM_renormalised_vs_mu2D": ("SIDM_renormalised", "mu2D"), "SIDM_zero_weight_vs_mu2D": ("SIDM_zero_weight", "mu2D")}
    comp = {s: {p: S23.summary(np.array([z[a][n] - z[b][n] for n in sub])) for p, (a, b) in pairs.items()}
            for s, sub in subsets.items()}
    dc_lap = sum(lap["DC14_bulge"].values())
    dc_nes = sum(z["DC14"].values())
    checks = {"DC14_nested_vs_laplace": {"laplace": r6(dc_lap), "nested": r6(dc_nes), "relative_difference": r6(abs(dc_nes - dc_lap) / abs(dc_lap))},
              "gNFW_nested_vs_laplace": {"laplace": r6(sum(lap["gNFW_bulge"].values())), "nested": r6(sum(z["gNFW"].values()))},
              "DC14free_nested_vs_laplace": {"laplace": r6(sum(lap["DC14free_bulge"].values())), "nested": r6(sum(z["DC14free"].values()))},
              "any_hit_maxcall": any(v["hit_maxcall"] for k in nested for v in nested[k].values()),
              "max_nested_err": r6(max(v["err"] for k in nested for v in nested[k].values()))}
    gam = np.array([nested["gNFW_bulge"][n]["extra_mean"] for n in names])
    xf = {n: nested["DC14free_bulge"][n]["extra_mean"] for n in names}
    xphys = {}
    for gx in T22.GALS:
        th = np.array(fits["DC14free_bulge"]["_per"][gx.name]["theta"])
        xphys[gx.name] = math.log10(gx.mstar4(th, SPECS["DC14free_bulge"]) / 10 ** th[gx.layout(SPECS["DC14free_bulge"]).index("lm")])
    shape = {"gNFW_gamma_posterior_mean_median": r6(float(np.median(gam))), "gNFW_n_gamma_below_0.5": int((gam < 0.5).sum()),
             "DC14free_X_posterior_mean_median": r6(float(np.median(list(xf.values())))),
             "DC14free_X_minus_Xphys_at_map_median": r6(float(np.median([xf[n] - xphys[n] for n in names])))}
    sidm = {"prior_mass_median": r6(float(np.median(list(pmass.values())))), "prior_mass_min": r6(min(pmass.values())),
            "sum_minus_2_ln_prior_mass": r6(sum(-2 * math.log(max(p, 1.0 / N_PRIOR_SIDM)) for p in pmass.values())),
            "sum_zero_weight": r6(sum(z["SIDM_zero_weight"].values())), "sum_renormalised": r6(sum(z["SIDM_renormalised"].values()))}
    C53, C62 = comp["clean_53"], comp["all"]
    inside = lambda c: c["boot_95"][0] <= 0 <= c["boot_95"][1]
    gain6 = sidm["sum_zero_weight"] - sidm["sum_renormalised"]
    verdicts = {
        "W1_gnfw_53_-130_+100_ci_contains_0": bool(-130 <= C53["gNFW_vs_mu2D"]["delta"] <= 100 and inside(C53["gNFW_vs_mu2D"])),
        "W2_gnfw_behind_dc14_53_by_more_than_50": bool(C53["gNFW_vs_DC14"]["delta"] > 50),
        "W3_dc14free_worse_than_dc14_62": bool(C62["DC14free_vs_DC14"]["delta"] > 0),
        "W4_dc14free_53_ci_contains_0": bool(inside(C53["DC14free_vs_mu2D"])),
        "W5_dc14_nested_laplace_within_1pc": bool(checks["DC14_nested_vs_laplace"]["relative_difference"] < 0.01),
        "W6_sidm_renormalisation_gain_20_100": bool(20 <= gain6 <= 100),
        "W7_sidm_renormalised_ci_contains_0": bool(inside(C62["SIDM_renormalised_vs_mu2D"])),
    }
    gem = {"G1_gnfw_53_-160_+80": bool(-160 <= C53["gNFW_vs_mu2D"]["delta"] <= 80),
           "G2_gnfw_vs_dc14_53_+20_+220": bool(20 <= C53["gNFW_vs_DC14"]["delta"] <= 220),
           "G3_dc14free_53_-210_+20": bool(-210 <= C53["DC14free_vs_mu2D"]["delta"] <= 20)}
    below = lambda c: c["boot_95"][1] < 0
    if below(C53["gNFW_vs_mu2D"]) and below(C62["gNFW_vs_mu2D"]):
        gem["rule"] = "hybrid 16 -> 13"
    elif inside(C53["gNFW_vs_mu2D"]) and C53["DC14free_vs_DC14"]["delta"] <= 0:
        gem["rule"] = "hybrid 16 -> 18 (X free tested on the 53)"
    else:
        gem["rule"] = "no rule applies (on the 53)"
    gem["rule_with_X_free_on_62"] = ("hybrid 16 -> 18" if inside(C53["gNFW_vs_mu2D"]) and C62["DC14free_vs_DC14"]["delta"] <= 0
                                     else gem["rule"] if gem["rule"].startswith("hybrid 16 -> 13") else "no rule applies")
    if below(C53["gNFW_vs_mu2D"]) and below(C62["gNFW_vs_mu2D"]):
        mine = "particle 75 -> 77, hybrid 15 -> 13"
    elif inside(C53["gNFW_vs_mu2D"]) and C62["DC14free_vs_DC14"]["delta"] <= 0:
        mine = "hybrid 15 -> 18, particle 75 -> 72"
    else:
        mine = "no change (75 / 15)"
    per = {n: {k: r6(z[k][n]) for k in z} | {"sidm_prior_mass": r6(pmass[n]), "gNFW_gamma_mean": r6(nested["gNFW_bulge"][n]["extra_mean"]),
                                             "DC14free_X_mean": r6(xf[n]), "inclination": inc[n]} for n in names}
    return {"n_galaxies": len(names), "subset_sizes": {k: len(v) for k, v in subsets.items()}, "best_mond_law": best,
            "hyperparameters": {k: {kk: (r6(vv) if vv is not None else None) for kk, vv in v.items()} for k, v in hyp.items()},
            "totals": {k: r6(sum(v.values())) for k, v in z.items()}, "comparisons": comp, "checks": checks, "shape": shape,
            "sidm_zero_weight_bias": sidm, "verdicts": verdicts, "gemini": gem, "update_mine": mine, "per_galaxy": per}


def main():
    out = run()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(json.dumps({k: out[k] for k in ("totals", "checks", "shape", "sidm_zero_weight_bias", "verdicts", "gemini", "update_mine")}, indent=1))
    log(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
