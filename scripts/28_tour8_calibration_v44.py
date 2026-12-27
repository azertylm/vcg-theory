#!/usr/bin/env python3
"""
28_tour8_calibration_v44.py
---------------------------
Note V58, round 8. Protocol and predictions Z1-Z8 committed before this script was written
(docs/NOTE_V58_TOUR_08_CALIBRATION.md, section 16, commit 3f1177a).

AI-assisted calculations, not peer-reviewed. Do not use python -I.

Calibration by simulation of Delta = -2 ln Z(halo) - [-2 ln Z(mu_2D)] (frame of round 7, script 27 imported):
  pure     10 mocks: mu_2D truth (round-7 maximum), noise of mu_2D (sigma, tau = 0.0416).
  syst     10 mocks: mu_2D truth with a disc M/L gradient, plus non-circular motions (forms proposed by Gemini);
           background noise tau_base tuned on the first mock (two corrections of tau_base^2) so that mu_2D
           recovers tau = 0.0416.
  halo      6 mocks: SIDM of Yang truth (round-7 maximum), noise of SIDM of Yang (sigma, tau = 0.0254).
On every mock: mu_2D (sigma, tau, a0 by maximum likelihood, Laplace), gNFW (sigma, tau by maximum likelihood,
nested sampling with 150 live points; evidence at mu_2D's (sigma, tau) by reweighting the nested samples),
SIDM of Yang (Laplace, own and mu_2D's (sigma, tau)). The real data are redone the same way.
Also: weight of the k < 1 galaxies in the round-7 SIDM score, SIDM with k = 4 fixed, sigma/m on a grid.

Usage: python scripts/28_tour8_calibration_v44.py   (about 1.5 h on 2 cores; writes results/tour8_calibration_v44.json)
A cache outside the repository (../tour8_cache_v44.json) lets an interrupted run resume.
"""
import copy
import importlib.util
import json
import math
import os
import sys
import time
import warnings

import numpy as np
from scipy.special import logsumexp

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour8_calibration_v44.json")
CACHE = os.path.join(os.path.dirname(BASE), "tour8_cache_v44.json")
CACHE7 = os.path.join(os.path.dirname(BASE), "tour7_cache_v44.json")
IN5 = os.path.join(BASE, "results", "tour5_sidm_cein_v44.json")
IN6 = os.path.join(BASE, "results", "tour6_gnfw_dc14libre_v44.json")
IN6C = os.path.join(BASE, "results", "tour6_controle_tau_v44.json")
IN7 = os.path.join(BASE, "results", "tour7_yang_diversite_v44.json")
sys.path.insert(0, os.path.join(BASE, "scripts"))
warnings.filterwarnings("ignore")


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


S27 = _module("s27_tour7", "27_tour7_yang_diversite_v44.py")
S25, S23, T22, T19, E11, H16 = S27.S25, S27.S23, S27.T22, S27.T19, S27.E11, S27.H16
PRI, DMV = T22.PRI, T22.DMV
SEED = PRI["seed"]
SPECS = S27.SPECS
r6 = T22.r6
T0 = time.time()
N_FAM = {"pure": 10, "syst": 10, "halo": 6}
NLIVE = 150
TAU_TARGET = None          # tau of mu_2D on the real data, set in run()


def log(msg):
    print(f"[{time.time() - T0:7.1f} s] {msg}", flush=True)


# ======================================================================= SIDM variant with k = 4 fixed
_yang_state_orig = S27.yang_state


def _yang_state_k(lm, lc, mh, rh):
    st = _yang_state_orig(lm, lc, mh, rh)
    if S27.YANG.get("k4"):
        st["k"] = 4.0
    return st


S27.yang_state = _yang_state_k


# ======================================================================= mocks
DATA, MOCKS = None, {}


def _frame(gx, th):
    return (math.sin(math.radians(th[2])) / math.sin(math.radians(gx.inc))) ** 2 * th[1]


