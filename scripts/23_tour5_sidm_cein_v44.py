#!/usr/bin/env python3
"""
23_tour5_sidm_cein_v44.py
-------------------------
Note V55, round 5. Protocol and predictions V1-V8 committed before this script was written
(docs/NOTE_V55_TOUR_05_SIDM_CORE_EINASTO.md, section 10, commit 8ded14b).

AI-assisted calculations, not peer-reviewed. Do not use python -I.

Same frame as round 4 (script 22, imported): 62 galaxies, rule M1, separate bulge, correlated residuals
k = 2 R_d, sigma and tau per model, controls at common (sigma, tau). New models:
  SIDM        Ren et al. (2019): outer NFW (M200, c200) with the LambdaCDM priors of round 4; sigma/m = 3 cm^2/g,
              t_age = 10 Gyr, <v> = (4/sqrt(pi)) sigma0; isothermal core in the total potential (spherical baryons)
              matched in density and mass at r1; lowest central density kept (C solver scripts/sidm_ren2019.c).
  core-Einasto Lazar et al. (2020): Eq. (8), alpha_eps = 0.16, r_c from Eq. (12), r_s~/r_-2 from Eq. (13),
              c_vir prior centred on c_DMO (Dutton and Maccio 2014) times Eq. (14), M_vir prior of DC14.
  EFE prior in units of each law's own a0 (Gemini's definition): log10(g_ext / a0) ~ N(-1.5, 0.5).
Subsets without the 5 extreme galaxies and by inclination; nested-sampling check of core-Einasto.

Usage: python scripts/23_tour5_sidm_cein_v44.py   (about 25 min on 2 cores; writes results/tour5_sidm_cein_v44.json)
"""
import ctypes
import importlib.util
import json
import math
import os
import subprocess
import sys
import tempfile
import time
import warnings

import numpy as np
import yaml
from numpy.ctypeslib import ndpointer
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour5_sidm_cein_v44.json")
sys.path.insert(0, os.path.join(BASE, "scripts"))
warnings.filterwarnings("ignore")


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T22 = _module("t22_tour4", "22_tour4_efe_corenfw_v44.py")
T18, T19, E11, H16 = T22.T18, T22.T19, T22.E11, T22.H16
DC, DMV, PRI = T22.DC, T22.DMV, T22.PRI
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as _f:
    R5 = yaml.safe_load(_f)["round5"]
SEED = PRI["seed"]
EXTREME, MEDIAN = T22.EXTREME, T22.MEDIAN
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f} s] {msg}", flush=True)


r6 = T22.r6

# ======================================================================= SIDM: C solver
_build = tempfile.mkdtemp(prefix="sidm_build_")
_so = os.path.join(_build, "sidm_ren2019.so")
subprocess.run(["gcc", "-O3", "-march=native", "-shared", "-fPIC", os.path.join(BASE, "scripts", "sidm_ren2019.c"), "-o", _so, "-lm"], check=True)
LIB = ctypes.CDLL(_so)
_D, _I = ctypes.c_double, ctypes.c_int
_A = ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
LIB.sidm_solve.argtypes = [_D, _D, _A, _D, _D, _I, _D, _D, _A, _I, ctypes.POINTER(_D), ctypes.POINTER(_I)]
LIB.sidm_solve.restype = _I
LIB.sidm_mass.argtypes = [_A, _A, _D, _D, _I, _D, _A, ctypes.POINTER(_I), ctypes.POINTER(_D), ctypes.POINTER(_D)]
LIB.sidm_mass.restype = _I
LIB.sidm_reverse.argtypes = [_A, _A, _D, _D, _I, _D, _D, _A]
LIB.sidm_reverse.restype = _I

