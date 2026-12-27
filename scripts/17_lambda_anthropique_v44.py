"""
17_lambda_anthropique_v44.py
----------------------------
Note V51, calculation 2: Weinberg's anthropic argument for Lambda (Weinberg 1987; Martel, Shapiro and Weinberg 1998).

AI-assisted calculations, not peer-reviewed. Do not use python -I.
Flat prior on rho_Lambda >= 0. The number of observers is taken proportional to the fraction of matter that ends
up in haloes of galactic mass M (asymptotic Press-Schechter, f = erfc(delta_c / (sqrt(2) sigma_inf))). The early
universe (matter, fluctuations) is ours; only rho_Lambda = x rho_obs changes. Then sigma_inf scales as x^(-1/3).
Output: P(rho_Lambda <= rho_obs), and the median of x.
Also: the rough DESI scaling used for the DESI bet of the note.
The prediction P6 was committed before this script was written (docs/NOTE_V51_TOUR_01_PARIS_DE_DEPART.md, e412c4c).

Usage: python scripts/17_lambda_anthropique_v44.py   (a few seconds; writes results/lambda_anthropique_v44.json)
"""
import json
import math
import os

import numpy as np
import yaml
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import erfc, gamma
from scipy.stats import chi2, norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "lambda_anthropique_v44.json")
MPC = 3.0856775814913673e22

with open(os.path.join(BASE, "constants.yaml"), encoding="utf-8") as _f:
    CONST = yaml.safe_load(_f)
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as _f:
    LIT = yaml.safe_load(_f)
with open(os.path.join(BASE, "data", "literature", "dark_sector_2026.yaml"), encoding="utf-8") as _f:
    LIT43 = yaml.safe_load(_f)

H0 = CONST["v40_2"]["h0_km_s_mpc"]
H = H0 / 100
OMEGA_L = (CONST["reference_systems"]["h_lambda_s1"] / (H0 * 1e3 / MPC)) ** 2
OMEGA_M = 1.0 - OMEGA_L
OMEGA_B = LIT43["cosmology"]["omega_b_h2"] / H ** 2
SIGMA8, NS = LIT["planck2018"]["sigma8"], LIT["planck2018"]["n_s"]
MASSES = (1.0e+10, 1.0e+11, 1.0e+12, 1.0e+13)      # Msun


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


# ======================================================================= growth (matter + Lambda)
def growth(a, om=OMEGA_M, ol=OMEGA_L):
    """Linear growth normalised to D -> a at early times."""
    e = lambda x: math.sqrt(om / x ** 3 + ol)
    integral = quad(lambda x: 1.0 / (x * e(x)) ** 3, 0, a, limit=200)[0]
    return 2.5 * om * e(a) * integral


def growth_inf(om=OMEGA_M, ol=OMEGA_L):
    integral = quad(lambda x: 1.0 / (x * math.sqrt(om / x ** 3 + ol)) ** 3, 0, np.inf, limit=400)[0]
    return 2.5 * om * math.sqrt(ol) * integral


# ======================================================================= sigma(M) with colossus
def sigma_today(masses):
    from colossus.cosmology import cosmology
    from colossus.lss import peaks
    cosmo = cosmology.setCosmology("v44", {"flat": True, "H0": H0, "Om0": OMEGA_M, "Ob0": OMEGA_B,
                                           "sigma8": SIGMA8, "ns": NS, "relspecies": False}, persistence="")
    out = {}
    for m in masses:
        r = peaks.lagrangianR(m * H)                  # Mpc/h, mass in Msun/h
        out[m] = float(cosmo.sigma(r, 0.0))
    return out, float(cosmo.sigma(8.0, 0.0))


def anthropic(sigma_inf_obs, delta_c):
    k = delta_c / (math.sqrt(2) * sigma_inf_obs)
    norm_ = 1.0 / (k ** 3 * math.sqrt(math.pi))       # integral of erfc(k x^(1/3)) over x in [0, inf)
    cdf = lambda x: quad(lambda t: erfc(k * t ** (1 / 3)), 0, x, limit=200)[0] / norm_
    p_obs = cdf(1.0)
    x_med = brentq(lambda x: cdf(x) - 0.5, 1e-3, 1e4)
    x_90 = brentq(lambda x: cdf(x) - 0.9, 1e-3, 1e5)
    return {"k": k, "p_rho_le_obs": p_obs, "x_median": x_med, "x_90": x_90,
            "collapsed_fraction_obs": float(erfc(k)), "check_norm": quad(lambda t: erfc(k * t ** (1 / 3)), 0, np.inf, limit=400)[0] / norm_}


def run():
    d0, dinf = growth(1.0), growth_inf()
    sig, s8 = sigma_today(MASSES)
    rows = {}
    for m in MASSES:
        s_inf = sig[m] * dinf / d0
        rows[f"{m:.0e}"] = {"sigma_z0": sig[m], "sigma_inf_obs": s_inf,
                            "delta_c_1.686": anthropic(s_inf, LIT["collapse"]["delta_c"]),
                            "delta_c_1.63": anthropic(s_inf, LIT["collapse"]["delta_c_low"])}
    p_main = [rows[f"{m:.0e}"]["delta_c_1.686"]["p_rho_le_obs"] for m in (1.0e+11, 1.0e+12, 1.0e+13)]
    de = LIT["desi"]
    real = de["dr2_bao_cmb_sigma"] * math.sqrt(de["final_years"] / de["dr2_years"])
    null_median = float(norm.isf(chi2.sf(chi2.median(2), 2) / 2))
    return r6({
        "script": "scripts/17_lambda_anthropique_v44.py", "predictions_commit": "e412c4c",
        "cosmology": {"H0": H0, "Omega_m": OMEGA_M, "Omega_Lambda": OMEGA_L, "Omega_b": OMEGA_B, "sigma8_input": SIGMA8,
                      "sigma8_check": s8, "n_s": NS},
        "growth": {"D0_over_a": d0, "D_inf": dinf, "D_inf_over_D0": dinf / d0,
                   "D_inf_analytic": 2.5 / 3 * gamma(5 / 6) * gamma(2 / 3) / gamma(1.5) * (OMEGA_M / OMEGA_L) ** (1 / 3)},
        "by_mass_msun": rows,
        "P6_between_3_and_25_percent_1e11_to_1e13": all(0.03 <= p <= 0.25 for p in p_main),
        "P6_range": [min(p_main), max(p_main)],
        "desi_scaling": {"if_real_final_bao_cmb_sigma": real, "if_fluctuation_median_sigma_2dof": null_median,
                         "assumption": "fixed signal, errors scaling as 1/sqrt(years of data); no new systematics"},
    })


def main():
    out = run()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print("croissance : D0/a =", out["growth"]["D0_over_a"], " D_inf/D0 =", out["growth"]["D_inf_over_D0"])
    print("sigma8 recalcule :", out["cosmology"]["sigma8_check"])
    for m, r in out["by_mass_msun"].items():
        a, b = r["delta_c_1.686"], r["delta_c_1.63"]
        print(f"M = {m} Msun : sigma0 {r['sigma_z0']:.3f}  P(rho<=obs) = {a['p_rho_le_obs']:.3f} (dc 1.63 : {b['p_rho_le_obs']:.3f})"
              f"  mediane x = {a['x_median']:.1f}  x90 = {a['x_90']:.0f}")
    print("P6 :", out["P6_between_3_and_25_percent_1e11_to_1e13"], out["P6_range"])
    print("DESI :", out["desi_scaling"])
    print(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