def _finish(gx, lg):
    m = copy.copy(gx)
    m.v = np.sqrt(10 ** lg * gx.r * E11.KPC / 1e6 * m._conv)
    del m._conv
    m._su, m._ssign, m._scache = None, 0.0, None
    return m


def make_pure(theta, hyp, rep):
    return S27.make_mocks(DATA, theta, hyp, rep)


def make_halo(theta, hyp, rep):
    spec = SPECS["SIDMY_bulge"]
    out = []
    for i, gx in enumerate(DATA):
        th = np.array(theta[gx.name])
        lg = np.log10(gx.gmod(th, spec, None))
        rng = np.random.default_rng(SEED + 40000 + 1000 * rep + i)
        lg = lg + T22.chol(gx, hyp["sig"], hyp["tau"])[0] @ rng.standard_normal(len(lg))
        gx._conv = _frame(gx, th)
        out.append(_finish(gx, lg))
        del gx._conv
    return out


def make_syst(theta, hyp, rep, tau_base, info=None):
    spec = SPECS["mu2D_full"]
    out = []
    for i, gx in enumerate(DATA):
        th = np.array(theta[gx.name])
        rng = np.random.default_rng(SEED + 30000 + 1000 * rep + i)
        gml = float(np.clip(rng.normal(-0.04, 0.03), -0.12, 0.04))
        t = copy.copy(gx)
        t.vd = gx.vd * np.sqrt(10 ** (gml * (gx.r / gx.rd - 1.5)))
        conv = _frame(gx, th)
        v = np.sqrt(t.gmod(th, spec, hyp["a0"]) * gx.r * E11.KPC / 1e6 * conv)
        vmax = float(v.max())
        rp = rng.uniform(0.5, 1.5) * gx.rd
        phi = rng.uniform(0.0, math.pi)
        amed = max(4.5, 0.05 * vmax)
        amp = min(10 ** rng.normal(math.log10(amed), 0.25), 25.0, 0.25 * vmax)
        dv = math.cos(2 * phi) * amp * (gx.r / rp) * np.exp(1 - gx.r / rp)
        vs = np.maximum(v + dv, 0.3 * v)
        lg = np.log10(vs ** 2 * 1e6 / (gx.r * E11.KPC) / conv)
        lg = lg + T22.chol(gx, hyp["sig"], tau_base)[0] @ rng.standard_normal(len(lg))
        gx._conv = conv
        out.append(_finish(gx, lg))
        del gx._conv
        if info is not None:
            info[gx.name] = {"ml_gradient_dex_per_rd": gml, "nc_amplitude_kms": amp * math.cos(2 * phi), "r_p_over_rd": rp / gx.rd}
    return out


