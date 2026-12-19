"""
19_tour3_audit_v44.py
---------------------
Note V44, round 3: audit of the round-2 result Delta(-2 ln Z) = -1005.6 (DC14 against mu_2D, rule M1).
Predictions S1-S6 and the update rules were committed before this script (section 6, commit 7e9f71f).

AI-assisted calculations, not peer-reviewed. Do not use python -I.

A  Concentration: per-galaxy Delta recomputed with script 18 (deterministic, checked against round 2);
   share of the 5 galaxies with the largest |Delta_g|.
B  DC14 domain: X = log10(M*/M_vir) at the maximum; variant with NFW and no concentration factor above -1.3.
   The variant figure of this script (-822.9) is wrong: the optimiser stops on the discontinuity at X = -1.3.
   Use scripts/20_tour3_domaine_v44.py (nested sampling, both versions).
C  Nested sampling (dynesty, no Laplace approximation) on 10 galaxies, the 5 largest |Delta_g| and the 5 closest
   to the median, for DC14 and mu_2D at the round-2 sigma_int. The prior truncation by the fit bounds is
   corrected, so ln Z can be compared with Laplace.
D  Correlated residuals: covariance diag(err^2 + sigma^2) + tau^2 exp(-|r_i - r_j| / (k R_d)), k = 1 and 2,
   sigma and tau fitted by maximum likelihood for each model; Laplace evidence; bootstrap over galaxies.

Usage: python scripts/19_tour3_audit_v44.py   (about 20 to 30 min; writes results/tour3_audit_v44.json).
Too long for the global audit, which only checks that the file exists.
"""
import importlib.util
import json
import math
import os
import sys
import time

import numpy as np
from scipy.optimize import minimize
from scipy.special import ndtr, ndtri
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour3_audit_v44.json")
SEED = 20261219


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T18 = _module("tour2_v44", "18_tour2_dc14_v44.py")
E11, H16 = T18.E11, T18.H16
MU, DC14 = "mu2D_0.77", "DC14"
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f} s] {msg}", flush=True)


def galaxies(rule="M1"):
    err = T18.read_errors()
    return [T18.Galaxy(g, err[g["name"]], rule) for g in E11.sparc_control()]


# ======================================================================= residuals and priors, split
def resid(gx, th, model):
    """Data residuals only (same physics as Galaxy.m2lnp, without the prior terms)."""
    lyd, fd, inc = th[0], th[1], th[2]
    gb = gx.gbar(lyd)
    gobs = gx.v ** 2 * 1e6 / (gx.r * E11.KPC) * (math.sin(math.radians(gx.inc)) / math.sin(math.radians(inc))) ** 2 / fd
    if model in E11.MODELS:
        nu, a0 = E11.MODELS[model]
        gmod = gb * nu(gb / a0)
    else:
        ms, rr = gx.mstar(lyd, fd), gx.r * fd
        gmod = gb + T18.v2_dc14(rr, th[3], th[4], ms) * 1e6 / (rr * E11.KPC)
    return np.log10(gobs) - np.log10(gmod)


def white(d, gx, sig):
    s2 = gx.sm ** 2 + sig ** 2
    return float(np.sum(d ** 2 / s2 + np.log(2 * math.pi * s2)))


def prior_part(gx, th, model, sig):
    tot, _, d = gx.m2lnp(th, model, sig)
    return tot - white(d, gx, sig)