CM2_PER_G = 1.98847e33 / 3.0856775814913673e21 ** 2                  # 1 cm^2/g in kpc^2/Msun
GYR_PER_KPC_KMS = T22.GYR_PER_KPC_KMS
KAPPA = R5["sidm_sigma_over_m_cm2_g"] * CM2_PER_G * (4 / math.sqrt(math.pi)) * (R5["sidm_t_age_gyr"] / GYR_PER_KPC_KMS)
S0, HS = math.log(1e-4), 0.05
NSTEP = int(round((math.log(400.0) - S0) / HS))
R_STAGE = np.exp(S0 + 0.5 * HS * np.arange(2 * NSTEP + 1))
COUNT = {"eval": 0, "fail": 0, "two_or_more": 0}


def nfw_mass(rr, lm, lc):
    m, c = 10 ** lm, 10 ** lc
    r200 = (3 * m / (4 * math.pi * 200 * H16.RHO_C)) ** (1 / 3)
    mu = lambda s: np.log1p(s) - s / (1 + s)
    return m * mu(np.asarray(rr) * c / r200) / mu(c)


# ======================================================================= core-Einasto (Lazar et al. 2020)
CE = R5["cein"]
_LGRID = np.linspace(math.log(1e-4), 0.0, 1400)


def cein_ratio_c(x):
    return (1 + x / CE["x5"]) ** (-CE["beta3"]) + CE["C"] * (x / CE["x5"]) ** CE["gamma3"]


def cein_shape(lm, lc, ms):
    m = 10 ** lm
    rv = T18.r_vir(m)
    x = min(ms / m, 10 ** CE["log_x_max"])
    rc = 10 ** CE["A1"] * (CE["A2"] + x / CE["x1"]) ** (-CE["beta1"]) * (x / CE["x2"]) ** CE["gamma1"]
    rts = rv / 10 ** lc * ((1 + x / CE["x3"]) ** (-CE["beta2"]) + CE["B"] * (x / CE["x4"]) ** CE["gamma2"])
    return m, rv, rc, rts, x


def v2_cein(rr, lm, lc, ms):
    m, rv, rc, rts, _ = cein_shape(lm, lc, ms)
    g = rv * np.exp(_LGRID)
    a = CE["alpha_eps"]
    rho = np.exp(-(2 / a) * (((g + rc) / rts) ** a - 1))
    f = 4 * np.pi * g ** 3 * rho
    cum = np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(_LGRID))]) + 4 / 3 * np.pi * g[0] ** 3 * rho[0]
    rr = np.asarray(rr)
    return H16.G_KPC * m * np.interp(np.log(rr / rv), _LGRID, cum) / cum[-1] / rr


# ======================================================================= galaxies, round 5
NEW_SPECS = {
    "SIDM_bulge":        dict(kind="halo", profile="SIDM", bulge=True),
    "cEin_bulge":        dict(kind="halo", profile="cEin", bulge=True),
    "mu2D_full_eown":    dict(kind="mond", law="mu2D", bulge=True, a0_free=True, efe=True, a0=0.77e-10, efe_units="own"),
    "McGaugh_full_eown": dict(kind="mond", law="McGaugh", bulge=True, a0_free=True, efe=True, a0=1.2e-10, efe_units="own"),
}
T22.SPECS.update(NEW_SPECS)
SPECS = T22.SPECS