# ======================================================================= gNFW nested sampling with reweighting
def nested8(gx, hyp, hyp2, seed):
    import dynesty
    from scipy.stats import norm
    if S25._TAB is None:
        S25._TAB = S25._tables()
    grid, lm2t, _, smt = S25._TAB
    spec = SPECS["gNFW_bulge"]
    names = gx.layout(spec)
    bnd = gx.bounds4(spec)
    mu0 = {"lyd": math.log10(gx.yd0), "fd": 1.0, "inc": gx.inc, "lyb": T22.LYB0}
    w = {"lyd": PRI["log_upsilon_dex"], "fd": gx.sD / gx.D, "inc": gx.sinc, "lyb": T22.LYB_W}
    fixed = [i for i, n in enumerate(names) if n in mu0]
    i_m, i_c = names.index("lm"), names.index("lc")
    ch, ch2 = T22.chol(gx, hyp["sig"], hyp["tau"]), T22.chol(gx, hyp2["sig"], hyp2["tau"])

    def ptf(u):
        th = np.empty(len(u))
        for i in fixed:
            th[i] = T19.trunc_ppf(u[i], mu0[names[i]], w[names[i]], *bnd[i])
        lms = math.log10(gx.mstar4(th, spec))
        th[i_m] = T19.trunc_ppf(u[i_m], float(np.interp(lms, grid, lm2t)), float(np.interp(lms, grid, smt)), *bnd[i_m])
        th[-1] = S25.G_LO + (S25.G_HI - S25.G_LO) * u[-1]
        th[i_c] = T19.trunc_ppf(u[i_c], math.log10(H16.c200(th[i_m])), DMV["scatter_dex"], *bnd[i_c])
        return th

    def loglike(th):
        return -0.5 * T19.corr_data(gx.resid4(th, spec, None), ch)

    s = dynesty.NestedSampler(loglike, ptf, len(names), nlive=NLIVE, sample="rslice", rstate=np.random.default_rng(seed))
    s.run_nested(dlogz=0.1, maxcall=4_000_000, print_progress=False)
    r = s.results
    lnmass = sum(math.log(norm.cdf((bnd[i][1] - mu0[names[i]]) / w[names[i]]) - norm.cdf((bnd[i][0] - mu0[names[i]]) / w[names[i]]))
                 for i in fixed)
    lwt = r.logwt - r.logz[-1]
    lwt = lwt - logsumexp(lwt)
    l2 = np.array([-0.5 * T19.corr_data(gx.resid4(th, spec, None), ch2) for th in r.samples])
    lr = lwt + l2 - r.logl
    lz = float(logsumexp(lr))
    m2 = -2 * (float(r.logz[-1]) + lnmass)
    return {"m2lnZ": m2, "m2lnZ_alt": m2 - 2 * lz, "ess_alt": float(math.exp(2 * lz - logsumexp(2 * lr))),
            "err": 2 * float(r.logzerr[-1]), "hit_maxcall": bool(np.sum(r.ncall) >= 4_000_000)}


def laplace_set(gals, key, hyp):
    out = {}
    for gx in gals:
        ch = T22.chol(gx, hyp["sig"], hyp["tau"])
        th, f = T22.fit(gx, SPECS[key], hyp.get("a0"), ch)
        out[gx.name] = float(T22.laplace(f, th, gx, SPECS[key])[0])
    return out


# ======================================================================= jobs
def _gals(fam, rep):
    return DATA if fam == "data" else MOCKS[(fam, rep)]


def _job(job):
    kind = job[0]
    t = time.time()
    if kind == "fit":
        _, tag, fam, rep, key, variant = job
        saved = dict(S27.YANG)
        S27.YANG.update(variant or {})
        try:
            T22.GALS = _gals(fam, rep)
            r = T22.run_spec(key, None)
        finally:
            S27.YANG.clear()
            S27.YANG.update(saved)
        log(f"fit {tag}: Laplace {r['m2lnZ']:.1f}, tau {r['hyp']['tau']:.4f} ({time.time() - t:.0f} s)")
        return kind, tag, {"hyp": r["hyp"], "m2lnZ": r["m2lnZ"], "per": {n: v["m2lnZ"] for n, v in r["_per"].items()}}
    if kind == "tune":
        theta, hyp = job[1], job[2]
        tb, hist = 0.035, []
        for _ in range(2):
            T22.GALS = make_syst(theta, hyp, 0, tb)
            tr = T22.run_spec("mu2D_full", None)["hyp"]["tau"]
            hist.append({"tau_base": tb, "tau_recovered": tr})
            tb = math.sqrt(max(tb ** 2 + TAU_TARGET ** 2 - tr ** 2, 1e-6))
            log(f"tune: tau_base -> {tb:.4f} (recovered {tr:.4f})")
        return kind, "tune", {"tau_base": tb, "history": hist}
    if kind == "lapmu":
        _, tag, fam, rep, hyp = job
        r = laplace_set(_gals(fam, rep), "SIDMY_bulge", hyp)
        log(f"Laplace SIDMY at mu_2D tau {tag}: {sum(r.values()):.1f} ({time.time() - t:.0f} s)")
        return kind, tag, r
    _, tag, fam, rep, i, hyp, hyp2, seed = job
    gx = _gals(fam, rep)[i]
    r = nested8(gx, hyp, hyp2, seed)
    return kind, f"{tag}|{gx.name}", r


