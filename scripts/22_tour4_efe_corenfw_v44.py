#!/usr/bin/env python3
"""
22_tour4_efe_corenfw_v44.py
---------------------------
Note V54, round 4. Protocol and predictions T1-T8 committed before this script was written
(docs/NOTE_V54_TOUR_04_CHAMP_EXTERNE_SPARC.md, section 8, commit c259186).

AI-assisted calculations, not peer-reviewed. Do not use python -I.

The 62 galaxies of the frozen amendment-B control, rule M1, correlated residuals (kernel of round 3, k = 2 R_d).
Nuisances for every model: Y_disk (0.11 dex around 0.5), distance, inclination. For the galaxies with a bulge,
Y_bulge is free from the first step of the ladder on (0.11 dex around 0.7, Meidt et al. 2014).
MOND-type laws (mu_2D, McGaugh): a0 common to all galaxies, by maximum likelihood; external field effect in
the 1D form of Famaey and McGaugh (2012), x = G(y + e_N) - G(e_N) with G(y) = y nu(y) and e = G(e_N);
one parameter log10(g_ext / 1.2e-10 m/s^2) per galaxy, prior N(-1.5, 0.5).
Haloes: DC14 (round 2), NFW and coreNFW (Read et al. 2016), with the LambdaCDM priors of round 2.
sigma_int and tau by maximum likelihood for each model (3 alternating passes); a0 then by a direct search on the
profile likelihood (all galaxies refitted at each trial a0), because the alternating passes converge slowly for a0
(degenerate with Y and distance); controls with (sigma, tau)
common to all models, at the values of mu_2D, then of DC14. Laplace evidence per galaxy; nested-sampling
check on the 10 galaxies of round 3. Values from data/literature/paris_v44.yaml (block round4).

Usage: python scripts/22_tour4_efe_corenfw_v44.py   (about 40 min on 2 cores; writes results/tour4_efe_corenfw_v44.json)
"""
import importlib.util
import json
import math
import os
import sys
import time
import warnings

import numpy as np
import yaml
from scipy.optimize import minimize, minimize_scalar
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour4_efe_corenfw_v44.json")
sys.path.insert(0, os.path.join(BASE, "scripts"))
warnings.filterwarnings("ignore")


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T18 = _module("t18_tour2", "18_tour2_dc14_v44.py")
T19 = _module("t19_tour3", "19_tour3_audit_v44.py")
E11, H16 = T18.E11, T18.H16
DC, DMV, PRI = T18.DC, T18.DMV, T18.PRI
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as _f:
    R4 = yaml.safe_load(_f)["round4"]
K_RD = R4["k_rd"]
A0_REF = R4["efe_a0_ref"]
EFE_MU, EFE_SD = R4["efe_prior_mean"], R4["efe_prior_sd"]
LYB0, LYB_W = math.log10(R4["bulge_upsilon"]), R4["bulge_log_dex"]
GYR_PER_KPC_KMS = 3.0856775814913673e16 / 3.15576e16          # 1 kpc / (1 km/s) in Gyr
SEED = PRI["seed"]
EXTREME = ["F571-8", "NGC5985", "D631-7", "NGC5371", "UGC00731"]
MEDIAN = ["NGC2841", "UGC03546", "ESO116-G012", "UGC06983", "NGC3521"]
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f} s] {msg}", flush=True)


def r6(x):
    return float(f"{x:.6g}")


# ======================================================================= MOND-type laws and the external field
def _mu2d_F(e):
    s = math.sqrt(2 * e)
    return e * (1 - (1 + s) * math.exp(-s))


_LY = np.linspace(-9.0, 5.0, 14001)
_LG_MCG = np.log10(10 ** _LY * E11.mcgaugh_nu(10 ** _LY))


def _mcg_F(e):
    """Inverse of G(y) = y nu(y) for the McGaugh law (monotonic table, log-log)."""
    return float(10 ** np.interp(math.log10(e), _LG_MCG, _LY))


LAWS = {"mu2D": {"nu": E11.mu2d_nu, "F": _mu2d_F},
        "McGaugh": {"nu": E11.mcgaugh_nu, "F": _mcg_F}}


def G_law(law, y):
    y = np.asarray(y, float)
    return y * LAWS[law]["nu"](y)


# ======================================================================= coreNFW (Read et al. 2016)
def v2_corenfw(rr, lm, lc, rd_phys):
    m, c = 10 ** lm, 10 ** lc
    r200 = (3 * m / (4 * math.pi * 200 * H16.RHO_C)) ** (1 / 3)
    rs = r200 / c
    mu = lambda s: math.log1p(s) - s / (1 + s)
    m_rs = m * mu(1.0) / mu(c)
    tdyn = 2 * math.pi * math.sqrt(rs ** 3 / (H16.G_KPC * m_rs)) * GYR_PER_KPC_KMS
    n = math.tanh(R4["corenfw_kappa"] * R4["corenfw_t_sf_gyr"] / tdyn)
    rc = R4["corenfw_eta"] * R4["corenfw_rhalf_over_rd"] * rd_phys
    return T18.v2_nfw200(rr, lm, lc) * np.tanh(np.asarray(rr) / rc) ** n


