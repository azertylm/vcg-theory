"""
16_lcdm_halos_sparc_v44.py
--------------------------
Note V51, calculation 1: LambdaCDM halos on the 62 SPARC galaxies of the frozen amendment-B control.

AI-assisted calculations, not peer-reviewed. Do not use python -I.
Same data, same fixed M/L rules (M1, M2a), same log-g residuals, same sigma_int calibration and same -2 ln L
as scripts/11_run_v41_independent.py, which is imported without modification.

  L0  g = g_bar + g_NFW(r), no free parameter per galaxy. M200 from the Moster, Naab and White (2013) stellar-to-halo
      relation, inverted at M* = Y_d L_disk + Y_b L_bulge; c200 from Dutton and Maccio (2014); no baryonic feedback.
  L1  Same, but log10 M200 fitted galaxy by galaxy (62 parameters), c200 kept on the relation.
  The MOND-type laws of script 11 are recomputed and checked against results/v41b_control.json.
  The predictions P1-P5 were committed before this script was written (docs/NOTE_V51_TOUR_01_PARIS_DE_DEPART.md, e412c4c).
  Added after seeing P1-P5 (exploratory, labelled as such): one free parameter per galaxy for every theory.
  L2  NFW with log M200 free but with the LambdaCDM prior: Gaussian around the abundance-matching value, width
      0.15 dex (Moster scatter in log M*) divided by the local slope d log M*/d log M.
  Mf  McGaugh or mu2D with log Y_disk free per galaxy, no prior (counterpart of L1).
  Mp  McGaugh or mu2D with log Y_disk free and a Gaussian prior of 0.1 dex around the rule value (counterpart of L2).

Usage: python scripts/16_lcdm_halos_sparc_v44.py   (about 10 s; writes results/lcdm_halos_sparc_v44.json)
"""
import importlib.util
import json
import math
import os

import numpy as np
import yaml
from scipy.optimize import brentq, minimize_scalar

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "lcdm_halos_sparc_v44.json")
G_KPC = 4.300917270e-6           # kpc (km/s)^2 / Msun
MPC_KM = 3.0856775814913673e19

with open(os.path.join(BASE, "constants.yaml"), encoding="utf-8") as _f:
    CONST = yaml.safe_load(_f)
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as _f:
    LIT = yaml.safe_load(_f)
MO, DM = LIT["moster2013"], LIT["duttonmaccio2014"]
H0 = CONST["v40_2"]["h0_km_s_mpc"]
H = H0 / 100.0
RHO_C = 3 * (H0 / 1e3) ** 2 / (8 * math.pi * G_KPC)      # Msun / kpc^3  (H0 in km/s/kpc)


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


E11 = _module("run_v41", "11_run_v41_independent.py")     # frozen V41 engine, imported only


def r6(v):
    if isinstance(v, dict):
        return {str(k): r6(x) for k, x in v.items()}
    if isinstance(v, (list, tuple, np.ndarray)):
        return [r6(x) for x in v]
    if isinstance(v, (bool, np.bool_)):
        return bool(v)
    if isinstance(v, (int, np.integer)):
        return int(v)
    if isinstance(v, (float, np.floating)):
        return float(f"{float(v):.6g}")
    return v


# ======================================================================= halos
def mstar_over_mhalo(log_m):
    x = 10 ** (log_m - MO["log10_M1"])
    return 2 * MO["N"] / (x ** -MO["beta"] + x ** MO["gamma"])


def log_m200_from_mstar(mstar):
    """Inverse of the Moster relation (monotonic over 6 < log M < 18)."""
    f = lambda lm: math.log10(mstar_over_mhalo(lm) * 10 ** lm) - math.log10(mstar)
    return brentq(f, 6.0, 18.0)


def c200(log_m):
    return 10 ** (DM["a"] + DM["b"] * (log_m + math.log10(H) - 12.0))