def _save(cache):
    with open(CACHE + ".tmp", "w", encoding="utf-8") as f:
        json.dump(cache, f, default=S27._jsonable)
    os.replace(CACHE + ".tmp", CACHE)


def _pool_run(cache, jobs, ctx):
    if not jobs:
        return
    n = 0
    with ctx.Pool(2) as pool:
        for kind, tag, r in pool.imap_unordered(_job, jobs):
            cache[kind][tag] = r
            n += 1
            if kind != "nest" or n % 20 == 0:
                _save(cache)
            if kind == "nest" and n % 100 == 0:
                log(f"  {n} / {len(jobs)} jobs")
    _save(cache)


def run():
    global DATA, TAU_TARGET
    from multiprocessing import get_context
    ctx = get_context("fork")
    with open(IN5, encoding="utf-8") as f:
        prev = json.load(f)
    with open(CACHE7, encoding="utf-8") as f:
        c7 = json.load(f)
    cache = {"fit": {}, "tune": {}, "lapmu": {}, "nest": {}}
    if os.path.exists(CACHE):
        with open(CACHE, encoding="utf-8") as f:
            cache = json.load(f)
    DATA = S27.galaxies()
    S27.DATA = DATA
    T22.GALS = DATA
    names = [gx.name for gx in DATA]
    m = prev["models"]["mu2D_full"]
    hyp_mu = {"sig": m["sigma"], "tau": m["tau"], "a0": m["a0"]}
    TAU_TARGET = hyp_mu["tau"]
    th_mu = {n: v["theta"] for n, v in c7["maps"]["mu2D_truth"].items()}
    th_y = {n: v["theta"] for n, v in c7["fits"]["SIDMY_data"]["per"].items()}
    hyp_y = c7["fits"]["SIDMY_data"]["hyp"]
    for rep in range(N_FAM["pure"]):
        MOCKS[("pure", rep)] = make_pure(th_mu, hyp_mu, rep)
    for rep in range(N_FAM["halo"]):
        MOCKS[("halo", rep)] = make_halo(th_y, hyp_y, rep)
    log("pure and halo mocks built")
    models = (("mu2D", "mu2D_full"), ("gNFW", "gNFW_bulge"), ("SIDMY", "SIDMY_bulge"))
    jobs = [] if "tune" in cache["tune"] else [("tune", th_mu, hyp_mu)]
    for fam in ("pure", "halo"):
        for rep in range(N_FAM[fam]):
            jobs += [("fit", f"{fam}{rep}_{a}", fam, rep, k, None) for a, k in models]
    for t, v in (("data_SIDMY_sigma1", {"sig": 1.0 * S23.CM2_PER_G}), ("data_SIDMY_sigma10", {"sig": 10.0 * S23.CM2_PER_G}),
                 ("data_SIDMY_sigma30", {"sig": 30.0 * S23.CM2_PER_G}), ("data_SIDMY_k4", {"k4": True})):
        jobs.append(("fit", t, "data", None, "SIDMY_bulge", v))
    jobs = [j for j in jobs if j[0] == "tune" or j[1] not in cache["fit"]]
    if not any(j[0] == "tune" for j in jobs) or True:
        jobs.sort(key=lambda j: 0 if j[0] == "tune" else 1)
    log(f"stage A: {len(jobs)} jobs")
    _pool_run(cache, jobs, ctx)
    tb = cache["tune"]["tune"]["tau_base"]
    for rep in range(N_FAM["syst"]):
        MOCKS[("syst", rep)] = make_syst(th_mu, hyp_mu, rep, tb)
    log(f"syst mocks built, tau_base {tb:.4f}")
    jobs = [("fit", f"syst{rep}_{a}", "syst", rep, k, None) for rep in range(N_FAM["syst"]) for a, k in models]
    jobs = [j for j in jobs if j[1] not in cache["fit"]]
    log(f"stage B: {len(jobs)} jobs")
    _pool_run(cache, jobs, ctx)
    # stage C: SIDMY at mu_2D's tau (Laplace) and gNFW nested sampling with reweighting
    r6json = json.load(open(IN6, encoding="utf-8"))
    hg6 = r6json["hyperparameters"]["gNFW_bulge"]
    jobs = [("lapmu", "data", "data", None, hyp_mu)]
    jobs += [("nest", "data", "data", None, i, hg6, hyp_mu, SEED + 50000 + i) for i in range(len(names))]
    for k, fam in enumerate(("pure", "syst", "halo")):
        for rep in range(N_FAM[fam]):
            hm = cache["fit"][f"{fam}{rep}_mu2D"]["hyp"]
            hg = cache["fit"][f"{fam}{rep}_gNFW"]["hyp"]
            jobs.append(("lapmu", f"{fam}{rep}", fam, rep, hm))
            jobs += [("nest", f"{fam}{rep}", fam, rep, i, hg, hm, SEED + 60000 + 1000 * (10 * k + rep) + i) for i in range(len(names))]
    jobs = [j for j in jobs if (j[1] not in cache["lapmu"] if j[0] == "lapmu" else f"{j[1]}|{names[j[4]]}" not in cache["nest"])]
    log(f"stage C: {len(jobs)} jobs")
    _pool_run(cache, jobs, ctx)
    syst_info = {}
    make_syst(th_mu, hyp_mu, 0, tb, syst_info)
    return analyse(cache, names, hyp_mu, c7, syst_info)