class Galaxy5(T22.Galaxy4):
    def __init__(self, g, err):
        super().__init__(g, err)
        self._su, self._ssign, self._scache = None, 0.0, None

    def vb2_stage(self, th, spec):
        yd, yb = self.ups(th, spec)
        fd = th[1]
        v2 = np.maximum(self.vg * np.abs(self.vg) + yd * self.vd ** 2 + yb * self.vb ** 2, 0.0) * fd
        rr = self.r * fd
        out = np.interp(R_STAGE, rr, v2)
        lo, hi = R_STAGE < rr[0], R_STAGE > rr[-1]
        out[lo] = v2[0] * (R_STAGE[lo] / rr[0]) ** 2
        out[hi] = v2[-1] * rr[-1] / R_STAGE[hi]
        return np.ascontiguousarray(out)

    def sidm_v2(self, th, spec, warm=True):
        key = tuple(float(t) for t in th)
        if warm and self._scache is not None and self._scache[0] == key:
            return self._scache[1]
        names = self.layout(spec)
        lm, lc, fd = th[names.index("lm")], th[names.index("lc")], th[1]
        vb2 = self.vb2_stage(th, spec)
        u = self._su.copy() if (warm and self._su is not None) else np.zeros(2)
        sign, ns = _D(self._ssign), _I(0)
        st = LIB.sidm_solve(lm, lc, vb2, S0, HS, NSTEP, KAPPA, H16.RHO_C, u, 1 if (warm and self._su is not None) else 0,
                            ctypes.byref(sign), ctypes.byref(ns))
        COUNT["eval"] += 1
        res = None
        if st != 0:
            COUNT["fail"] += 1
        else:
            if ns.value >= 2:
                COUNT["two_or_more"] += 1
            if warm:
                self._su, self._ssign = u.copy(), sign.value
            mg = np.zeros(NSTEP + 1)
            ke, r1, m1 = _I(0), _D(0.0), _D(0.0)
            LIB.sidm_mass(u, vb2, S0, HS, NSTEP, KAPPA, mg, ctypes.byref(ke), ctypes.byref(r1), ctypes.byref(m1))
            rr = self.r * fd
            k = ke.value + 2
            m_in = np.exp(np.interp(np.log(rr), S0 + HS * np.arange(k), np.log(mg[:k])))
            mdm = np.where(rr < r1.value, m_in, nfw_mass(rr, lm, lc))
            res = {"v2": H16.G_KPC * mdm / rr, "u": u.copy(), "r1": r1.value, "nsol": ns.value}
        if warm:
            self._scache = (key, res)
        return res

    def gmod(self, th, spec, a0):
        if spec["kind"] == "mond" and spec["efe"] and spec.get("efe_units") == "own":
            names = self.layout(spec)
            gb = self.gbar4(th, spec)
            law = spec["law"]
            e = 10 ** th[names.index("lge")]
            en = T22.LAWS[law]["F"](e)
            return a0 * (T22.G_law(law, gb / a0 + en) - T22.G_law(law, [en])[0])
        if spec["kind"] == "halo" and spec["profile"] in ("SIDM", "cEin"):
            names = self.layout(spec)
            gb = self.gbar4(th, spec)
            lm, lc = th[names.index("lm")], th[names.index("lc")]
            rr = self.r * th[1]
            if spec["profile"] == "cEin":
                v2 = v2_cein(rr, lm, lc, self.mstar4(th, spec))
            else:
                s = self.sidm_v2(th, spec)
                v2 = s["v2"] if s is not None else T18.v2_nfw200(rr, lm, lc)
            return gb + v2 * 1e6 / (rr * E11.KPC)
        return super().gmod(th, spec, a0)

    def prior4(self, th, spec):
        if spec["kind"] == "halo" and spec["profile"] == "SIDM":
            tot, pulls = super().prior4(th, dict(spec, profile="NFW"))
            if self.sidm_v2(th, spec) is None:
                tot += R5["sidm_no_solution_penalty"]
            return tot, pulls
        if spec["kind"] == "halo" and spec["profile"] == "cEin":
            names = self.layout(spec)
            tot, pulls = super().prior4(th[: names.index("lm")], dict(spec, kind="none"))
            lm, lc = th[names.index("lm")], th[names.index("lc")]
            ms = self.mstar4(th, spec)
            lm200 = H16.log_m200_from_mstar(ms)
            lm0, sm = T18.m200_to_mvir(lm200), H16.sigma_log_m(lm200)
            x = min(ms / 10 ** lm, 10 ** CE["log_x_max"])
            lc0 = math.log10(T18.cvir_dmo(lm) * cein_ratio_c(x))
            extra = [((lm - lm0) / sm, sm), ((lc - lc0) / DMV["scatter_dex"], DMV["scatter_dex"])]
            return tot + float(sum(p * p + math.log(2 * math.pi * w * w) for p, w in extra)), pulls + [p for p, _ in extra]
        return super().prior4(th, spec)

    def starts4(self, spec):
        if spec["kind"] == "halo" and spec["profile"] == "SIDM":
            return super().starts4(dict(spec, profile="NFW"))
        if spec["kind"] == "halo" and spec["profile"] == "cEin":
            base = super().starts4(dict(spec, profile="NFW"))[0][: len(self.layout(spec)) - 2]
            ms = self.mstar4(np.array(base), spec)
            lm = T18.m200_to_mvir(H16.log_m200_from_mstar(ms))
            out = []
            for dl in (0.0, -0.7, 0.7):
                x = min(ms / 10 ** (lm + dl), 10 ** CE["log_x_max"])
                out.append(base + [lm + dl, math.log10(T18.cvir_dmo(lm + dl) * cein_ratio_c(x))])
            return out
        return super().starts4(spec)