# ======================================================================= A + B
def section_ab(gals):
    out = {}
    res = {m: T18.run_model(gals, m) for m in (MU, DC14)}
    log("round-2 fits recomputed")
    names = [gx.name for gx in gals]
    dz = np.array([res[DC14]["_per_galaxy"][n]["m2lnZ"] - res[MU]["_per_galaxy"][n]["m2lnZ"] for n in names])
    order = np.argsort(-np.abs(dz))
    top5 = order[:5]
    med = np.median(dz)
    rest = [i for i in np.argsort(np.abs(dz - med)) if i not in top5][:5]
    rng = np.random.default_rng(SEED)
    keep = np.setdiff1d(np.arange(len(dz)), top5)
    boot = np.array([dz[keep][rng.integers(0, len(keep), len(keep))].sum() for _ in range(10000)])
    out["A_concentration"] = {
        "delta_total": float(dz.sum()), "round2_m2lnZ_mu2D": res[MU]["m2lnZ"], "round2_m2lnZ_DC14": res[DC14]["m2lnZ"],
        "top5": [{"name": names[i], "delta": float(dz[i])} for i in top5],
        "top5_share_of_total": float(dz[top5].sum() / dz.sum()),
        "delta_without_top5": float(dz[keep].sum()), "boot_95_without_top5": [float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5))],
        "median_set": [{"name": names[i], "delta": float(dz[i])} for i in rest],
        "sigma_int": {MU: res[MU]["sigma_int"], DC14: res[DC14]["sigma_int"]}}
    # B: domain of DC14 at the maximum
    sig_dc = res[DC14]["sigma_int"]
    xs, thetas = [], {}
    for gx in gals:
        th = gx.fit(DC14, sig_dc)
        thetas[gx.name] = th
        xs.append(math.log10(gx.mstar(th[0], th[1]) / 10 ** th[3]))
    xs = np.array(xs)
    out["B_domain"] = {"n_below_-4.1": int((xs < -4.1).sum()), "n_above_-1.3": int((xs > -1.3).sum()),
                       "x_range": [float(xs.min()), float(xs.max())],
                       "above": [n for n, x in zip(names, xs) if x > -1.3], "below": [n for n, x in zip(names, xs) if x < -4.1]}
    return out, res, dz, names, top5, rest, thetas


class GalaxyNFWAbove(T18.Galaxy):
    """DC14 variant: above X = -1.3, NFW shape and dark-matter-only concentration (no DC14 factor)."""

    def m2lnp(self, th, model, sig):
        if model != DC14:
            return super().m2lnp(th, model, sig)
        lyd, fd = th[0], th[1]
        x = math.log10(self.mstar(lyd, fd) / 10 ** th[3])
        if x <= T18.DC["x_max"]:
            return super().m2lnp(th, model, sig)
        lm, lc, inc = th[3], th[4], th[2]
        gb = self.gbar(lyd)
        gobs = self.v ** 2 * 1e6 / (self.r * E11.KPC) * (math.sin(math.radians(self.inc)) / math.sin(math.radians(inc))) ** 2 / fd
        ms, rr = self.mstar(lyd, fd), self.r * fd
        lm200 = H16.log_m200_from_mstar(ms)
        lm0, sm_ = T18.m200_to_mvir(lm200), H16.sigma_log_m(lm200)
        lc0 = math.log10(T18.cvir_dmo(lm))
        m = 10 ** lm
        rv = T18.r_vir(m)
        rs = rv / 10 ** lc
        v2 = T18.G_KPC * m * T18.enclosed(rr / rs, 1.0, 3.0, 1.0) / T18.enclosed(rv / rs, 1.0, 3.0, 1.0) / rr
        gmod = gb + v2 * 1e6 / (rr * E11.KPC)
        pulls = [(lyd - math.log10(self.yd0)) / T18.PRI["log_upsilon_dex"], (fd - 1) / (self.sD / self.D),
                 (inc - self.inc) / self.sinc, (lm - lm0) / sm_, (lc - lc0) / T18.DMV["scatter_dex"]]
        widths = [T18.PRI["log_upsilon_dex"], self.sD / self.D, self.sinc, sm_, T18.DMV["scatter_dex"]]
        d = np.log10(gobs) - np.log10(gmod)
        s2 = self.sm ** 2 + sig ** 2
        data = float(np.sum(d ** 2 / s2 + np.log(2 * math.pi * s2)))
        return data + float(sum(p * p + math.log(2 * math.pi * w * w) for p, w in zip(pulls, widths))), pulls, d


