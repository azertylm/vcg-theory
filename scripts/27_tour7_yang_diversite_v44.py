#!/usr/bin/env python3
"""
27_tour7_yang_diversite_v44.py
------------------------------
Note V57, round 7. Protocol and predictions Y1-Y9 committed before this script was written
(docs/NOTE_V57_TOUR_07_SIDM_YANG_DIVERSITE.md, section 14, commit ecdeb19).

AI-assisted calculations, not peer-reviewed. Do not use python -I.

Frame of rounds 4 to 6 (scripts 22, 23 and 25, imported): 62 galaxies, rule M1, separate bulge, correlated
residuals k = 2 R_d, sigma and tau per model by maximum likelihood (3 alternating passes); haloes by nested
sampling (settings of round 3); mu_2D by Laplace (a0 = 1.219e-10 m/s^2, round 5).

  A. tau control asked by Gemini: DC14 and DC14 with X free at the (sigma, tau) of mu_2D.
  B. SIDM halo of Yang (2024), "Contracted beta4" (values in data/literature/paris_v44.yaml, block round7):
     initial NFW (M200, c200, NFW priors); stars as a Hernquist sphere (M_H = M*, r_H = r_1/2 / (1 + sqrt 2));
     form factor F_t (Eqs. 8 and 10 of arXiv:2405.03787); t_c0 (Eq. 5, C = 0.9, sigma/m = 3 cm^2/g);
     age t_L(z_f) (Eqs. 3.1 and 3.2 of arXiv:2305.16176, M_vir = M200); tau = age / (F_t t_c0), frozen at 1.1;
     rho = rho_s / {[(r^k + r_c^k)^(1/k) / r_s] (1 + r/r_s)^2}, rho_s = rho_s0 g_rho, r_s = r_s0 g_r,
     r_c = r_s0 g_c F_t^2, k = 4 F_t^(1/2). Evidence at its own (sigma, tau) and at that of mu_2D.
  C. Diversity: posterior median of gamma (gNFW rerun with the seeds and (sigma, tau) of round 6), Spearman
     correlation with SBdisk (SPARC table 1), partial correlation at fixed V_max, bootstrap over galaxies.
  D. mu_2D mock (Gemini): mu_2D at its maximum for each galaxy plus Gaussian noise of the same covariance;
     the data procedure redone on the mocks (gNFW sigma and tau by maximum likelihood, nested sampling);
     two noise realisations, the first decides. Added (not pre-registered): mu_2D itself refitted on the
     mocks, to see how far gNFW beats mu_2D on data that mu_2D generated.

Usage: python scripts/27_tour7_yang_diversite_v44.py   (about 1 h on 2 cores; writes results/tour7_yang_diversite_v44.json)
A cache outside the repository (../tour7_cache_v44.json) lets an interrupted run resume.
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
import yaml
from scipy.stats import norm, spearmanr

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour7_yang_diversite_v44.json")
CACHE = os.path.join(os.path.dirname(BASE), "tour7_cache_v44.json")
IN5 = os.path.join(BASE, "results", "tour5_sidm_cein_v44.json")
IN5S = os.path.join(BASE, "results", "tour5_sidm_importance_v44.json")
IN6 = os.path.join(BASE, "results", "tour6_gnfw_dc14libre_v44.json")
IN6C = os.path.join(BASE, "results", "tour6_controle_tau_v44.json")
sys.path.insert(0, os.path.join(BASE, "scripts"))
warnings.filterwarnings("ignore")


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


S25 = _module("s25_tour6", "25_tour6_gnfw_dc14libre_v44.py")
S23, T22, T18, T19, E11, H16 = S25.S23, S25.T22, S25.T18, S25.T19, S25.E11, S25.H16
DC, DMV, PRI, R4 = T22.DC, T22.DMV, T22.PRI, T22.R4
SEED = PRI["seed"]
N_BOOT = PRI["n_boot"]
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as _f:
    R7 = yaml.safe_load(_f)["round7"]
r6 = T22.r6
T0 = time.time()
SQ2 = 1.0 + math.sqrt(2.0)
RHALF_RD = R4["corenfw_rhalf_over_rd"]                       # exponential disk: r_1/2 = 1.678 R_d
YANG = {"sig": R7["yang_sigma_over_m_cm2_g"] * S23.CM2_PER_G, "C": R7["yang_C"]}


def log(msg):
    print(f"[{time.time() - T0:7.1f} s] {msg}", flush=True)


# ======================================================================= Yang (2024), Contracted beta4
def _gpoly(t, coefs, powers):
    return sum(c * t ** p for c, p in zip(coefs, powers))


def _glog(t, a):
    eps = R7["yang_log_eps"]
    return (1.0 - a) * math.log(t + eps) / math.log(eps)


def g_rho(t):
    return _gpoly(t, R7["yang_g_rho"], R7["yang_g_rho_powers"]) + _glog(t, R7["yang_g_rho"][0])


def g_r(t):
    return _gpoly(t, R7["yang_g_r"], R7["yang_g_r_powers"]) + _glog(t, R7["yang_g_r"][0])


def g_c(t):
    return _gpoly(t, R7["yang_g_c"], R7["yang_g_c_powers"])


def age_gyr(lm):
    x = lm - math.log10(R7["yang_zf_mass_ref"])
    c0, c1, c2 = R7["yang_zf"]
    zf = c0 + c1 * x + c2 * x * x
    t0, a, b, c = R7["yang_tL"]
    return t0 - a * math.log(b / (1 + zf) ** 1.5 + math.sqrt(1 + c / (1 + zf) ** 3))


def form_factor(rho_hat, r_hat):
    al, ga = R7["yang_alpha"], R7["yang_gamma"]
    a2, a3 = al * rho_hat * r_hat ** 2 / 2, al * rho_hat * r_hat ** 3 / 2
    reff = (1 + a3) / (1 + a2)
    return 1.0 / (1.0 / reff + ga * rho_hat * r_hat ** 3 / (reff * (reff + r_hat) ** 2)) / math.sqrt(1 + a2)


def yang_state(lm, lc, mh, rh):
    m, c = 10 ** lm, 10 ** lc
    r200 = (3 * m / (4 * math.pi * 200 * H16.RHO_C)) ** (1 / 3)
    rs0 = r200 / c
    rhos0 = m / (4 * math.pi * rs0 ** 3 * (math.log1p(c) - c / (1 + c)))
    tc0 = (150 / YANG["C"]) / (YANG["sig"] * rhos0) / math.sqrt(4 * math.pi * H16.G_KPC * rhos0 * rs0 ** 2) * T22.GYR_PER_KPC_KMS
    ft = form_factor(mh / (2 * math.pi * rh ** 3) / rhos0, rh / rs0) if mh > 0 else 1.0
    tau_raw = age_gyr(lm) / (ft * tc0)
    tau = min(tau_raw, R7["yang_tau_freeze"])
    return {"rhos": rhos0 * g_rho(tau), "rs": rs0 * g_r(tau), "rc": rs0 * g_c(tau) * ft ** 2, "k": 4 * math.sqrt(ft),
            "tau": tau, "tau_raw": tau_raw, "ft": ft, "rs0": rs0}


def yang_rho(r, st):
    k = st["k"]
    return st["rhos"] / (((r ** k + st["rc"] ** k) ** (1 / k) / st["rs"]) * (1 + r / st["rs"]) ** 2)


_LG = np.linspace(math.log(1e-5), 0.0, 600)


def v2_yang(rr, lm, lc, mh, rh):
    st = yang_state(lm, lc, mh, rh)
    rr = np.asarray(rr)
    g = float(rr.max()) * 1.0001 * np.exp(_LG)
    rho = yang_rho(g, st)
    f = 4 * np.pi * g ** 3 * rho
    cum = np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(_LG))]) + 4 / 3 * np.pi * g[0] ** 3 * rho[0]
    return H16.G_KPC * np.interp(np.log(rr), np.log(g), cum) / rr


def log_slope(rho_fun, r, eps=1e-3):
    return -(math.log(rho_fun(r * (1 + eps))) - math.log(rho_fun(r * (1 - eps)))) / (math.log(1 + eps) - math.log(1 - eps))


# ======================================================================= galaxies, round 7
T22.SPECS.update({"SIDMY_bulge": dict(kind="halo", profile="SIDMY", bulge=True)})
SPECS = T22.SPECS


class Galaxy7(S25.Galaxy6):
    def __init__(self, g, err):
        super().__init__(g, err)
        mb = self.r * self.vb ** 2
        self.rb_half = 0.0
        if self.bulge and mb.max() > 0:
            half = 0.5 * mb.max()
            i = int(np.argmax(mb >= half))
            self.rb_half = float(self.r[0]) if i == 0 else float(np.interp(half, [mb[i - 1], mb[i]], [self.r[i - 1], self.r[i]]))

    def hernquist(self, th, spec):
        yd, yb = self.ups(th, spec)
        fd = th[1]
        md, mb = yd * self.ld * 1e9 * fd ** 2, yb * self.lb * 1e9 * fd ** 2
        rhalf = (md * RHALF_RD * self.rd + mb * self.rb_half) / (md + mb) * fd
        return md + mb, rhalf / SQ2

    def gmod(self, th, spec, a0):
        if spec["kind"] == "halo" and spec["profile"] == "SIDMY":
            names = self.layout(spec)
            gb = self.gbar4(th, spec)
            lm, lc = th[names.index("lm")], th[names.index("lc")]
            rr = self.r * th[1]
            mh, rh = self.hernquist(th, spec)
            return gb + v2_yang(rr, lm, lc, mh, rh) * 1e6 / (rr * E11.KPC)
        return super().gmod(th, spec, a0)

    def prior4(self, th, spec):
        if spec["kind"] == "halo" and spec["profile"] == "SIDMY":
            return T22.Galaxy4.prior4(self, th, dict(spec, profile="NFW"))
        return super().prior4(th, spec)

    def starts4(self, spec):
        if spec["kind"] == "halo" and spec["profile"] == "SIDMY":
            return T22.Galaxy4.starts4(self, dict(spec, profile="NFW"))
        return super().starts4(spec)


def galaxies():
    err = T18.read_errors()
    return [Galaxy7(g, err[g["name"]]) for g in E11.sparc_control()]


def read_table1():
    out, started = {}, 0
    for line in open(os.path.join(E11.SPARC, "SPARC_Lelli2016c.mrt"), encoding="utf-8"):
        if line.startswith("---"):
            started += 1
            continue
        c = line.split()
        if started >= 4 and len(c) >= 19:
            out[c[0]] = dict(SBeff=float(c[10]), SBdisk=float(c[12]), Vflat=float(c[15]))
    return out


# ======================================================================= nested sampling (settings of round 3)
def wquant(x, w, q):
    i = np.argsort(x)
    cw = np.cumsum(w[i])
    cw /= cw[-1]
    return float(np.interp(q, cw, x[i]))


def nested7(gx, key, hyp, seed):
    """Same prior transform and dynesty call as S25.nested6 (round 6), plus SIDMY and posterior quantiles."""
    import dynesty
    if S25._TAB is None:
        S25._TAB = S25._tables()
    grid, lm2t, lmvt, smt = S25._TAB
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
        centre = lm2t if prof in ("gNFW", "SIDMY") else lmvt
        th[i_m] = T19.trunc_ppf(u[i_m], float(np.interp(lms, grid, centre)), float(np.interp(lms, grid, smt)), *bnd[i_m])
        if prof == "gNFW":
            th[-1] = S25.G_LO + (S25.G_HI - S25.G_LO) * u[-1]
            c0 = math.log10(H16.c200(th[i_m]))
        elif prof == "SIDMY":
            c0 = math.log10(H16.c200(th[i_m]))
        elif prof == "DC14free":
            th[-1] = S25.X_LO + (S25.X_HI - S25.X_LO) * u[-1]
            c0 = math.log10(T18.cvir_dmo(th[i_m]) * S25.conc_factor(th[-1]))
        else:
            c0 = math.log10(T18.cvir_dmo(th[i_m]) * S25.conc_factor(lms - th[i_m]))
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
    out = {"m2lnZ": -2 * (float(r.logz[-1]) + lnmass), "err": 2 * float(r.logzerr[-1]),
           "hit_maxcall": bool(np.sum(r.ncall) >= 4_000_000), "ncall": int(np.sum(r.ncall))}
    if prof in ("gNFW", "DC14free"):
        x = r.samples[:, -1]
        out.update({"extra_mean": float(np.sum(wt * x)), "extra_median": wquant(x, wt, 0.5),
                    "extra_q16": wquant(x, wt, 0.16), "extra_q84": wquant(x, wt, 0.84)})
    return out


# ======================================================================= mu_2D mocks
MOCKS = {}


def make_mocks(gals, theta_mu, hyp_mu, rep):
    spec = SPECS["mu2D_full"]
    out = []
    for i, gx in enumerate(gals):
        th = np.array(theta_mu[gx.name])
        lg = np.log10(gx.gmod(th, spec, hyp_mu["a0"]))
        low = T22.chol(gx, hyp_mu["sig"], hyp_mu["tau"])[0]
        rng = np.random.default_rng(SEED + 15000 + 1000 * rep + i)
        lg_obs = lg + low @ rng.standard_normal(len(lg))
        v2 = 10 ** lg_obs * gx.r * E11.KPC / 1e6 * (math.sin(math.radians(th[2])) / math.sin(math.radians(gx.inc))) ** 2 * th[1]
        m = copy.copy(gx)
        m.v = np.sqrt(v2)
        m._su, m._ssign, m._scache = None, 0.0, None
        out.append(m)
    return out


# ======================================================================= jobs (fork context)
DATA = None


def _fit_job(args):
    tag, key, rep = args
    t = time.time()
    T22.GALS = DATA if rep is None else MOCKS[rep]
    r = T22.run_spec(key, None)
    log(f"fit {tag}: Laplace -2lnZ {r['m2lnZ']:.1f}, tau {r['hyp']['tau']:.4f} ({time.time() - t:.0f} s)")
    return tag, r


def _map_job(args):
    tag, key, hyp, variant = args
    t = time.time()
    saved = dict(YANG)
    YANG.update(variant or {})
    out = {}
    try:
        for gx in DATA:
            th, f = T22.fit(gx, SPECS[key], hyp.get("a0"), T22.chol(gx, hyp["sig"], hyp["tau"]))
            out[gx.name] = {"m2lnP": float(f(th)), "theta": [float(x) for x in th]}
    finally:
        YANG.clear()
        YANG.update(saved)
    log(f"MAP {tag}: sum -2lnP {sum(v['m2lnP'] for v in out.values()):.1f} ({time.time() - t:.0f} s)")
    return tag, out


def _nested_job(args):
    tag, rep, i, key, hyp, seed = args
    gx = DATA[i] if rep is None else MOCKS[rep][i]
    t = time.time()
    r = nested7(gx, key, hyp, seed)
    r["seconds"] = round(time.time() - t, 1)
    log(f"nested {tag} {gx.name}: {r['m2lnZ']:.1f} ({r['seconds']} s)")
    return tag, gx.name, r


def _jsonable(o):
    if hasattr(o, "item"):
        return o.item()
    if isinstance(o, np.ndarray):
        return o.tolist()
    raise TypeError(type(o))


def _save(cache):
    tmp = CACHE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(cache, f, default=_jsonable)
    os.replace(tmp, CACHE)


def run():
    global DATA
    from multiprocessing import get_context
    with open(IN5, encoding="utf-8") as f:
        prev = json.load(f)
    with open(IN6, encoding="utf-8") as f:
        r6json = json.load(f)
    cache = {"fits": {}, "maps": {}, "nested": {}}
    if os.path.exists(CACHE):
        with open(CACHE, encoding="utf-8") as f:
            cache = json.load(f)
        log(f"cache: {len(cache['fits'])} fits, {len(cache['maps'])} MAP sets, {len(cache['nested'])} nested runs")
    DATA = galaxies()
    T22.GALS = DATA
    names = [gx.name for gx in DATA]
    m = prev["models"]["mu2D_full"]
    hyp_mu = {"sig": m["sigma"], "tau": m["tau"], "a0": m["a0"]}
    # mu_2D at its maximum (truth of the mocks); Laplace reference of round 6 kept as is
    if "mu2D_truth" not in cache["maps"]:
        out = {}
        for gx in DATA:
            th, f = T22.fit(gx, SPECS["mu2D_full"], hyp_mu["a0"], T22.chol(gx, hyp_mu["sig"], hyp_mu["tau"]))
            out[gx.name] = {"m2lnP": float(f(th)), "theta": [float(x) for x in th]}
        cache["maps"]["mu2D_truth"] = out
        _save(cache)
    theta_mu = {n: v["theta"] for n, v in cache["maps"]["mu2D_truth"].items()}
    for rep in (0, 1):
        MOCKS[rep] = make_mocks(DATA, theta_mu, hyp_mu, rep)
    log("mocks built")
    ctx = get_context("fork")
    # stage 1: hyperparameters (SIDMY on the data; gNFW and mu_2D on each mock); cEin and DC14 at their maximum
    h5 = {k: {"sig": prev["models"][k]["sigma"], "tau": prev["models"][k]["tau"], "a0": None} for k in ("cEin_bulge",)}
    fit_jobs = [(t, k, rep) for t, k, rep in (("SIDMY_data", "SIDMY_bulge", None), ("gNFW_mock0", "gNFW_bulge", 0),
                                              ("gNFW_mock1", "gNFW_bulge", 1), ("mu2D_mock0", "mu2D_full", 0),
                                              ("mu2D_mock1", "mu2D_full", 1)) if t not in cache["fits"]]
    map_jobs = [(t, k, h, None) for t, k, h in (("cEin_map", "cEin_bulge", h5["cEin_bulge"]),) if t not in cache["maps"]]
    if fit_jobs or map_jobs:
        with ctx.Pool(2) as pool:
            for res in pool.imap_unordered(_dispatch, [("fit", a) for a in fit_jobs] + [("map", a) for a in map_jobs]):
                kind, (tag, r) = res
                if kind == "fit":
                    r = {"hyp": r["hyp"], "m2lnZ": r["m2lnZ"], "n_hessian_pd": r["n_hessian_pd"], "n_at_bound": r["n_at_bound"],
                         "per": {n: {"m2lnZ": v["m2lnZ"], "m2lnP": v["m2lnP"], "theta": v["theta"]} for n, v in r["_per"].items()},
                         **({"a0_occam_m2lnZ": r["a0_occam_m2lnZ"]} if "a0_occam_m2lnZ" in r else {})}
                    cache["fits"][tag] = r
                else:
                    cache["maps"][tag] = r
                _save(cache)
    log("stage 1 done")
    hyp = {"gNFW_r6": {"sig": r6json["hyperparameters"]["gNFW_bulge"]["sig"], "tau": r6json["hyperparameters"]["gNFW_bulge"]["tau"]},
           "mu2D": hyp_mu, "SIDMY": cache["fits"]["SIDMY_data"]["hyp"],
           "gNFW_mock0": cache["fits"]["gNFW_mock0"]["hyp"], "gNFW_mock1": cache["fits"]["gNFW_mock1"]["hyp"]}
    # stage 2: nested sampling, plus MAP sensitivity of SIDMY
    jobs = []
    for i in range(len(names)):
        jobs += [("gNFW_rerun", None, i, "gNFW_bulge", hyp["gNFW_r6"], SEED + 11000 + 3 * i),
                 ("DC14_muTau", None, i, "DC14_bulge", hyp["mu2D"], SEED + 17000 + 2 * i),
                 ("DC14free_muTau", None, i, "DC14free_bulge", hyp["mu2D"], SEED + 17001 + 2 * i),
                 ("SIDMY_own", None, i, "SIDMY_bulge", hyp["SIDMY"], SEED + 18000 + 2 * i),
                 ("SIDMY_muTau", None, i, "SIDMY_bulge", hyp["mu2D"], SEED + 18001 + 2 * i),
                 ("gNFW_mock0", 0, i, "gNFW_bulge", hyp["gNFW_mock0"], SEED + 19000 + i),
                 ("gNFW_mock1", 1, i, "gNFW_bulge", hyp["gNFW_mock1"], SEED + 20000 + i)]
    todo = [j for j in jobs if f"{j[0]}|{names[j[2]]}" not in cache["nested"]]
    sens = [(t, "SIDMY_bulge", hyp["SIDMY"], v) for t, v in
            (("SIDMY_sigma1", {"sig": 1.0 * S23.CM2_PER_G}), ("SIDMY_sigma10", {"sig": 10.0 * S23.CM2_PER_G}),
             ("SIDMY_C075", {"C": R7["yang_C_2023"]})) if t not in cache["maps"]]
    log(f"stage 2: {len(todo)} nested runs and {len(sens)} MAP sets to do")
    if todo or sens:
        with ctx.Pool(2) as pool:
            n_done = 0
            for res in pool.imap_unordered(_dispatch, [("map", a) for a in sens] + [("nested", a) for a in todo]):
                kind, payload = res
                if kind == "map":
                    cache["maps"][payload[0]] = payload[1]
                else:
                    tag, name, r = payload
                    cache["nested"][f"{tag}|{name}"] = r
                n_done += 1
                if n_done % 10 == 0:
                    _save(cache)
        _save(cache)
    log("stage 2 done")
    return analyse(cache, hyp, names, prev, r6json)


def _dispatch(job):
    kind, args = job
    if kind == "fit":
        return "fit", _fit_job(args)
    if kind == "map":
        return "map", _map_job(args)
    return "nested", _nested_job(args)


# ======================================================================= analysis
def spear(a, b):
    return float(spearmanr(a, b)[0])


def partial(a, b, c):
    rab, rac, rbc = spear(a, b), spear(a, c), spear(b, c)
    return (rab - rac * rbc) / math.sqrt((1 - rac ** 2) * (1 - rbc ** 2))


def analyse(cache, hyp, names, prev, r6json):
    err = T18.read_errors()
    tab = read_table1()
    inc = {n: err[n]["inc"] for n in names}
    ext = S23.EXTREME
    subsets = {"all": names, "clean_53": [n for n in names if n not in ext and inc[n] < 80]}
    nes = cache["nested"]
    get = lambda tag: {n: nes[f"{tag}|{n}"]["m2lnZ"] for n in names}
    per6 = r6json["per_galaxy"]
    with open(IN6C, encoding="utf-8") as f:
        c6 = json.load(f)
    with open(IN5S, encoding="utf-8") as f:
        s5 = json.load(f)["per_galaxy"]
    z = {"mu2D": {n: per6[n]["mu2D"] for n in names}, "DC14_muTau": get("DC14_muTau"), "DC14free_muTau": get("DC14free_muTau"),
         "SIDMY_own": get("SIDMY_own"), "SIDMY_muTau": get("SIDMY_muTau"), "gNFW_muTau": c6["per_galaxy"],
         "DC14_own": {n: per6[n]["DC14"] for n in names}, "DC14free_own": {n: per6[n]["DC14free"] for n in names},
         "gNFW_own": {n: per6[n]["gNFW"] for n in names}, "SIDM_Ren_zero_weight": {n: s5[n]["SIDM"]["importance"] for n in names},
         "SIDM_Ren_renormalised": {n: per6[n]["SIDM_renormalised"] for n in names}}
    pairs = {"DC14_muTau_vs_mu2D": ("DC14_muTau", "mu2D"), "DC14free_muTau_vs_mu2D": ("DC14free_muTau", "mu2D"),
             "DC14free_muTau_vs_DC14_muTau": ("DC14free_muTau", "DC14_muTau"), "SIDMY_own_vs_mu2D": ("SIDMY_own", "mu2D"),
             "SIDMY_muTau_vs_mu2D": ("SIDMY_muTau", "mu2D"), "gNFW_muTau_vs_mu2D": ("gNFW_muTau", "mu2D"),
             "DC14_own_vs_mu2D": ("DC14_own", "mu2D"), "DC14free_own_vs_mu2D": ("DC14free_own", "mu2D"),
             "SIDMY_own_vs_SIDM_Ren_zero_weight": ("SIDMY_own", "SIDM_Ren_zero_weight"),
             "SIDMY_own_vs_SIDM_Ren_renormalised": ("SIDMY_own", "SIDM_Ren_renormalised"),
             "SIDMY_own_vs_DC14_own": ("SIDMY_own", "DC14_own")}
    comp = {s: {p: S23.summary(np.array([z[a][n] - z[b][n] for n in sub])) for p, (a, b) in pairs.items()}
            for s, sub in subsets.items()}
    # reproducibility of round 6 (gNFW rerun with the same seeds and hyperparameters)
    rerun = {n: nes[f"gNFW_rerun|{n}"] for n in names}
    repro = {"max_abs_difference": r6(max(abs(rerun[n]["m2lnZ"] - per6[n]["gNFW"]) for n in names)),
             "max_abs_difference_gamma_mean": r6(max(abs(rerun[n]["extra_mean"] - per6[n]["gNFW_gamma_mean"]) for n in names))}
    # added control (not pre-registered): gNFW against mu_2D on the mocks, each with its own hyperparameters
    mockcomp = {}
    for rep in (0, 1):
        zg = {n: nes[f"gNFW_mock{rep}|{n}"]["m2lnZ"] for n in names}
        zm = {n: cache["fits"][f"mu2D_mock{rep}"]["per"][n]["m2lnZ"] for n in names}
        mockcomp[f"mock{rep}"] = {s: S23.summary(np.array([zg[n] - zm[n] for n in sub])) for s, sub in subsets.items()}
        mockcomp[f"mock{rep}"]["hyp_gNFW"] = {k: r6(v) for k, v in hyp[f"gNFW_mock{rep}"].items() if v is not None}
        mockcomp[f"mock{rep}"]["hyp_mu2D"] = {k: r6(v) for k, v in cache["fits"][f"mu2D_mock{rep}"]["hyp"].items() if v is not None}
    # diversity
    gam = {n: rerun[n]["extra_median"] for n in names}
    gmock = {rep: {n: nes[f"gNFW_mock{rep}|{n}"]["extra_median"] for n in names} for rep in (0, 1)}
    gx_by = {gx.name: gx for gx in DATA}
    sb = {n: tab[n]["SBdisk"] for n in names}
    vmax = {n: float(np.max(gx_by[n].v)) for n in names}
    mstar = {n: (0.5 * gx_by[n].ld + 0.7 * gx_by[n].lb) * 1e9 for n in names}
    xfree = {n: per6[n]["DC14free_X_mean"] for n in names}
    # predicted slopes at 0.5 R_d, at the maximum: SIDMY (own hyperparameters) and core-Einasto (round 5 hyperparameters)
    sy, ce, ydiag = {}, {}, {}
    for n in names:
        gx = gx_by[n]
        th = np.array(cache["fits"]["SIDMY_data"]["per"][n]["theta"])
        lay = gx.layout(SPECS["SIDMY_bulge"])
        mh, rh = gx.hernquist(th, SPECS["SIDMY_bulge"])
        st = yang_state(th[lay.index("lm")], th[lay.index("lc")], mh, rh)
        r05 = 0.5 * gx.rd * th[1]
        sy[n] = log_slope(lambda r: yang_rho(r, st), r05)
        ydiag[n] = {"tau": st["tau"], "tau_raw": st["tau_raw"], "F_t": st["ft"], "k": st["k"], "rc_over_Rd": st["rc"] / (gx.rd * th[1])}
        thc = np.array(cache["maps"]["cEin_map"][n]["theta"])
        layc = gx.layout(SPECS["cEin_bulge"])
        _, _, rc, rts, _ = S23.cein_shape(thc[layc.index("lm")], thc[layc.index("lc")], gx.mstar4(thc, SPECS["cEin_bulge"]))
        rr = 0.5 * gx.rd * thc[1]
        ce[n] = 2 * (rr / rts) * ((rr + rc) / rts) ** (S23.CE["alpha_eps"] - 1)
    rng = np.random.default_rng(SEED + 707)
    idx = {s: rng.integers(0, len(sub), (N_BOOT, len(sub))) for s, sub in subsets.items()}

    def stat(fun, *dicts, s="all"):
        sub = subsets[s]
        arr = [np.array([d[n] for n in sub]) for d in dicts]
        val = fun(*arr)
        boot = np.array([fun(*(a[i] for a in arr)) for i in idx[s]])
        return {"value": r6(val), "boot_95": [r6(np.percentile(boot, 2.5)), r6(np.percentile(boot, 97.5))], "n_gal": len(sub)}

    diff = lambda a, b, c: spear(a, c) - spear(b, c)
    div = {}
    for s in subsets:
        d = {"rho_gamma_SBdisk": stat(spear, gam, sb, s=s), "partial_gamma_SBdisk_given_Vmax": stat(partial, gam, sb, vmax, s=s)}
        for rep in (0, 1):
            d[f"mock{rep}_rho_gamma_SBdisk"] = stat(spear, gmock[rep], sb, s=s)
            d[f"mock{rep}_partial_given_Vmax"] = stat(partial, gmock[rep], sb, vmax, s=s)
            d[f"data_minus_mock{rep}"] = stat(diff, gam, gmock[rep], sb, s=s)
        div[s] = d
    sub = subsets["all"]
    desc = {"rho_gamma_Mstar": stat(spear, gam, mstar), "rho_gamma_Vmax": stat(spear, gam, vmax),
            "rho_gamma_SBeff": stat(spear, gam, {n: tab[n]["SBeff"] for n in names}),
            "rho_Xfree_mean_r6_SBdisk": stat(spear, xfree, sb), "rho_slope_SIDMY_SBdisk": stat(spear, sy, sb),
            "rho_slope_cEin_SBdisk": stat(spear, ce, sb), "rho_gamma_data_gamma_mock0": stat(spear, gam, gmock[0]),
            "gamma_median_data": r6(float(np.median([gam[n] for n in sub]))),
            "gamma_median_mock0": r6(float(np.median([gmock[0][n] for n in sub]))),
            "gamma_median_mock1": r6(float(np.median([gmock[1][n] for n in sub]))),
            "n_gamma_below_0.5_data": int(sum(gam[n] < 0.5 for n in sub)),
            "n_gamma_below_0.5_mock0": int(sum(gmock[0][n] < 0.5 for n in sub)),
            "slope_SIDMY_median": r6(float(np.median(list(sy.values())))), "slope_cEin_median": r6(float(np.median(list(ce.values()))))}
    yd = {"tau_median": r6(float(np.median([v["tau"] for v in ydiag.values()]))),
          "n_frozen": int(sum(v["tau_raw"] >= R7["yang_tau_freeze"] for v in ydiag.values())),
          "F_t_median": r6(float(np.median([v["F_t"] for v in ydiag.values()]))), "F_t_min": r6(min(v["F_t"] for v in ydiag.values())),
          "k_min": r6(min(v["k"] for v in ydiag.values())), "n_k_below_1": int(sum(v["k"] < 1 for v in ydiag.values())),
          "rc_over_Rd_median": r6(float(np.median([v["rc_over_Rd"] for v in ydiag.values()])))}
    base = sum(v["m2lnP"] for v in cache["fits"]["SIDMY_data"]["per"].values())
    sens = {t: r6(sum(v["m2lnP"] for v in cache["maps"][t].values()) - base) for t in ("SIDMY_sigma1", "SIDMY_sigma10", "SIDMY_C075")}
    totals = {k: r6(sum(v[n] for n in names)) for k, v in z.items()}
    checks = {"any_hit_maxcall": any(v["hit_maxcall"] for v in nes.values()), "max_nested_err": r6(max(v["err"] for v in nes.values())),
              "n_nested": len(nes), "gNFW_rerun_reproduces_round6": repro,
              "SIDMY_laplace_total": r6(cache["fits"]["SIDMY_data"]["m2lnZ"]),
              "SIDMY_n_hessian_pd": cache["fits"]["SIDMY_data"]["n_hessian_pd"]}
    C53, C62 = comp["clean_53"], comp["all"]
    inside = lambda c: c["boot_95"][0] <= 0 <= c["boot_95"][1]
    below = lambda c: c["boot_95"][1] < 0
    D62 = div["all"]
    compat = inside(D62["data_minus_mock0"])
    rho = D62["rho_gamma_SBdisk"]["value"]
    verdicts = {
        "Y1_dc14_53_muTau_ci_below_0": bool(below(C53["DC14_muTau_vs_mu2D"])),
        "Y2_dc14free_53_muTau_at_least_as_good": bool(C53["DC14free_muTau_vs_mu2D"]["delta"] <= C53["DC14_muTau_vs_mu2D"]["delta"]),
        "Y3_dc14_and_dc14free_62_muTau_ci_below_0": bool(below(C62["DC14_muTau_vs_mu2D"]) and below(C62["DC14free_muTau_vs_mu2D"])),
        "Y4_sidmy_62_own_ci_contains_0": bool(inside(C62["SIDMY_own_vs_mu2D"])),
        "Y5_sidmy_53_muTau_ci_contains_0": bool(inside(C53["SIDMY_muTau_vs_mu2D"])),
        "Y6_rho_62_between_-0.30_+0.20": bool(-0.30 <= rho <= 0.20),
        "Y7_mock_reproduces_correlation": bool(compat),
        "Y8_mock_rho_negative": bool(D62["mock0_rho_gamma_SBdisk"]["value"] < 0),
        "Y9_mock_gamma_median_lower_by_0.1": bool(desc["gamma_median_mock0"] <= desc["gamma_median_data"] - 0.1),
    }
    gem = {"G1_rho_62_+0.22_+0.68": bool(0.22 <= rho <= 0.68),
           "G2_partial_62_+0.05_+0.55": bool(0.05 <= D62["partial_gamma_SBdisk_given_Vmax"]["value"] <= 0.55),
           "G3_sidmy_62_own_-460_+10": bool(-460 <= C62["SIDMY_own_vs_mu2D"]["delta"] <= 10),
           "G4_sidmy_62_muTau_-390_+40": bool(-390 <= C62["SIDMY_muTau_vs_mu2D"]["delta"] <= 40),
           "G5_sidmy_53_muTau_-130_+80": bool(-130 <= C53["SIDMY_muTau_vs_mu2D"]["delta"] <= 80)}
    sidm_wins = all(below(c[p]) for c in (C62, C53) for p in ("SIDMY_own_vs_mu2D", "SIDMY_muTau_vs_mu2D"))
    if sidm_wins:
        gem["rule"], mine = "particles 79 -> 82, hybrid 13 -> 10", "particle 77 -> 80, hybrid 13 -> 10"
    else:
        gem["rule"] = ("particles 79 -> 76, hybrid 13 -> 16" if inside(C53["SIDMY_muTau_vs_mu2D"]) and compat
                       else "no change (79 / 13)")
        no_halo = not any(below(C53[p]) for p in ("gNFW_muTau_vs_mu2D", "DC14_muTau_vs_mu2D", "DC14free_muTau_vs_mu2D",
                                                   "SIDMY_muTau_vs_mu2D"))
        mine = "hybrid 13 -> 16, particle 77 -> 74" if no_halo and compat else "no change (77 / 13)"
    per = {n: {k: r6(z[k][n]) for k in z} | {"gamma_median": r6(gam[n]), "gamma_q16": r6(rerun[n]["extra_q16"]),
                                             "gamma_q84": r6(rerun[n]["extra_q84"]), "gamma_mock0": r6(gmock[0][n]),
                                             "gamma_mock1": r6(gmock[1][n]), "SBdisk": sb[n], "Vmax": r6(vmax[n]),
                                             "slope_SIDMY_0.5Rd": r6(sy[n]), "slope_cEin_0.5Rd": r6(ce[n]),
                                             "SIDMY_tau": r6(ydiag[n]["tau"]), "SIDMY_F_t": r6(ydiag[n]["F_t"]),
                                             "inclination": inc[n]} for n in names}
    return {"n_galaxies": len(names), "subset_sizes": {k: len(v) for k, v in subsets.items()},
            "hyperparameters": {k: {kk: r6(vv) for kk, vv in v.items() if vv is not None} for k, v in hyp.items()},
            "totals": totals, "comparisons": comp, "diversity": div, "diversity_descriptive": desc, "SIDMY_shape": yd,
            "SIDMY_sensitivity_map_m2lnP": sens, "mock_gnfw_vs_mu2D_added_control": mockcomp, "checks": checks,
            "verdicts": verdicts, "gemini": gem, "update_mine": mine, "per_galaxy": per}


def main():
    out = run()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False, default=_jsonable)
    print(json.dumps({k: out[k] for k in ("totals", "checks", "diversity_descriptive", "SIDMY_shape", "SIDMY_sensitivity_map_m2lnP",
                                          "verdicts", "gemini", "update_mine")}, indent=1, default=_jsonable))
    log(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