def galaxies():
    err = T18.read_errors()
    return [Galaxy5(g, err[g["name"]]) for g in E11.sparc_control()]


# ======================================================================= jobs (worker processes)
def _job(args):
    key, fixed, tag = args
    for k in COUNT:
        COUNT[k] = 0
    t = time.time()
    r = T22.run_spec(key, fixed)
    if SPECS[key]["kind"] == "halo" and SPECS[key]["profile"] == "SIDM":
        r["sidm_counts"] = dict(COUNT)
        diag = {}
        for gx in T22.GALS:
            th = np.array(r["_per"][gx.name]["theta"])
            warm = gx.sidm_v2(th, SPECS[key])
            cold = gx.sidm_v2(th, SPECS[key], warm=False)
            diag[gx.name] = {"ok": cold is not None, "nsol_cold": (cold["nsol"] if cold else 0),
                             "same_as_warm": bool(cold is not None and warm is not None and np.allclose(cold["u"], warm["u"], atol=1e-5)),
                             "rho0": (math.exp(cold["u"][0]) if cold else None), "sigma0": (math.exp(cold["u"][1]) if cold else None),
                             "r1": (cold["r1"] if cold else None)}
        r["sidm_map"] = diag
    log(f"{tag}: -2lnZ {r['m2lnZ']:.1f} ({time.time() - t:.0f} s)")
    return tag, r


def nested_cein(gx, key, hyp, seed):
    import dynesty
    spec = SPECS[key]
    names = gx.layout(spec)
    bnd = gx.bounds4(spec)
    grid, lmv, smv = _TAB
    mu0 = {"lyd": math.log10(gx.yd0), "fd": 1.0, "inc": gx.inc, "lyb": T22.LYB0}
    w = {"lyd": PRI["log_upsilon_dex"], "fd": gx.sD / gx.D, "inc": gx.sinc, "lyb": T22.LYB_W}
    fixed = [i for i, n in enumerate(names) if n in mu0]
    ch = T22.chol(gx, hyp["sig"], hyp["tau"])
    i_m, i_c = names.index("lm"), names.index("lc")

    def ptf(u):
        th = np.empty(len(u))
        for i in fixed:
            th[i] = T19.trunc_ppf(u[i], mu0[names[i]], w[names[i]], *bnd[i])
        ms = gx.mstar4(th, spec)
        lms = math.log10(ms)
        th[i_m] = T19.trunc_ppf(u[i_m], float(np.interp(lms, grid, lmv)), float(np.interp(lms, grid, smv)), *bnd[i_m])
        x = min(ms / 10 ** th[i_m], 10 ** CE["log_x_max"])
        th[i_c] = T19.trunc_ppf(u[i_c], math.log10(T18.cvir_dmo(th[i_m]) * cein_ratio_c(x)), DMV["scatter_dex"], *bnd[i_c])
        return th

    def loglike(th):
        return -0.5 * T19.corr_data(gx.resid4(th, spec, None), ch)

    s = dynesty.NestedSampler(loglike, ptf, len(names), nlive=300, sample="rslice", rstate=np.random.default_rng(seed))
    s.run_nested(dlogz=0.1, maxcall=4_000_000, print_progress=False)
    r = s.results
    lnmass = sum(math.log(norm.cdf((bnd[i][1] - mu0[names[i]]) / w[names[i]]) - norm.cdf((bnd[i][0] - mu0[names[i]]) / w[names[i]]))
                 for i in fixed)
    return {"m2lnZ_nested": -2 * (float(r.logz[-1]) + lnmass), "err": 2 * float(r.logzerr[-1]),
            "hit_maxcall": bool(np.sum(r.ncall) >= 4_000_000)}