def section_b_variant(res_mu):
    err = T18.read_errors()
    gv = [GalaxyNFWAbove(g, err[g["name"]], "M1") for g in E11.sparc_control()]
    rv = T18.run_model(gv, DC14)
    names = [gx.name for gx in gv]
    dz = np.array([rv["_per_galaxy"][n]["m2lnZ"] - res_mu["_per_galaxy"][n]["m2lnZ"] for n in names])
    rng = np.random.default_rng(SEED)
    boot = np.array([dz[rng.integers(0, len(dz), len(dz))].sum() for _ in range(10000)])
    return {"delta_vs_mu2D": float(dz.sum()), "boot_95": [float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5))],
            "n_gal_prefer_mu2D": int((dz > 0).sum()), "sigma_int": rv["sigma_int"]}


# ======================================================================= C: nested sampling
def tables():
    """Fast interpolation of the abundance-matching prior (centre and width) in log M*."""
    grid = np.arange(5.0, 12.5001, 0.002)
    lm200 = np.array([H16.log_m200_from_mstar(10 ** x) for x in grid])
    lmv = np.array([T18.m200_to_mvir(v) for v in lm200])
    sm = np.array([H16.sigma_log_m(v) for v in lm200])
    return grid, lmv, sm


def trunc_ppf(u, mu, s, lo, hi):
    a, b = ndtr((lo - mu) / s), ndtr((hi - mu) / s)
    return mu + s * ndtri(a + u * (b - a))


def nested(gx, model, sig, tab, seed):
    import dynesty
    grid, lmv, smv = tab
    bnd = gx.bounds(model)
    ly0 = math.log10(gx.yd0)
    w = [T18.PRI["log_upsilon_dex"], gx.sD / gx.D, gx.sinc]
    mu0 = [ly0, 1.0, gx.inc]

    def ptf(u):
        th = np.empty(len(u))
        for k in range(3):
            th[k] = trunc_ppf(u[k], mu0[k], w[k], *bnd[k])
        if model == DC14:
            lms = math.log10(gx.mstar(th[0], th[1]))
            c_m, s_m = float(np.interp(lms, grid, lmv)), float(np.interp(lms, grid, smv))
            th[3] = trunc_ppf(u[3], c_m, s_m, *bnd[3])
            x = min(max(lms - th[3], T18.DC["x_min"]), T18.DC["x_max"])
            c0 = math.log10(T18.cvir_dmo(th[3]) * (1 + T18.DC["conc_amp"] * math.exp(T18.DC["conc_slope"] * (x + T18.DC["conc_shift"]))))
            th[4] = trunc_ppf(u[4], c0, T18.DMV["scatter_dex"], *bnd[4])
        return th

    def loglike(th):
        d = resid(gx, th, model)
        return -0.5 * white(d, gx, sig)

    ndim = 5 if model == DC14 else 3
    s = dynesty.NestedSampler(loglike, ptf, ndim, nlive=300, sample="rslice", rstate=np.random.default_rng(seed))
    s.run_nested(dlogz=0.1, maxcall=4_000_000, print_progress=False)
    r = s.results
    lnz, err = float(r.logz[-1]), float(r.logzerr[-1])
    # mass of the truncated Gaussians for D and i (the other bounds are many sigma away)
    lnmass = sum(math.log(norm.cdf((bnd[k][1] - mu0[k]) / w[k]) - norm.cdf((bnd[k][0] - mu0[k]) / w[k])) for k in (0, 1, 2))
    return {"m2lnZ_nested": -2 * (lnz + lnmass), "err_m2lnZ": 2 * err, "n_calls": int(np.sum(r.ncall)),
            "hit_maxcall": bool(np.sum(r.ncall) >= 4_000_000)}


_GALS, _TAB = None, None


def _job(args):
    """One nested-sampling run (worker process); galaxies and tables are rebuilt once per worker."""
    global _GALS, _TAB
    i, model, sig, seed = args
    if _GALS is None:
        import warnings
        warnings.filterwarnings("ignore")
        _GALS, _TAB = galaxies("M1"), tables()
    t = time.time()
    r = nested(_GALS[i], model, sig, _TAB, seed)
    r["seconds"] = round(time.time() - t, 1)
    return i, model, r