# ======================================================================= analysis
def analyse(cache, names, hyp_mu, c7, syst_info):
    err = S27.T18.read_errors()
    ext = S23.EXTREME
    subsets = {"all": names, "clean_53": [n for n in names if n not in ext and err[n]["inc"] < 80]}
    nes, fit, lmu = cache["nest"], cache["fit"], cache["lapmu"]
    r6json = json.load(open(IN6, encoding="utf-8"))
    c6 = json.load(open(IN6C, encoding="utf-8"))
    r7 = json.load(open(IN7, encoding="utf-8"))
    per6, per7 = r6json["per_galaxy"], r7["per_galaxy"]

    def deltas(tag, z_mu, y_own):
        g = {n: nes[f"{tag}|{n}"] for n in names}
        out = {}
        for s, sub in subsets.items():
            out[s] = {"gNFW_own": sum(g[n]["m2lnZ"] - z_mu[n] for n in sub), "gNFW_mu": sum(g[n]["m2lnZ_alt"] - z_mu[n] for n in sub),
                      "SIDMY_own": sum(y_own[n] - z_mu[n] for n in sub), "SIDMY_mu": sum(lmu[tag][n] - z_mu[n] for n in sub)}
        return out, min(v["ess_alt"] for v in g.values())

    obs, ess_data = deltas("data", {n: per6[n]["mu2D"] for n in names}, {n: c7["fits"]["SIDMY_data"]["per"][n]["m2lnZ"] for n in names})
    fams, taus, ess_min = {}, {}, {"data": r6(ess_data)}
    for fam, nrep in N_FAM.items():
        vals = []
        for rep in range(nrep):
            t = f"{fam}{rep}"
            d, e = deltas(t, fit[f"{t}_mu2D"]["per"], fit[f"{t}_SIDMY"]["per"])
            vals.append(d)
            ess_min[t] = r6(e)
            taus.setdefault(fam, []).append({a: fit[f"{t}_{a}"]["hyp"]["tau"] for a in ("mu2D", "gNFW", "SIDMY")})
        fams[fam] = vals
    stats = {}
    for fam, vals in fams.items():
        stats[fam] = {}
        for s in subsets:
            stats[fam][s] = {}
            for q in ("gNFW_own", "gNFW_mu", "SIDMY_own", "SIDMY_mu"):
                x = np.array([v[s][q] for v in vals])
                mu, sd = float(x.mean()), float(x.std(ddof=1))
                o = obs[s][q]
                stats[fam][s][q] = {"values": [r6(v) for v in x], "mean": r6(mu), "sd": r6(sd), "p5": r6(mu - 1.645 * sd),
                                    "p95": r6(mu + 1.645 * sd), "ci95": [r6(mu - 1.96 * sd), r6(mu + 1.96 * sd)],
                                    "obs": r6(o), "n_mocks_below_obs": int((x < o).sum())}
    tau_summary = {fam: {a: r6(float(np.mean([t[a] for t in v]))) for a in ("mu2D", "gNFW", "SIDMY")} for fam, v in taus.items()}
    # checks: reweighting against the direct calculation of round 6 (control E), 150 against 300 live points
    rw_tot = sum(nes[f"data|{n}"]["m2lnZ_alt"] for n in names)
    own_tot = sum(nes[f"data|{n}"]["m2lnZ"] for n in names)
    checks = {"data_gNFW_reweighted_total": r6(rw_tot), "data_gNFW_direct_round6_total": c6["gNFW_total_at_mu2D_tau"],
              "data_gNFW_nlive150_total": r6(own_tot), "data_gNFW_nlive300_round6_total": r6json["totals"]["gNFW"],
              "max_abs_reweighting_vs_direct_per_galaxy": r6(max(abs(nes[f"data|{n}"]["m2lnZ_alt"] - c6["per_galaxy"][n]) for n in names)),
              "ess_min": ess_min, "any_hit_maxcall": any(v["hit_maxcall"] for v in nes.values()), "n_nested": len(nes),
              "tune": cache["tune"]["tune"], "syst0_tau_recovered_by_mu2D": r6(fit["syst0_mu2D"]["hyp"]["tau"])}
    # k < 1 and sigma/m
    kk = {n: 4 * math.sqrt(per7[n]["SIDMY_F_t"]) for n in names}
    low = [n for n in names if kk[n] < 1]
    kaudit = {"n_k_below_1": len(low), "galaxies": low}
    for s, sub in subsets.items():
        tot = sum(per7[n]["SIDMY_own"] - per7[n]["mu2D"] for n in sub)
        part = sum(per7[n]["SIDMY_own"] - per7[n]["mu2D"] for n in sub if kk[n] < 1)
        kaudit[s] = {"delta_total": r6(tot), "delta_k_below_1": r6(part), "delta_others": r6(tot - part)}
    lap_std = c7["fits"]["SIDMY_data"]["m2lnZ"]
    mu_lap = {n: per6[n]["mu2D"] for n in names}
    kaudit["k4_fixed_laplace_total"] = r6(fit["data_SIDMY_k4"]["m2lnZ"])
    kaudit["standard_laplace_total"] = r6(lap_std)
    kaudit["k4_vs_mu2D"] = {s: r6(sum(fit["data_SIDMY_k4"]["per"][n] - mu_lap[n] for n in sub)) for s, sub in subsets.items()}
    grid = {"1": fit["data_SIDMY_sigma1"]["m2lnZ"], "3": lap_std, "10": fit["data_SIDMY_sigma10"]["m2lnZ"], "30": fit["data_SIDMY_sigma30"]["m2lnZ"]}
    sig_grid = {"laplace_total": {k: r6(v) for k, v in grid.items()}, "best_cm2_g": float(min(grid, key=grid.get))}
    # verdicts
    P, S_, H = stats["pure"], stats["syst"], stats["halo"]
    below5 = lambda st: st["obs"] < st["p5"]
    in95 = lambda st: st["ci95"][0] <= st["obs"] <= st["ci95"][1]
    above95 = lambda st: st["obs"] > st["p95"]
    verdicts = {
        "Z1_pure_mean_62_+170_+230": bool(170 <= P["all"]["gNFW_own"]["mean"] <= 230),
        "Z2_pure_tau_gNFW_at_least_mu2D": bool(tau_summary["pure"]["gNFW"] >= tau_summary["pure"]["mu2D"]),
        "Z3_syst_mean_62_above_+100": bool(S_["all"]["gNFW_own"]["mean"] > 100),
        "Z4_data_62_own_below_p5_syst": bool(below5(S_["all"]["gNFW_own"])),
        "Z5_data_53_mu_below_p5_syst": bool(below5(S_["clean_53"]["gNFW_mu"])),
        "Z6_halo_mean_62_-550_-150": bool(-550 <= H["all"]["gNFW_own"]["mean"] <= -150),
        "Z7_k_below_1_less_than_half": bool(abs(kaudit["all"]["delta_k_below_1"]) < 0.5 * abs(kaudit["all"]["delta_total"])
                                           if kaudit["all"]["delta_k_below_1"] < 0 else True),
        "Z8_best_sigma_at_least_10": bool(sig_grid["best_cm2_g"] >= 10),
    }
    gem = {"GA_pure_mean_62_+165_+225": bool(165 <= P["all"]["gNFW_own"]["mean"] <= 225),
           "GB_pure_each_62_+135_+255": bool(all(135 <= v <= 255 for v in P["all"]["gNFW_own"]["values"])),
           "GC_pure_mean_53_+135_+195": bool(135 <= P["clean_53"]["gNFW_own"]["mean"] <= 195),
           "GD_halo_mean_62_-750_-300": bool(-750 <= H["all"]["gNFW_own"]["mean"] <= -300),
           "GE_syst_mean_62_-140_+150": bool(-140 <= S_["all"]["gNFW_own"]["mean"] <= 150),
           "GF_syst_mean_53_mu_-65_+155": bool(-65 <= S_["clean_53"]["gNFW_mu"]["mean"] <= 155)}
    both = ("gNFW", "SIDMY")
    strong = all(below5(S_[s][f"{m}_{t}"]) and in95(H[s][f"{m}_{t}"]) for s in subsets for m in both for t in ("own", "mu"))
    mod62 = all(below5(S_["all"][f"{m}_{t}"]) for m in both for t in ("own", "mu"))
    mod53 = all(in95(S_["clean_53"][f"{m}_mu"]) or not in95(H["clean_53"][f"{m}_mu"]) for m in both)
    hyb = all(in95(S_[s][f"{m}_mu"]) and above95(H[s][f"{m}_mu"]) for s in subsets for m in both)
    gem["rule"] = ("particles 76 -> 81, hybrid 16 -> 11" if strong else "particles 76 -> 78, hybrid 16 -> 14" if mod62 and mod53
                   else "particles 76 -> 73, hybrid 16 -> 19" if hyb else "no change (76 / 16)")
    mine_p = all(below5(S_[s][f"gNFW_{t}"]) for s in subsets for t in ("own", "mu"))
    mine_h = in95(S_["clean_53"]["gNFW_mu"]) and above95(H["clean_53"]["gNFW_mu"])
    mine = ("particle 74 -> 78, hybrid 16 -> 12" if mine_p else "hybrid 16 -> 19, particle 74 -> 71" if mine_h else "no change (74 / 16)")
    return {"n_galaxies": len(names), "subset_sizes": {k: len(v) for k, v in subsets.items()}, "n_mocks": N_FAM, "nlive": NLIVE,
            "observed": {s: {q: r6(v) for q, v in d.items()} for s, d in obs.items()}, "calibration": stats,
            "tau_mean_per_family": tau_summary, "checks": checks, "k_audit": kaudit, "sigma_over_m_grid": sig_grid,
            "syst_mock0_draws": {n: {k: r6(v) for k, v in d.items()} for n, d in syst_info.items()},
            "verdicts": verdicts, "gemini": gem, "update_mine": mine}


def main():
    out = run()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False, default=S27._jsonable)
    print(json.dumps({k: out[k] for k in ("observed", "tau_mean_per_family", "checks", "k_audit", "sigma_over_m_grid", "verdicts",
                                          "gemini", "update_mine")}, indent=1, default=S27._jsonable))
    log(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