def v2_nfw(r, log_m):
    m200 = 10 ** log_m
    r200 = (3 * m200 / (4 * math.pi * 200 * RHO_C)) ** (1 / 3)
    c = c200(log_m)
    mu = lambda s: np.log1p(s) - s / (1 + s)
    s = np.asarray(r) * c / r200
    return G_KPC * m200 * mu(s) / mu(c) / np.asarray(r)


def l_bulge(g):
    """Bulge luminosity (1e9 Lsun) from V_bul at the last point (Y_b = 1 in the rotmod files)."""
    return float(g["Vb"][-1] ** 2 * g["R"][-1] / G_KPC / 1e9)


def mstar(g, rule):
    yd, yb = E11.upsilon(g, rule)
    lb = min(l_bulge(g), g["L"])
    return (yd * (g["L"] - lb) + yb * lb) * 1e9


def residuals_lcdm(g, rule, log_m=None):
    """Same mask and errors as E11.residuals; model g_bar + g_NFW."""
    yd, yb = E11.upsilon(g, rule)
    vb2 = g["Vg"] * np.abs(g["Vg"]) + yd * g["Vd"] ** 2 + yb * g["Vb"] ** 2
    k = vb2 > 0
    lm = log_m200_from_mstar(mstar(g, rule)) if log_m is None else log_m
    r = g["R"][k]
    gbar = vb2[k] * 1e6 / (r * E11.KPC)
    gmod = (vb2[k] + v2_nfw(r, lm)) * 1e6 / (r * E11.KPC)
    gobs = g["V"][k] ** 2 * 1e6 / (r * E11.KPC)
    d = np.log10(gobs) - np.log10(gmod)
    sm = 2 * g["eV"][k] / (g["V"][k] * E11.LN10)
    return d, sm, gbar, r, gmod


# ======================================================================= likelihood (as in script 11)
def calibrate(d, sm):
    f = lambda s: np.sum(d ** 2 / (sm ** 2 + s ** 2)) / (len(d) - 1) - 1.0
    return float(brentq(f, 1e-4, 1.0)) if f(1e-4) > 0 else 0.0


def metrics(D, SM, means):
    d, sm = np.concatenate(D), np.concatenate(SM)
    s = calibrate(d, sm)
    s2 = sm ** 2 + s ** 2
    return {"n_pts": int(len(d)), "sigma_int": s, "rms": float(np.sqrt(np.mean(d ** 2))),
            "bias": float(np.mean(means)), "m2lnL": float(np.sum(d ** 2 / s2 + np.log(2 * math.pi * s2)))}


def score_mond(gals, rule, model):
    D, SM, means = [], [], []
    for g in gals:
        d, sm, _ = E11.residuals(g, rule, model)
        D.append(d); SM.append(sm); means.append(d.mean())
    return metrics(D, SM, means)


def fit_l1(gals, rule, n_iter=4):
    s = 0.12
    best = {}
    for _ in range(n_iter):
        for g in gals:
            def cost(lm):
                d, sm, *_ = residuals_lcdm(g, rule, lm)
                return float(np.sum(d ** 2 / (sm ** 2 + s ** 2)))
            best[g["name"]] = minimize_scalar(cost, bounds=(7.0, 14.5), method="bounded", options={"xatol": 1e-5}).x
        d = np.concatenate([residuals_lcdm(g, rule, best[g["name"]])[0] for g in gals])
        sm = np.concatenate([residuals_lcdm(g, rule, best[g["name"]])[1] for g in gals])
        s = calibrate(d, sm)
    return best


def sigma_log_m(lm):
    """Width of log M200 at fixed M*: Moster scatter in log M* over the local slope."""
    e = 1e-3
    lms = lambda x: math.log10(mstar_over_mhalo(x)) + x
    return MO["scatter_dex"] / ((lms(lm + e) - lms(lm - e)) / (2 * e))