def section_c(gals, res, names, top5, rest):
    from multiprocessing import get_context
    idx = list(top5) + list(rest)
    jobs = [(int(i), m, res[m]["sigma_int"], SEED + 10 * j + (1 if m == MU else 0)) for j, i in enumerate(idx) for m in (DC14, MU)]
    out = {}
    with get_context("fork").Pool(2) as pool:
        for i, m, r in pool.imap_unordered(_job, jobs):
            out[(i, m)] = r
            log(f"nested {gals[i].name} {m}: -2lnZ {r['m2lnZ_nested']:.1f} (Laplace {res[m]['_per_galaxy'][gals[i].name]['m2lnZ']:.1f}), {r['n_calls']} appels, {r['seconds']} s")
    rows = []
    for j, i in enumerate(idx):
        gx = gals[i]
        row = {"name": gx.name, "set": "top5" if j < 5 else "median"}
        for model in (DC14, MU):
            row[model] = {"m2lnZ_laplace": res[model]["_per_galaxy"][gx.name]["m2lnZ"], **out[(i, model)]}
        row["delta_laplace"] = row[DC14]["m2lnZ_laplace"] - row[MU]["m2lnZ_laplace"]
        row["delta_nested"] = row[DC14]["m2lnZ_nested"] - row[MU]["m2lnZ_nested"]
        rows.append(row)
    dl, dn = sum(r["delta_laplace"] for r in rows), sum(r["delta_nested"] for r in rows)
    return {"galaxies": rows, "delta_laplace_sum": dl, "delta_nested_sum": dn,
            "relative_difference": abs(dn - dl) / abs(dl), "same_sign_count": sum(np.sign(r["delta_laplace"]) == np.sign(r["delta_nested"]) for r in rows)}


# ======================================================================= D: correlated residuals
def chol_terms(gx, sig, tau, k):
    r = gx.r
    rd = max(gx.g["Rd"], 0.05 * float(r.max()))
    c = np.diag(gx.sm ** 2 + sig ** 2) + tau ** 2 * np.exp(-np.abs(r[:, None] - r[None, :]) / (k * rd))
    l_ = np.linalg.cholesky(c)
    return l_, 2 * float(np.sum(np.log(np.diag(l_)))) + len(r) * math.log(2 * math.pi)


def corr_data(d, ch):
    y = np.linalg.solve(ch[0], d)
    return float(y @ y) + ch[1]


def fit_corr(gx, model, sig, tau, k, ch):
    def f(t):
        d = resid(gx, t, model)
        return corr_data(d, ch) + prior_part(gx, t, model, sig)
    best = None
    for th0 in gx.start(model):
        r = minimize(f, th0, method="L-BFGS-B", bounds=gx.bounds(model))
        if best is None or r.fun < best.fun:
            best = r
    return np.array(best.x), f


def laplace_generic(f, th, gx, model):
    k = len(th)
    steps = np.array([1e-3, 1e-3 * max(gx.sD / gx.D, 0.01) * 10, 0.02, 1e-3, 1e-3])[:k]
    g = lambda t: 0.5 * f(t)
    hess = np.zeros((k, k))
    for i in range(k):
        for j in range(i, k):
            ei, ej = np.zeros(k), np.zeros(k)
            ei[i], ej[j] = steps[i], steps[j]
            hess[i, j] = hess[j, i] = (g(th + ei + ej) - g(th + ei - ej) - g(th - ei + ej) + g(th - ei - ej)) / (4 * steps[i] * steps[j])
    ev = np.linalg.eigvalsh(hess)
    return 2 * g(th) - k * math.log(2 * math.pi) + float(np.sum(np.log(np.abs(ev)))), bool(np.all(ev > 0))