# ======================================================================= per-galaxy model
SPECS = {
    "mu2D_base":     dict(kind="mond", law="mu2D", bulge=False, a0_free=False, efe=False, a0=0.77e-10),
    "mu2D_bulge":    dict(kind="mond", law="mu2D", bulge=True, a0_free=False, efe=False, a0=0.77e-10),
    "mu2D_bulge_a0": dict(kind="mond", law="mu2D", bulge=True, a0_free=True, efe=False, a0=0.77e-10),
    "mu2D_full":     dict(kind="mond", law="mu2D", bulge=True, a0_free=True, efe=True, a0=0.77e-10),
    "McGaugh_full":  dict(kind="mond", law="McGaugh", bulge=True, a0_free=True, efe=True, a0=1.2e-10),
    "DC14_base":     dict(kind="halo", profile="DC14", bulge=False),
    "DC14_bulge":    dict(kind="halo", profile="DC14", bulge=True),
    "coreNFW_bulge": dict(kind="halo", profile="coreNFW", bulge=True),
    "NFW_bulge":     dict(kind="halo", profile="NFW", bulge=True),
}
STEP = {"lyd": 1e-3, "inc": 0.02, "lyb": 1e-3, "lge": 1e-3, "lm": 1e-3, "lc": 1e-3}


class Galaxy4(T18.Galaxy):
    def __init__(self, g, err):
        super().__init__(g, err, "M1")
        self.bulge = bool(np.any(self.vb > 0))
        self.rd = float(g["Rd"])

    def layout(self, spec):
        names = ["lyd", "fd", "inc"]
        if spec["bulge"] and self.bulge:
            names.append("lyb")
        if spec["kind"] == "mond" and spec["efe"]:
            names.append("lge")
        if spec["kind"] == "halo":
            names += ["lm", "lc"]
        return names

    def ups(self, th, spec):
        yd = 10 ** th[0]
        yb = 10 ** th[3] if (spec["bulge"] and self.bulge) else PRI["bulge_over_disk"] * yd
        return yd, yb

    def mstar4(self, th, spec):
        yd, yb = self.ups(th, spec)
        return (yd * self.ld + yb * self.lb) * 1e9 * th[1] ** 2

    def gbar4(self, th, spec):
        yd, yb = self.ups(th, spec)
        vb2 = self.vg * np.abs(self.vg) + yd * self.vd ** 2 + yb * self.vb ** 2
        vb2 = np.maximum(vb2, 1e-6 * np.max(np.abs(vb2)))
        return vb2 * 1e6 / (self.r * E11.KPC)

    def gobs4(self, th):
        return self.v ** 2 * 1e6 / (self.r * E11.KPC) * (math.sin(math.radians(self.inc)) / math.sin(math.radians(th[2]))) ** 2 / th[1]

    def gmod(self, th, spec, a0):
        names = self.layout(spec)
        gb = self.gbar4(th, spec)
        if spec["kind"] == "mond":
            law = spec["law"]
            if spec["efe"]:
                e = 10 ** th[names.index("lge")] * A0_REF / a0
                en = LAWS[law]["F"](e)
                return a0 * (G_law(law, gb / a0 + en) - G_law(law, [en])[0])
            return gb * LAWS[law]["nu"](gb / a0)
        lm, lc = th[names.index("lm")], th[names.index("lc")]
        ms, rr = self.mstar4(th, spec), self.r * th[1]
        if spec["profile"] == "DC14":
            v2 = T18.v2_dc14(rr, lm, lc, ms)
        elif spec["profile"] == "NFW":
            v2 = T18.v2_nfw200(rr, lm, lc)
        else:
            v2 = v2_corenfw(rr, lm, lc, self.rd * th[1])
        return gb + v2 * 1e6 / (rr * E11.KPC)

    def resid4(self, th, spec, a0):
        return np.log10(self.gobs4(th)) - np.log10(self.gmod(th, spec, a0))

    def prior4(self, th, spec):
        names = self.layout(spec)
        pulls = [(th[0] - math.log10(self.yd0)) / PRI["log_upsilon_dex"], (th[1] - 1) / (self.sD / self.D), (th[2] - self.inc) / self.sinc]
        widths = [PRI["log_upsilon_dex"], self.sD / self.D, self.sinc]
        if "lyb" in names:
            pulls.append((th[3] - LYB0) / LYB_W)
            widths.append(LYB_W)
        if "lge" in names:
            pulls.append((th[names.index("lge")] - EFE_MU) / EFE_SD)
            widths.append(EFE_SD)
        if spec["kind"] == "halo":
            lm, lc = th[names.index("lm")], th[names.index("lc")]
            ms = self.mstar4(th, spec)
            if spec["profile"] == "DC14":
                lm200 = H16.log_m200_from_mstar(ms)
                lm0, sm = T18.m200_to_mvir(lm200), H16.sigma_log_m(lm200)
                xc = min(max(math.log10(ms / 10 ** lm), DC["x_min"]), DC["x_max"])
                lc0 = math.log10(T18.cvir_dmo(lm) * (1 + DC["conc_amp"] * math.exp(DC["conc_slope"] * (xc + DC["conc_shift"]))))
            else:
                lm0 = H16.log_m200_from_mstar(ms)
                sm, lc0 = H16.sigma_log_m(lm0), math.log10(H16.c200(lm))
            pulls += [(lm - lm0) / sm, (lc - lc0) / DMV["scatter_dex"]]
            widths += [sm, DMV["scatter_dex"]]
        return float(sum(p * p + math.log(2 * math.pi * w * w) for p, w in zip(pulls, widths))), pulls

    def bounds4(self, spec):
        b = [(-1.5, 0.7), (max(0.3, 1 - 5 * self.sD / self.D), 1 + 5 * self.sD / self.D),
             (max(10.0, self.inc - 5 * self.sinc), min(89.9, self.inc + 5 * self.sinc))]
        names = self.layout(spec)
        if "lyb" in names:
            b.append((-1.5, 0.7))
        if "lge" in names:
            b.append((EFE_MU - 6 * EFE_SD, EFE_MU + 6 * EFE_SD))
        if spec["kind"] == "halo":
            b += [(8.0, 15.0), (0.0, 2.2)]
        return b

    def starts4(self, spec):
        base = [math.log10(self.yd0), 1.0, self.inc] + ([LYB0] if (spec["bulge"] and self.bulge) else [])
        if spec["kind"] == "mond":
            return [base + [EFE_MU], base + [EFE_MU - 1.5]] if spec["efe"] else [base]
        ms = self.mstar4(np.array(base), spec)
        lm200 = H16.log_m200_from_mstar(ms)
        if spec["profile"] == "DC14":
            lm = T18.m200_to_mvir(lm200)
            return [base + [lm + dl, math.log10(T18.cvir_dmo(lm + dl))] for dl in (0.0, -0.7, 0.7)]
        return [base + [lm200 + dl, math.log10(H16.c200(lm200 + dl))] for dl in (0.0, -0.7, 0.7)]