def residuals_mond_free(g, rule, model, log_yd):
    """E11.residuals with the disk M/L replaced by 10**log_yd (same points as the rule's default M/L)."""
    yd0, yb = E11.upsilon(g, rule)
    k = (g["Vg"] * np.abs(g["Vg"]) + yd0 * g["Vd"] ** 2 + yb * g["Vb"] ** 2) > 0
    vb2 = g["Vg"] * np.abs(g["Vg"]) + 10 ** log_yd * g["Vd"] ** 2 + yb * g["Vb"] ** 2
    vb2 = np.maximum(vb2[k], 1e-6 * np.max(np.abs(vb2[k])))
    r = g["R"][k]
    gbar = vb2 * 1e6 / (r * E11.KPC)
    gobs = g["V"][k] ** 2 * 1e6 / (r * E11.KPC)
    nu, a0 = E11.MODELS[model]
    d = np.log10(gobs) - np.log10(gbar * nu(gbar / a0))
    sm = 2 * g["eV"][k] / (g["V"][k] * E11.LN10)
    return d, sm


def fit_per_galaxy(gals, resid, bounds, prior=None, n_iter=4):
    """One parameter per galaxy, sigma_int recalibrated between passes. prior(g, p) -> (centre, width) or None.
    Returns (best parameters, metrics with -2 ln L including the prior terms)."""
    s = 0.12
    best = {}
    for _ in range(n_iter):
        for g in gals:
            pr = prior(g) if prior else None

            def cost(p):
                d, sm = resid(g, p)[:2]
                c = float(np.sum(d ** 2 / (sm ** 2 + s ** 2)))
                return c + (((p - pr[0]) / pr[1]) ** 2 if pr else 0.0)
            best[g["name"]] = minimize_scalar(cost, bounds=bounds, method="bounded", options={"xatol": 1e-5}).x
        D = [resid(g, best[g["name"]])[0] for g in gals]
        SM = [resid(g, best[g["name"]])[1] for g in gals]
        s = calibrate(np.concatenate(D), np.concatenate(SM))
    m = metrics(D, SM, [d.mean() for d in D])
    pen = 0.0
    if prior:
        for g in gals:
            c, w = prior(g)
            pen += ((best[g["name"]] - c) / w) ** 2 + math.log(2 * math.pi * w ** 2)
    m["prior_term"] = pen
    m["m2lnL_with_prior"] = m["m2lnL"] + pen
    m["n_free"] = len(gals)
    return best, m


def binned(gbar, d, edges):
    out = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        k = (np.log10(gbar) >= lo) & (np.log10(gbar) < hi)
        out.append({"log_gbar": [lo, hi], "n": int(k.sum()), "mean_residual": float(d[k].mean()) if k.sum() else None})
    return out