def run_corr(gals, model, k, sig0):
    sig, tau = sig0, 0.03
    for it in range(3):
        chs = {gx.name: chol_terms(gx, sig, tau, k) for gx in gals}
        th = {gx.name: fit_corr(gx, model, sig, tau, k, chs[gx.name])[0] for gx in gals}
        ds = {gx.name: resid(gx, th[gx.name], model) for gx in gals}

        def tot(p):
            s, t = math.exp(p[0]), math.exp(p[1])
            return sum(corr_data(ds[gx.name], chol_terms(gx, s, t, k)) for gx in gals)
        r = minimize(tot, [math.log(sig), math.log(tau)], method="Nelder-Mead", options={"xatol": 1e-3, "fatol": 1e-2})
        sig, tau = math.exp(r.x[0]), math.exp(r.x[1])
        log(f"  corr {model} k={k} pass {it}: sigma {sig:.4f} tau {tau:.4f}")
    per, n_pd = {}, 0
    for gx in gals:
        ch = chol_terms(gx, sig, tau, k)
        th, f = fit_corr(gx, model, sig, tau, k, ch)
        z, ok = laplace_generic(f, th, gx, model)
        per[gx.name] = {"m2lnZ": z, "m2lnP": f(th)}
        n_pd += ok
    return {"sigma_int": sig, "tau": tau, "m2lnZ": sum(v["m2lnZ"] for v in per.values()), "hessian_pd": n_pd, "_per_galaxy": per}


def section_d(gals, res):
    out = {}
    for k in (1.0, 2.0):
        rr = {m: run_corr(gals, m, k, res[m]["sigma_int"]) for m in (MU, DC14)}
        names = [gx.name for gx in gals]
        dz = np.array([rr[DC14]["_per_galaxy"][n]["m2lnZ"] - rr[MU]["_per_galaxy"][n]["m2lnZ"] for n in names])
        rng = np.random.default_rng(SEED)
        boot = np.array([dz[rng.integers(0, len(dz), len(dz))].sum() for _ in range(10000)])
        out[f"k_{k:g}_Rd"] = {"delta_vs_mu2D": float(dz.sum()), "boot_95": [float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5))],
                              "n_gal_prefer_mu2D": int((dz > 0).sum()),
                              "models": {m: {kk: v for kk, v in rr[m].items() if kk != "_per_galaxy"} for m in rr}}
        log(f"corr k={k}: delta {dz.sum():+.1f}")
    return out


def run():
    gals = galaxies("M1")
    ab, res, dz, names, top5, rest, _ = section_ab(gals)
    log("A, B done")
    ab["B_domain"]["variant_nfw_above_-1.3"] = section_b_variant(res[MU])
    log("B variant done")
    c = section_c(gals, res, names, top5, rest)
    log("C done")
    d = section_d(gals, res)
    log("D done")
    a = ab["A_concentration"]
    v = ab["B_domain"]
    verdicts = {
        "S1_top5_share_30_70": 0.3 <= a["top5_share_of_total"] <= 0.7,
        "S2_nested_confirms_laplace": (np.sign(c["delta_nested_sum"]) == np.sign(c["delta_laplace_sum"])
                                        and c["relative_difference"] < 0.2 and c["same_sign_count"] >= 8),
        "S3_corr_k1_halves_delta": abs(d["k_1_Rd"]["delta_vs_mu2D"]) <= 0.5 * abs(a["delta_total"]),
        "S4_corr_negative_ci_below_0_k1_k2": all(d[x]["delta_vs_mu2D"] < 0 and d[x]["boot_95"][1] < 0 for x in ("k_1_Rd", "k_2_Rd")),
        "S5_out_of_domain_3_15": 3 <= v["n_below_-4.1"] + v["n_above_-1.3"] <= 15,
        "S6_nfw_above_changes_lt_100": abs(v["variant_nfw_above_-1.3"]["delta_vs_mu2D"] - a["delta_total"]) < 100,
    }
    inconclusive = (np.sign(c["delta_nested_sum"]) != np.sign(c["delta_laplace_sum"])
                    or any(d[x]["boot_95"][0] <= 0 <= d[x]["boot_95"][1] for x in ("k_1_Rd", "k_2_Rd")))
    verdicts["rule"] = "round 2 inconclusive: back to 75 / 15" if inconclusive else "round 2 holds: keep 78 / 12"
    return H16.r6({"script": "scripts/19_tour3_audit_v44.py", "predictions_commit": "7e9f71f", **ab, "C_nested": c,
                   "D_correlated": d, "verdicts": verdicts, "runtime_s": None})


def main():
    out = run()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(json.dumps(out["verdicts"], indent=1))
    log(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