def chol(gx, sig, tau):
    return T19.chol_terms(gx, sig, tau, K_RD)


def objective(gx, spec, a0, ch):
    return lambda t: T19.corr_data(gx.resid4(t, spec, a0), ch) + gx.prior4(t, spec)[0]


def fit(gx, spec, a0, ch):
    f = objective(gx, spec, a0, ch)
    best = None
    for th0 in gx.starts4(spec):
        r = minimize(f, th0, method="L-BFGS-B", bounds=gx.bounds4(spec))
        if best is None or r.fun < best.fun:
            best = r
    return np.array(best.x), f


def laplace(f, th, gx, spec):
    names = gx.layout(spec)
    steps = np.array([1e-3 * max(gx.sD / gx.D, 0.01) * 10 if n == "fd" else STEP[n] for n in names])
    k = len(th)
    g = lambda t: 0.5 * f(t)
    hess = np.zeros((k, k))
    for i in range(k):
        for j in range(i, k):
            ei, ej = np.zeros(k), np.zeros(k)
            ei[i], ej[j] = steps[i], steps[j]
            hess[i, j] = hess[j, i] = (g(th + ei + ej) - g(th + ei - ej) - g(th - ei + ej) + g(th - ei - ej)) / (4 * steps[i] * steps[j])
    ev = np.linalg.eigvalsh(hess)
    b = gx.bounds4(spec)
    at_bound = any(abs(t - lo) < 1e-6 or abs(t - hi) < 1e-6 for t, (lo, hi) in zip(th, b))
    return 2 * g(th) - k * math.log(2 * math.pi) + float(np.sum(np.log(np.abs(ev)))), bool(np.all(ev > 0)), at_bound


# ======================================================================= one model, all galaxies
GALS = None


def galaxies():
    err = T18.read_errors()
    return [Galaxy4(g, err[g["name"]]) for g in E11.sparc_control()]