def score_rule(gals, rule):
    res = {}
    # LambdaCDM, zero parameter per galaxy
    D, SM, means, GB, inner, rows, rar_dev = [], [], [], [], [], [], []
    mcg_nu, mcg_a0 = E11.MODELS["McGaugh_1.062"]
    for g in gals:
        ms = mstar(g, rule)
        lm = log_m200_from_mstar(ms)
        d, sm, gbar, r, gmod = residuals_lcdm(g, rule, lm)
        D.append(d); SM.append(sm); means.append(d.mean()); GB.append(gbar)
        rar_dev.append(np.log10(gmod) - np.log10(gbar * mcg_nu(gbar / mcg_a0)))
        if ms < 1e9:
            inner.append(d[r < 2 * g["Rd"]])
        rows.append({"name": g["name"], "log_mstar": math.log10(ms), "log_m200_am": lm, "c200": c200(lm),
                     "mean_residual": float(d.mean())})
    l0 = metrics(D, SM, means)
    d_all, gb_all = np.concatenate(D), np.concatenate(GB)
    inner = np.concatenate(inner) if inner else np.array([])
    l0["inner_low_mass_mean_residual"] = float(inner.mean()) if len(inner) else None
    l0["inner_low_mass_n_pts"] = int(len(inner))
    l0["n_gal_mstar_below_1e9"] = int(sum(1 for x in rows if x["log_mstar"] < 9))
    l0["residual_vs_log_gbar"] = binned(gb_all, d_all, [-12.5, -11.5, -11.0, -10.5, -10.0, -9.5, -9.0, -8.0])
    dev = np.concatenate(rar_dev)
    l0["predicted_rar_minus_mcgaugh"] = {"mean": float(dev.mean()), "std": float(dev.std()),
                                         "binned": binned(gb_all, dev, [-12.5, -11.5, -11.0, -10.5, -10.0, -9.5, -9.0, -8.0])}
    res["L0_NFW_abundance_matching"] = l0
    # LambdaCDM, halo mass free per galaxy
    best = fit_l1(gals, rule)
    D1, SM1, means1, off = [], [], [], []
    for g, row in zip(gals, rows):
        d, sm, *_ = residuals_lcdm(g, rule, best[g["name"]])
        D1.append(d); SM1.append(sm); means1.append(d.mean())
        off.append(best[g["name"]] - row["log_m200_am"])
        row["log_m200_fit"] = best[g["name"]]
    l1 = metrics(D1, SM1, means1)
    off = np.array(off)
    lowm = np.array([x["log_mstar"] < 9 for x in rows])
    l1.update({"n_free": len(gals), "bic_penalty": len(gals) * math.log(l1["n_pts"]),
               "fit_minus_am_log_m200": {"median": float(np.median(off)), "median_mstar_below_1e9": float(np.median(off[lowm])),
                                         "median_mstar_above_1e9": float(np.median(off[~lowm]))},
               "n_at_lower_bound": int(sum(1 for v in best.values() if v < 7.01))})
    res["L1_NFW_free_halo_mass"] = l1
    # MOND-type laws (checked against the frozen control)
    for m in ("McGaugh_1.062", "mu2D_0.77", "MOND_simple_1.20"):
        res[m] = score_mond(gals, rule, m)
    ref = res["McGaugh_1.062"]["m2lnL"]
    for m in res:
        res[m]["delta_m2lnL_vs_McGaugh"] = res[m]["m2lnL"] - ref
    # ---- added after P1-P5 (exploratory): one free parameter per galaxy for every theory
    am = {g["name"]: log_m200_from_mstar(mstar(g, rule)) for g in gals}
    lcdm_prior = lambda g: (am[g["name"]], sigma_log_m(am[g["name"]]))
    best2, l2 = fit_per_galaxy(gals, lambda g, p: residuals_lcdm(g, rule, p), (7.0, 14.5), lcdm_prior)
    pulls = np.array([(best2[n] - am[n]) / sigma_log_m(am[n]) for n in am])
    l2["prior_pull_rms"] = float(np.sqrt(np.mean(pulls ** 2)))
    l2["n_pull_beyond_3"] = int(np.sum(np.abs(pulls) > 3))
    l2["prior_width_dex_range"] = [float(min(sigma_log_m(v) for v in am.values())), float(max(sigma_log_m(v) for v in am.values()))]
    res["L2_NFW_with_LCDM_prior"] = l2
    for m in ("McGaugh_1.062", "mu2D_0.77"):
        y0 = {g["name"]: math.log10(E11.upsilon(g, rule)[0]) for g in gals}
        _, mf = fit_per_galaxy(gals, lambda g, p, m=m: residuals_mond_free(g, rule, m, p), (-1.5, 0.7))
        bp, mp = fit_per_galaxy(gals, lambda g, p, m=m: residuals_mond_free(g, rule, m, p), (-1.5, 0.7),
                                lambda g: (y0[g["name"]], 0.1))
        mp["n_yd_beyond_0.3_dex"] = int(sum(abs(bp[n] - y0[n]) > 0.3 for n in y0))
        res[f"Mf_{m}_free_Yd"] = mf
        res[f"Mp_{m}_Yd_prior_0.1dex"] = mp
    l1 = res["L1_NFW_free_halo_mass"]
    res["fair_comparison"] = {
        "free_no_prior_L1_minus_McGaugh_free_Yd": l1["m2lnL"] - res["Mf_McGaugh_1.062_free_Yd"]["m2lnL"],
        "free_no_prior_L1_minus_mu2D_free_Yd": l1["m2lnL"] - res["Mf_mu2D_0.77_free_Yd"]["m2lnL"],
        "with_prior_L2_minus_McGaugh_prior": l2["m2lnL_with_prior"] - res["Mp_McGaugh_1.062_Yd_prior_0.1dex"]["m2lnL_with_prior"],
        "with_prior_L2_minus_mu2D_prior": l2["m2lnL_with_prior"] - res["Mp_mu2D_0.77_Yd_prior_0.1dex"]["m2lnL_with_prior"],
        "sign": "negative = LambdaCDM halo better",
    }
    res["_galaxies"] = rows
    return res