_TAB = None


def _njob(args):
    global _TAB
    name, key, hyp, seed = args
    if _TAB is None:
        _TAB = T19.tables()
    gx = next(g for g in T22.GALS if g.name == name)
    t = time.time()
    r = nested_cein(gx, key, hyp, seed)
    r["seconds"] = round(time.time() - t, 1)
    log(f"nested {name} {key}: {r['m2lnZ_nested']:.1f} ({r['seconds']} s)")
    return name, r


# ======================================================================= analysis
def dz_of(res, a, b, names):
    return np.array([res[a]["_per"][n]["m2lnZ"] - res[b]["_per"][n]["m2lnZ"] for n in names])


def summary(dz):
    rng = np.random.default_rng(SEED)
    boot = np.array([dz[rng.integers(0, len(dz), len(dz))].sum() for _ in range(10000)])
    return {"delta": r6(dz.sum()), "boot_95": [r6(np.percentile(boot, 2.5)), r6(np.percentile(boot, 97.5))],
            "n_gal": int(len(dz)), "n_gal_prefer_b": int((dz > 0).sum())}


def run():
    from multiprocessing import get_context
    T22.GALS = galaxies()
    names = [gx.name for gx in T22.GALS]
    err = T18.read_errors()
    log(f"{len(names)} galaxies; SIDM kappa = {KAPPA:.4e} kpc^3/Msun/(km/s); {NSTEP} steps")
    keys = ["mu2D_full", "mu2D_full_eown", "SIDM_bulge", "McGaugh_full", "McGaugh_full_eown", "DC14_bulge", "NFW_bulge",
            "coreNFW_bulge", "cEin_bulge"]
    ctx = get_context("fork")
    with ctx.Pool(2) as pool:
        res = dict(pool.imap_unordered(_job, [(k, None, k) for k in keys]))
    log("main runs done")
    ctrl_sets = {"sigma_tau_of_mu2D": {"sig": res["mu2D_full"]["hyp"]["sig"], "tau": res["mu2D_full"]["hyp"]["tau"]},
                 "sigma_tau_of_DC14": {"sig": res["DC14_bulge"]["hyp"]["sig"], "tau": res["DC14_bulge"]["hyp"]["tau"]}}
    final = ("mu2D_full", "McGaugh_full", "DC14_bulge", "SIDM_bulge", "cEin_bulge")
    jobs = []
    for cname, cs in ctrl_sets.items():
        for k in final:
            fx = dict(cs, a0=res[k]["hyp"]["a0"]) if SPECS[k]["kind"] == "mond" else dict(cs)
            jobs.append((k, fx, f"{cname}|{k}"))
    with ctx.Pool(2) as pool:
        ctrl = dict(pool.imap_unordered(_job, jobs))
    log("controls done")
    ten = EXTREME + MEDIAN
    njobs = [(n, "cEin_bulge", res["cEin_bulge"]["hyp"], SEED + 500 + i) for i, n in enumerate(ten)]
    with ctx.Pool(2) as pool:
        nres = dict(pool.imap_unordered(_njob, njobs))
    log("nested done")
    return analyse(res, ctrl, ctrl_sets, nres, names, err)