def converge_a0(spec, key, hyp, th):
    """Profile likelihood in a0: every galaxy refitted (warm start) at each trial a0; sigma and tau once more after."""
    lo, hi = R4["a0_prior_range"]
    state = dict(th)
    chs = {gx.name: chol(gx, hyp["sig"], hyp["tau"]) for gx in GALS}

    def prof(la):
        a0, tot = math.exp(la), 0.0
        for gx in GALS:
            r = minimize(objective(gx, spec, a0, chs[gx.name]), state[gx.name], method="L-BFGS-B", bounds=gx.bounds4(spec))
            state[gx.name] = r.x
            tot += r.fun
        return tot
    la0 = math.log(hyp["a0"])
    p_start = prof(la0)
    r = minimize_scalar(prof, bounds=(max(math.log(lo), la0 - 0.25), min(math.log(hi), la0 + 0.6)), method="bounded",
                        options={"xatol": 0.003})
    la = float(r.x)
    h = 0.02
    curv = prof(la + h) + prof(la - h) - 2 * prof(la)
    hyp["a0"] = math.exp(la)
    th = {n: np.array(v) for n, v in state.items()}

    def tot(p):
        s, t = math.exp(p[0]), math.exp(p[1])
        return sum(T19.corr_data(gx.resid4(th[gx.name], spec, hyp["a0"]), chol(gx, s, t)) for gx in GALS)
    r2 = minimize(tot, [math.log(hyp["sig"]), math.log(hyp["tau"])], method="Nelder-Mead", options={"xatol": 1e-3, "fatol": 1e-2})
    hyp["sig"], hyp["tau"] = math.exp(r2.x[0]), math.exp(r2.x[1])
    s_la = h * math.sqrt(2 / curv) if curv > 0 else float("nan")
    log(f"  {key} a0 profile: {math.exp(la0):.4e} -> {hyp['a0']:.4e}, -2lnP {p_start:.1f} -> {r.fun:.1f}; tau {hyp['tau']:.4f}")
    return hyp, {"a0_after_3_passes": math.exp(la0), "m2lnP_after_3_passes": p_start, "m2lnP_profile_min": float(r.fun),
                 "a0_sigma_ln_profile": s_la}


def run_spec(key, fixed=None):
    """sigma, tau (and a0 if free) by maximum likelihood, 3 alternating passes; or all fixed (controls)."""
    spec = SPECS[key]
    free_a0 = spec["kind"] == "mond" and spec["a0_free"]
    hyp = {"sig": 0.01, "tau": 0.03, "a0": spec.get("a0")}
    if fixed is not None:
        hyp.update(fixed)
    else:
        for it in range(3):
            th = {gx.name: fit(gx, spec, hyp["a0"], chol(gx, hyp["sig"], hyp["tau"]))[0] for gx in GALS}

            def tot(p):
                s, t = math.exp(p[0]), math.exp(p[1])
                a0 = math.exp(p[2]) if free_a0 else hyp["a0"]
                return sum(T19.corr_data(gx.resid4(th[gx.name], spec, a0), chol(gx, s, t)) for gx in GALS)
            x0 = [math.log(hyp["sig"]), math.log(hyp["tau"])] + ([math.log(hyp["a0"])] if free_a0 else [])
            r = minimize(tot, x0, method="Nelder-Mead", options={"xatol": 1e-3, "fatol": 1e-2, "maxfev": 800})
            hyp["sig"], hyp["tau"] = math.exp(r.x[0]), math.exp(r.x[1])
            if free_a0:
                hyp["a0"] = math.exp(r.x[2])
            log(f"  {key} pass {it}: sigma {hyp['sig']:.4f} tau {hyp['tau']:.4f}" + (f" a0 {hyp['a0']:.4e}" if free_a0 else ""))
        if free_a0:
            hyp, a0_info = converge_a0(spec, key, hyp, th)
    per = {}
    for gx in GALS:
        ch = chol(gx, hyp["sig"], hyp["tau"])
        th, f = fit(gx, spec, hyp["a0"], ch)
        z, ok, at_b = laplace(f, th, gx, spec)
        per[gx.name] = {"m2lnZ": z, "m2lnP": f(th), "pd": ok, "at_bound": at_b, "theta": [float(t) for t in th]}
    out = {"hyp": hyp, "m2lnZ": sum(v["m2lnZ"] for v in per.values()), "n_hessian_pd": sum(v["pd"] for v in per.values()),
           "n_at_bound": sum(v["at_bound"] for v in per.values()), "_per": per}
    if free_a0 and fixed is None:
        lo, hi = R4["a0_prior_range"]
        out.update(a0_info)
        out["a0_sigma_ln"] = a0_info["a0_sigma_ln_profile"]
        out["a0_occam_m2lnZ"] = 2 * math.log(math.log(hi / lo) / (math.sqrt(2 * math.pi) * out["a0_sigma_ln"]))
    return out