def run():
    gals = E11.sparc_control()
    with open(os.path.join(BASE, "results", "v41b_control.json"), encoding="utf-8") as f:
        ctrl = json.load(f)
    out = {"script": "scripts/16_lcdm_halos_sparc_v44.py", "literature": "data/literature/paris_v44.yaml",
           "predictions_commit": "e412c4c", "n_gal": len(gals), "h": H, "rho_crit_msun_kpc3": RHO_C}
    for rule in ("M1", "M2a"):
        res = score_rule(gals, rule)
        frozen = ctrl[rule]["reference_point_metrics"]["McGaugh_1.062"]["m2lnL"]
        res["check_mcgaugh_vs_frozen_control"] = res["McGaugh_1.062"]["m2lnL"] - frozen
        res["H_B_frozen_control_delta_vs_McGaugh"] = ctrl[rule]["H_B"]["m2lnL"] - frozen
        out[rule] = res
    m1, m2 = out["M1"], out["M2a"]
    l0, l1 = m1["L0_NFW_abundance_matching"], m1["L1_NFW_free_halo_mass"]
    out["verdicts"] = {
        "P1_L0_worse_than_McGaugh_by_100_both_rules": m1["L0_NFW_abundance_matching"]["delta_m2lnL_vs_McGaugh"] > 100
        and m2["L0_NFW_abundance_matching"]["delta_m2lnL_vs_McGaugh"] > 100,
        "P2_L0_rms_at_least_0.16_M1": l0["rms"] >= 0.16,
        "P3_inner_low_mass_residual_below_minus_0.1_M1": (l0["inner_low_mass_mean_residual"] or 0) < -0.1,
        "P4_L1_raw_worse_than_McGaugh_M1": l1["delta_m2lnL_vs_McGaugh"] > 0,
        "P5_L1_with_BIC_worse_than_McGaugh_M1": l1["delta_m2lnL_vs_McGaugh"] + l1["bic_penalty"] > 0,
    }
    return r6(out)


def main():
    out = run()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
        f.write("\n")
    for rule in ("M1", "M2a"):
        r = out[rule]
        print(f"[{rule}] controle McGaugh vs gele : {r['check_mcgaugh_vs_frozen_control']:+.2e}")
        for m in ("L0_NFW_abundance_matching", "L1_NFW_free_halo_mass", "McGaugh_1.062", "mu2D_0.77", "MOND_simple_1.20",
                  "L2_NFW_with_LCDM_prior", "Mf_McGaugh_1.062_free_Yd", "Mf_mu2D_0.77_free_Yd",
                  "Mp_McGaugh_1.062_Yd_prior_0.1dex", "Mp_mu2D_0.77_Yd_prior_0.1dex"):
            x = r[m]
            extra = f"  (avec prior {x['m2lnL_with_prior']:.1f})" if "m2lnL_with_prior" in x else ""
            print(f"  {m:34s} rms {x['rms']:.4f}  sigma_int {x['sigma_int']:.4f}  -2lnL {x['m2lnL']:9.1f}{extra}")
        print("  comparaison equitable :", r["fair_comparison"])
    print("verdicts :", out["verdicts"])
    print(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