def analyse(res, ctrl, ctrl_sets, nres, names, err):
    best = min(("mu2D_full", "McGaugh_full"), key=lambda k: res[k]["m2lnZ"])
    inc = {n: err[n]["inc"] for n in names}
    subsets = {"all": names, "without_5_extreme": [n for n in names if n not in EXTREME],
               "inc_below_85": [n for n in names if inc[n] < 85], "inc_below_80": [n for n in names if inc[n] < 80],
               "without_5_extreme_inc_below_80": [n for n in names if n not in EXTREME and inc[n] < 80]}
    halos = ("DC14_bulge", "SIDM_bulge", "cEin_bulge", "coreNFW_bulge", "NFW_bulge")
    comp = {}
    for sname, sub in subsets.items():
        c = {f"{h}_vs_mu2D": summary(dz_of(res, h, "mu2D_full", sub)) for h in halos}
        c.update({f"{h}_vs_best_mond": summary(dz_of(res, h, best, sub)) for h in halos})
        c["McGaugh_vs_mu2D"] = summary(dz_of(res, "McGaugh_full", "mu2D_full", sub))
        comp[sname] = c
    controls = {}
    for cname in ctrl_sets:
        cr = {k.split("|")[1]: v for k, v in ctrl.items() if k.startswith(cname)}
        bm = min(("mu2D_full", "McGaugh_full"), key=lambda k: cr[k]["m2lnZ"])
        controls[cname] = {"sigma": r6(ctrl_sets[cname]["sig"]), "tau": r6(ctrl_sets[cname]["tau"]),
                           **{f"{h}_vs_best_mond": summary(dz_of(cr, h, bm, names)) for h in ("DC14_bulge", "SIDM_bulge", "cEin_bulge")},
                           **{f"{h}_vs_mu2D": summary(dz_of(cr, h, "mu2D_full", names)) for h in ("DC14_bulge", "SIDM_bulge", "cEin_bulge")}}
    eown = {k: {"a0": r6(res[k]["hyp"]["a0"]), "m2lnZ": r6(res[k]["m2lnZ"]), "a0_physical_prior": r6(res[k.replace("_eown", "")]["hyp"]["a0"]),
                "m2lnZ_physical_prior": r6(res[k.replace("_eown", "")]["m2lnZ"])} for k in ("mu2D_full_eown", "McGaugh_full_eown")}
    eown["DC14_vs_mu2D_eown"] = summary(dz_of(res, "DC14_bulge", "mu2D_full_eown", names))
    sd = res["SIDM_bulge"]
    smap = sd["sidm_map"]
    sidm = {"counts": sd["sidm_counts"], "fail_fraction": r6(sd["sidm_counts"]["fail"] / max(sd["sidm_counts"]["eval"], 1)),
            "n_map_without_solution": sum(not v["ok"] for v in smap.values()),
            "n_map_two_or_more_solutions": sum(v["nsol_cold"] >= 2 for v in smap.values()),
            "n_map_warm_differs_from_cold": sum(v["ok"] and not v["same_as_warm"] for v in smap.values()),
            "extreme": {n: smap[n] for n in EXTREME},
            "r1_kpc_median": r6(float(np.median([v["r1"] for v in smap.values() if v["ok"]])))}
    nested = {n: {"laplace": r6(res["cEin_bulge"]["_per"][n]["m2lnZ"]), "nested": r6(v["m2lnZ_nested"]), "err": r6(v["err"]),
                  "hit_maxcall": v["hit_maxcall"]} for n, v in nres.items()}
    sl, sn = sum(v["laplace"] for v in nested.values()), sum(v["nested"] for v in nested.values())
    mu = {n: res["mu2D_full"]["_per"][n]["m2lnZ"] for n in nested}
    same = int(sum(np.sign(v["laplace"] - mu[n]) == np.sign(v["nested"] - mu[n]) for n, v in nested.items()))
    nchk = {"galaxies": nested, "sum_laplace": r6(sl), "sum_nested": r6(sn), "relative_difference": r6(abs(sn - sl) / abs(sl)),
            "same_sign_vs_mu2D": same}
    ext = {n: {"inclination": inc[n], **{h: r6(res[h]["_per"][n]["m2lnZ"] - res["mu2D_full"]["_per"][n]["m2lnZ"]) for h in halos}}
           for n in EXTREME}
    A = comp["all"]
    s_all, c_all = A["SIDM_bulge_vs_mu2D"], A["cEin_bulge_vs_mu2D"]
    contains0 = lambda c: c["boot_95"][0] <= 0 <= c["boot_95"][1]
    verdicts = {
        "V1_sidm_-300_+20": bool(-300 <= s_all["delta"] <= 20),
        "V2_sidm_ci_contains_0": bool(contains0(s_all)),
        "V3_cein_-350_-50_ci_below_0": bool(-350 <= c_all["delta"] <= -50 and c_all["boot_95"][1] < 0),
        "V4_dc14_without_5_ci_contains_0": bool(contains0(comp["without_5_extreme"]["DC14_bulge_vs_mu2D"])),
        "V5_dc14_inc_below_85_ci_below_0": bool(comp["inc_below_85"]["DC14_bulge_vs_mu2D"]["boot_95"][1] < 0),
        "V6_eown_a0_within_10pc_delta_within_10": bool(
            abs(eown["mu2D_full_eown"]["a0"] / eown["mu2D_full_eown"]["a0_physical_prior"] - 1) < 0.10
            and abs(eown["DC14_vs_mu2D_eown"]["delta"] - A["DC14_bulge_vs_mu2D"]["delta"]) < 10),
        "V7_sidm_all_maps_and_fail_below_5pc": bool(sidm["n_map_without_solution"] == 0 and sidm["fail_fraction"] < 0.05),
        "V8_cein_nested": bool(nchk["relative_difference"] < 0.02 and same >= 9),
    }
    gem = {"G1_sidm_-440_-60": bool(-440 <= s_all["delta"] <= -60), "G2_cein_-340_-20": bool(-340 <= c_all["delta"] <= -20)}
    win = lambda c: c["delta"] <= -150 and c["boot_95"][1] < 0
    if win(s_all) or win(c_all):
        gem["rule"] = "hybrid 14 -> 11, particle 78 -> 81"
    elif contains0(s_all) and contains0(c_all):
        gem["rule"] = "hybrid 14 -> 16"
    else:
        gem["rule"] = "no rule applies"
    sb, cb = A["SIDM_bulge_vs_best_mond"], A["cEin_bulge_vs_best_mond"]
    d5 = comp["without_5_extreme"]["DC14_bulge_vs_best_mond"]
    if (win(sb) or win(cb)) and d5["boot_95"][1] < 0:
        mine = "hybrid 12 -> 10, particle 78 -> 80"
    elif contains0(sb) and contains0(cb) and contains0(d5):
        mine = "hybrid 12 -> 15, particle 78 -> 75"
    else:
        mine = "no change (78 / 12)"
    ref4 = {"mu2D_full": -5342.95, "McGaugh_full": -5354.05, "DC14_bulge": -5661.61, "NFW_bulge": -5332.0, "coreNFW_bulge": -5365.16}
    models = {k: {"m2lnZ": r6(v["m2lnZ"]), "sigma": r6(v["hyp"]["sig"]), "tau": r6(v["hyp"]["tau"]),
                  "a0": (r6(v["hyp"]["a0"]) if SPECS[k]["kind"] == "mond" else None), "n_hessian_pd": v["n_hessian_pd"],
                  "n_at_bound": v["n_at_bound"]} for k, v in res.items()}
    return {"n_galaxies": len(names), "subset_sizes": {k: len(v) for k, v in subsets.items()}, "best_mond_law": best,
            "models": models, "round4_reproduced": {k: bool(abs(res[k]["m2lnZ"] - v) < 0.5) for k, v in ref4.items()},
            "comparisons": comp, "controls": controls, "efe_prior_own_a0": eown, "sidm": sidm, "extreme_galaxies": ext,
            "nested_check_cein": nchk, "verdicts": verdicts, "gemini": gem, "update_mine": mine}


def main():
    out = run()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(json.dumps({k: out[k] for k in ("models", "round4_reproduced", "verdicts", "gemini", "update_mine")}, indent=1))
    log(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