def _job(args):
    key, fixed, tag = args
    t = time.time()
    r = run_spec(key, fixed)
    log(f"{tag}: -2lnZ {r['m2lnZ']:.1f} ({time.time() - t:.0f} s)")
    return tag, r


# ======================================================================= nested-sampling check (dynesty)
_TAB = None


def _tables():
    grid = np.arange(5.0, 12.5001, 0.002)
    lm = np.array([H16.log_m200_from_mstar(10 ** x) for x in grid])
    sm = np.array([H16.sigma_log_m(v) for v in lm])
    return grid, lm, sm


def nested4(gx, key, hyp, seed):
    import dynesty
    global _TAB
    if _TAB is None:
        _TAB = _tables()
    grid, lmt, smt = _TAB
    spec = SPECS[key]
    names = gx.layout(spec)
    bnd = gx.bounds4(spec)
    mu0 = [math.log10(gx.yd0), 1.0, gx.inc, LYB0, EFE_MU]
    w = [PRI["log_upsilon_dex"], gx.sD / gx.D, gx.sinc, LYB_W, EFE_SD]
    fixed_idx = [i for i, n in enumerate(names) if n in ("lyd", "fd", "inc", "lyb", "lge")]
    which = {"lyd": 0, "fd": 1, "inc": 2, "lyb": 3, "lge": 4}
    ch = chol(gx, hyp["sig"], hyp["tau"])

    def ptf(u):
        th = np.empty(len(u))
        for i in fixed_idx:
            j = which[names[i]]
            th[i] = T19.trunc_ppf(u[i], mu0[j], w[j], *bnd[i])
        if spec["kind"] == "halo":
            i_m, i_c = names.index("lm"), names.index("lc")
            lms = math.log10(gx.mstar4(th, spec))
            th[i_m] = T19.trunc_ppf(u[i_m], float(np.interp(lms, grid, lmt)), float(np.interp(lms, grid, smt)), *bnd[i_m])
            th[i_c] = T19.trunc_ppf(u[i_c], math.log10(H16.c200(th[i_m])), DMV["scatter_dex"], *bnd[i_c])
        return th

    def loglike(th):
        return -0.5 * T19.corr_data(gx.resid4(th, spec, hyp["a0"]), ch)

    s = dynesty.NestedSampler(loglike, ptf, len(names), nlive=300, sample="rslice", rstate=np.random.default_rng(seed))
    s.run_nested(dlogz=0.1, maxcall=4_000_000, print_progress=False)
    r = s.results
    lnmass = sum(math.log(norm.cdf((bnd[i][1] - mu0[which[names[i]]]) / w[which[names[i]]])
                          - norm.cdf((bnd[i][0] - mu0[which[names[i]]]) / w[which[names[i]]])) for i in fixed_idx)
    return {"m2lnZ_nested": -2 * (float(r.logz[-1]) + lnmass), "err": 2 * float(r.logzerr[-1]),
            "hit_maxcall": bool(np.sum(r.ncall) >= 4_000_000)}


def _njob(args):
    name, key, hyp, seed = args
    gx = next(g for g in GALS if g.name == name)
    t = time.time()
    r = nested4(gx, key, hyp, seed)
    r["seconds"] = round(time.time() - t, 1)
    log(f"nested {name} {key}: {r['m2lnZ_nested']:.1f} ({r['seconds']} s)")
    return name, key, r


# ======================================================================= analysis
def compare(res, a, b):
    """Sum over galaxies of -2 ln Z(a) - (-2 ln Z(b)); negative = a preferred. Bootstrap over galaxies."""
    names = sorted(res[a]["_per"])
    dz = np.array([res[a]["_per"][n]["m2lnZ"] - res[b]["_per"][n]["m2lnZ"] for n in names])
    rng = np.random.default_rng(SEED)
    boot = np.array([dz[rng.integers(0, len(dz), len(dz))].sum() for _ in range(10000)])
    return {"delta": r6(dz.sum()), "boot_95": [r6(np.percentile(boot, 2.5)), r6(np.percentile(boot, 97.5))],
            "n_gal_prefer_b": int((dz > 0).sum()), "_dz": {n: float(d) for n, d in zip(names, dz)}}


def strip(c):
    return {k: v for k, v in c.items() if not k.startswith("_")}


def check_against_round2():
    """At white noise, the round-4 code gives the round-2 residuals and priors (no bulge, no EFE, a0 fixed)."""
    gx = GALS[0]
    g2 = T18.Galaxy(gx.g, T18.read_errors()[gx.name], "M1")
    ok = True
    for key, model in (("mu2D_base", "mu2D_0.77"), ("DC14_base", "DC14")):
        th = np.array(g2.fit(model, 0.03))
        tot, _, d = g2.m2lnp(th, model, 0.03)
        d4 = gx.resid4(th, SPECS[key], SPECS[key].get("a0"))
        s2 = g2.sm ** 2 + 0.03 ** 2
        prior2 = tot - float(np.sum(d ** 2 / s2 + np.log(2 * math.pi * s2)))
        ok &= bool(np.allclose(d, d4, atol=1e-10)) and abs(prior2 - gx.prior4(th, SPECS[key])[0]) < 1e-8
    # EFE with a vanishing external field gives back the law without EFE
    th = np.array([math.log10(gx.yd0), 1.0, gx.inc, EFE_MU - 6 * EFE_SD - 3])
    for law in ("mu2D", "McGaugh"):
        spec = dict(SPECS["mu2D_full"], law=law, bulge=False)
        d_e = gx.resid4(th, spec, 0.9e-10)
        d_0 = gx.resid4(th[:3], dict(spec, efe=False), 0.9e-10)
        ok &= bool(np.max(np.abs(d_e - d_0)) < 2e-3)
    # closed form of Chae et al. (2020) for the simple law
    simple = lambda y: 0.5 + np.sqrt(0.25 + 1 / y)
    for e in (0.01, 0.1, 1.0):
        en = e * e / (1 + e)
        y = np.array([0.01, 0.3, 3.0])
        x1 = (y + en) * simple(y + en) - en * simple(np.array([en]))[0]
        ae = e * (1 + e / 2) / (1 + e)
        x2 = y * (0.5 - ae / y + np.sqrt((0.5 - ae / y) ** 2 + (1 + e) / y))
        ok &= bool(np.allclose(x1, x2, rtol=1e-10))
    return ok


def run():
    global GALS
    from multiprocessing import get_context
    GALS = galaxies()
    names = [gx.name for gx in GALS]
    checks = check_against_round2()
    log(f"{len(GALS)} galaxies, {sum(gx.bulge for gx in GALS)} with a bulge; code checks: {checks}")
    ctx = get_context("fork")
    with ctx.Pool(2) as pool:
        res = dict(pool.imap_unordered(_job, [(k, None, k) for k in SPECS]))
    log("main runs done")
    ctrl_sets = {"sigma_tau_of_mu2D": {"sig": res["mu2D_full"]["hyp"]["sig"], "tau": res["mu2D_full"]["hyp"]["tau"]},
                 "sigma_tau_of_DC14": {"sig": res["DC14_bulge"]["hyp"]["sig"], "tau": res["DC14_bulge"]["hyp"]["tau"]}}
    final = ("mu2D_full", "McGaugh_full", "DC14_bulge", "coreNFW_bulge", "NFW_bulge")
    jobs = []
    for cname, cs in ctrl_sets.items():
        for k in final:
            fx = dict(cs, a0=res[k]["hyp"]["a0"]) if SPECS[k]["kind"] == "mond" else dict(cs)
            jobs.append((k, fx, f"{cname}|{k}"))
    with ctx.Pool(2) as pool:
        ctrl = dict(pool.imap_unordered(_job, jobs))
    log("controls done")
    ten = EXTREME + MEDIAN
    njobs = [(n, k, res[k]["hyp"], SEED + 300 + 2 * i + j) for i, n in enumerate(ten) for j, k in enumerate(("mu2D_full", "coreNFW_bulge"))]
    with ctx.Pool(2) as pool:
        nres = list(pool.imap_unordered(_njob, njobs))
    log("nested done")
    return analyse(res, ctrl, ctrl_sets, nres, names, checks)


def analyse(res, ctrl, ctrl_sets, nres, names, checks):
    best = min(("mu2D_full", "McGaugh_full"), key=lambda k: res[k]["m2lnZ"])
    C = {
        "DC14_vs_mu2D": compare(res, "DC14_bulge", "mu2D_full"),
        "coreNFW_vs_mu2D": compare(res, "coreNFW_bulge", "mu2D_full"),
        "NFW_vs_mu2D": compare(res, "NFW_bulge", "mu2D_full"),
        "McGaugh_vs_mu2D": compare(res, "McGaugh_full", "mu2D_full"),
        "coreNFW_vs_DC14": compare(res, "coreNFW_bulge", "DC14_bulge"),
        "DC14_vs_best_mond": compare(res, "DC14_bulge", best),
        "coreNFW_vs_best_mond": compare(res, "coreNFW_bulge", best),
        "base_DC14_vs_mu2D": compare(res, "DC14_base", "mu2D_base"),
        "bulge_DC14_vs_mu2D": compare(res, "DC14_bulge", "mu2D_bulge"),
        "a0_DC14_vs_mu2D": compare(res, "DC14_bulge", "mu2D_bulge_a0"),
    }
    ladder = {"baseline_round3": C["base_DC14_vs_mu2D"]["delta"], "after_bulge": C["bulge_DC14_vs_mu2D"]["delta"],
              "after_a0": C["a0_DC14_vs_mu2D"]["delta"], "after_efe": C["DC14_vs_mu2D"]["delta"]}
    steps = {"bulge": r6(ladder["after_bulge"] - ladder["baseline_round3"]), "a0": r6(ladder["after_a0"] - ladder["after_bulge"]),
             "efe": r6(ladder["after_efe"] - ladder["after_a0"])}
    # the 5 extreme galaxies, one by one
    err = T18.read_errors()
    ext = {}
    for n in EXTREME:
        gx = next(g for g in GALS if g.name == n)
        lge = res["mu2D_full"]["_per"][n]["theta"][gx.layout(SPECS["mu2D_full"]).index("lge")]
        ext[n] = {"inclination": err[n]["inc"], "bulge": gx.bulge, "v_max": r6(float(gx.v.max())), "v_last": r6(float(gx.v[-1])),
                  "delta_baseline": r6(C["base_DC14_vs_mu2D"]["_dz"][n]), "delta_after_bulge": r6(C["bulge_DC14_vs_mu2D"]["_dz"][n]),
                  "delta_after_a0": r6(C["a0_DC14_vs_mu2D"]["_dz"][n]), "delta_after_efe": r6(C["DC14_vs_mu2D"]["_dz"][n]),
                  "coreNFW_vs_mu2D": r6(C["coreNFW_vs_mu2D"]["_dz"][n]), "efe_log_gext_map": r6(lge)}
    # external field: galaxies where it helps
    gain = {n: res["mu2D_bulge_a0"]["_per"][n]["m2lnZ"] - res["mu2D_full"]["_per"][n]["m2lnZ"] for n in names}
    lges = [res["mu2D_full"]["_per"][n]["theta"][-1] for n in names]
    efe = {"n_gal_gain_gt_2": int(sum(v > 2 for v in gain.values())), "n_gal_loss_gt_2": int(sum(v < -2 for v in gain.values())),
           "largest_gains": [[n, r6(v)] for n, v in sorted(gain.items(), key=lambda x: -x[1])[:5]],
           "median_log_gext_map": r6(float(np.median(lges)))}
    # controls
    controls = {}
    for cname in ctrl_sets:
        cr = {k.split("|")[1]: v for k, v in ctrl.items() if k.startswith(cname)}
        bm = min(("mu2D_full", "McGaugh_full"), key=lambda k: cr[k]["m2lnZ"])
        controls[cname] = {"sigma": r6(ctrl_sets[cname]["sig"]), "tau": r6(ctrl_sets[cname]["tau"]),
                           "m2lnZ": {k: r6(v["m2lnZ"]) for k, v in cr.items()},
                           "DC14_vs_mu2D": strip(compare(cr, "DC14_bulge", "mu2D_full")),
                           "coreNFW_vs_mu2D": strip(compare(cr, "coreNFW_bulge", "mu2D_full")),
                           "DC14_vs_best_mond": strip(compare(cr, "DC14_bulge", bm)),
                           "coreNFW_vs_best_mond": strip(compare(cr, "coreNFW_bulge", bm))}
    # nested check
    nested = {}
    for n, k, r in nres:
        nested.setdefault(n, {})[k] = {"laplace": r6(res[k]["_per"][n]["m2lnZ"]), "nested": r6(r["m2lnZ_nested"]),
                                       "err": r6(r["err"]), "hit_maxcall": r["hit_maxcall"], "seconds": r["seconds"]}
    sums = {k: {"laplace": r6(sum(nested[n][k]["laplace"] for n in nested)), "nested": r6(sum(nested[n][k]["nested"] for n in nested))}
            for k in ("mu2D_full", "coreNFW_bulge")}
    for k in sums:
        sums[k]["relative_difference"] = r6(abs(sums[k]["nested"] - sums[k]["laplace"]) / abs(sums[k]["laplace"]))
    same_sign = int(sum(np.sign(nested[n]["coreNFW_bulge"]["laplace"] - nested[n]["mu2D_full"]["laplace"])
                        == np.sign(nested[n]["coreNFW_bulge"]["nested"] - nested[n]["mu2D_full"]["nested"]) for n in nested))
    # verdicts T1-T8 (section 8)
    d, ci, ng = C["DC14_vs_mu2D"]["delta"], C["DC14_vs_mu2D"]["boot_95"], C["DC14_vs_mu2D"]["n_gal_prefer_b"]
    dcore = C["coreNFW_vs_mu2D"]["delta"]
    recov = 0
    for n in EXTREME:
        b0, b3 = ext[n]["delta_baseline"], ext[n]["delta_after_efe"]
        if b0 < 0 and (b3 - b0) > 0.5 * (-b0):
            recov += 1
    ctl_ok = all(controls[c]["DC14_vs_mu2D"]["boot_95"][1] < 0 for c in controls)
    verdicts = {
        "T1_delta_-380_-160_and_17_23_gal": bool(-380 <= d <= -160 and 17 <= ng <= 23),
        "T2_ci_below_0": bool(ci[1] < 0),
        "T3_steps": bool(5 <= steps["bulge"] <= 40 and abs(steps["a0"]) < 15 and 20 <= steps["efe"] <= 80),
        "T4_mcgaugh_mu2d_within_30": bool(abs(C["McGaugh_vs_mu2D"]["delta"]) < 30),
        "T5_corenfw_-280_-20_and_worse_than_dc14": bool(-280 <= dcore <= -20 and C["coreNFW_vs_DC14"]["delta"] > 0),
        "T6_controls_ci_below_0": bool(ctl_ok),
        "T7_at_most_2_of_5_recover_half": bool(recov <= 2), "T7_n_recovered": recov,
        "T8_nested": bool(all(sums[k]["relative_difference"] < 0.02 for k in sums) and same_sign >= 9),
    }
    # Gemini's bets and rules (his message of round 4)
    gem = {"G1_delta_-310_-70_and_20_26_gal": bool(-310 <= d <= -70 and 20 <= ng <= 26),
           "G2_corenfw_-260_+20": bool(-260 <= dcore <= 20)}
    cv = C["coreNFW_vs_mu2D"]
    if d <= -150 and ci[1] < 0 and dcore <= -150 and cv["boot_95"][1] < 0:
        gem["rule"] = "hybrid 14 -> 11, particle 78 -> 81"
    elif d >= 0 and dcore > 0:
        gem["rule"] = "hybrid 14 -> 18, particle 78 -> 74"
    else:
        # third clause, read as every case the first two leave out
        gem["rule"] = "hybrid -1" if (ci[1] < 0 and cv["boot_95"][1] < 0) else "no change (an interval crosses 0)"
    # my rules (section 8)
    db, cib = C["DC14_vs_best_mond"]["delta"], C["DC14_vs_best_mond"]["boot_95"]
    cb, cicb = C["coreNFW_vs_best_mond"]["delta"], C["coreNFW_vs_best_mond"]["boot_95"]
    ctl_strict = all(controls[c][x]["boot_95"][1] < 0 for c in controls for x in ("DC14_vs_best_mond", "coreNFW_vs_best_mond"))
    if (cib[0] <= 0 <= cib[1] or db >= 0) and cb > 0:
        mine = "hybrid 12 -> 16, particle 78 -> 74"
    elif db <= -150 and cib[1] < 0 and cb <= -150 and cicb[1] < 0 and ctl_strict:
        mine = "hybrid 12 -> 10, particle 78 -> 80"
    else:
        mine = "no change (78 / 12)"
    models = {k: {"m2lnZ": r6(v["m2lnZ"]), "sigma": r6(v["hyp"]["sig"]), "tau": r6(v["hyp"]["tau"]),
                  "a0": (r6(v["hyp"]["a0"]) if SPECS[k]["kind"] == "mond" else None), "n_hessian_pd": v["n_hessian_pd"],
                  "n_at_bound": v["n_at_bound"],
                  **({"a0_occam_m2lnZ": r6(v["a0_occam_m2lnZ"]), "a0_sigma_ln": r6(v["a0_sigma_ln"]),
                      "a0_after_3_passes": r6(v["a0_after_3_passes"]), "m2lnP_after_3_passes": r6(v["m2lnP_after_3_passes"]),
                      "m2lnP_profile_min": r6(v["m2lnP_profile_min"])} if "a0_occam_m2lnZ" in v else {})} for k, v in res.items()}
    return {"code_checks_pass": checks, "n_galaxies": len(names), "n_with_bulge": sum(gx.bulge for gx in GALS),
            "best_mond_law": best, "models": models, "comparisons": {k: strip(v) for k, v in C.items()},
            "ladder": ladder, "ladder_steps": steps, "extreme_galaxies": ext, "external_field": efe, "controls": controls,
            "nested_check": {"galaxies": nested, "sums": sums, "same_sign_coreNFW_vs_mu2D": same_sign},
            "verdicts": verdicts, "gemini": gem, "update_mine": mine,
            "round3_reference_k2": {"mu2D": -5322.97, "DC14": -5653.86}}


def main():
    out = run()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(json.dumps({k: out[k] for k in ("models", "ladder", "ladder_steps", "verdicts", "gemini", "update_mine")}, indent=1))
    log(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
