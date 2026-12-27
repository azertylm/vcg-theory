#!/usr/bin/env python3
"""
30_tour9_filtre_xi_v44.py
-------------------------
Note V59, round 9, part B (filter xi, Cassini and Gaia DR4). Protocol and predictions Q7-Q8 committed before
this script was written (docs/NOTE_V59_TOUR_09_SYSTEMATIQUES_FILTRE.md, section 18, commit 05b978b).

AI-assisted calculations, not peer-reviewed. Do not use python -I.

1. The filter of V38.3 (operator (1 - xi^2 Lap)^-1 of scripts/07_audit_v38.py) in QUMOND mode, by the grid solver
   and by the kernel method of script 07, at 8.3 and 9.5 kau, against the AQUAL figure of script 07.
2. Local filters nu_eff = 1 + S(r) (nu - 1) in the QUMOND quadrature of Note V45 (scripts/27_cassini_q2_qumond_v45.py):
   F1  S = (r/xi)^p / (1 + (r/xi)^p);  F2  the same with xi(M) = xi0 (M/Msun)^(1/3) (identical to F1 around the Sun).
   The background term (nu_e - 1) g_e is not masked, so that F vanishes far away; S = 1 gives back Note V45.
3. Wide binaries: for a local filter the angle-averaged boost is 1 + S(r) (boost without filter - 1) (the l = 0
   part of the QUMOND extra field equals the l = 0 part of F). alpha_DR4 with the translator of script 07;
   check: its own simple reference law gives alpha = 1.
a0 = 0.77e-10 m/s^2 frozen, g_ext = 2.32e-10 m/s^2 (Gaia, as in Note V45).

Usage: python scripts/30_tour9_filtre_xi_v44.py   (a few minutes; writes results/tour9_filtre_xi_v44.json)
"""
import importlib.util
import json
import math
import os
import time

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import RegularGridInterpolator

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour9_filtre_xi_v44.json")
T0 = time.time()


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


V45 = _module("v45_cassini", "27_cassini_q2_qumond_v45.py")
audit = V45.audit
A0, GE, GE_V380 = V45.A0_FROZEN, V45.G_EXT_GAIA, V45.G_EXT_V380
KAU, GMSUN = audit.KAU, audit.GMSUN
Q2_OBS, Q2_SIG = V45.CONST["reference_systems"]["saturn"]["cassini_q2_2026_s2"], V45.CONST["reference_systems"]["saturn"]["cassini_q2_2026_sigma_s2"]
Q2_2SIG = Q2_OBS + 2 * Q2_SIG
XI_GRID = np.geomspace(3.0, 60.0, 25)


def log(msg):
    print(f"[{time.time() - T0:6.1f} s] {msg}", flush=True)


def S_mask(r_m, xi_m, p):
    t = (np.asarray(r_m) / xi_m) ** p
    return t / (1 + t)


def q2_masked(a0, e, xi_m, p, rho_lo=1e-5, rho_hi=1e5, width=0.25, nodes=16, nu=160):
    """Copy of V45.q2_qumond with nu - 1 replaced by S(r)(nu - 1) in the Sun-plus-external term (xi_m None: no filter)."""
    nm1 = V45.nm1_2d
    rm = np.sqrt(GMSUN / a0)
    t, w = V45._gauss_panels(np.log(rho_lo), np.log(rho_hi), width, nodes)
    rho = np.exp(t)[:, None]
    u, wu = leggauss(nu)
    u = u[None, :]
    nm1e = float(nm1(e))
    y = np.sqrt((e * u - rho ** -2) ** 2 + e ** 2 * (1 - u ** 2) + 1e-300)
    nm = nm1(y)
    if xi_m is not None:
        nm = nm * S_mask(rho * rm, xi_m, p)
    d = nm - nm1e
    p2 = 0.5 * (3 * u ** 2 - 1)
    g = p2 * (d * e * u - nm * rho ** -2) - e * d * u * (1 - u ** 2)
    integral = float(np.sum(w * (g * wu[None, :]).sum(axis=1) / np.exp(t)))
    return -4.5 * (a0 / rm) * integral


def boost_unfiltered(nu_fn, a0, gen, mass):
    """Angle-averaged g_r / g_N around a point mass in the external Newtonian field gen, on exp(audit._LR) kau."""
    u, w = leggauss(64)
    gi = (mass * GMSUN / (np.exp(audit._LR) * KAU) ** 2)[:, None]
    ar = gi - gen * u
    y = np.sqrt(gi ** 2 + gen ** 2 - 2 * gi * gen * u) / a0
    return (nu_fn(y) * ar * w).sum(1) / 2 / gi[:, 0]


def alpha_from_grid(tr, grid):
    f = RegularGridInterpolator((np.log(audit._MS), audit._LR), grid, bounds_error=False, fill_value=None)
    dv = np.sqrt(f(np.column_stack([np.log(tr.m), np.log(tr.r)]))) - 1
    num = den = 0.0
    for b in range(7):
        k = tr.bin == b
        num += k.sum() * dv[k].mean() * tr.ref[k].mean()
        den += k.sum() * tr.ref[k].mean() ** 2
    return float(num / den)


def main():
    out = {"frozen": {"a0": A0, "g_ext": GE, "Q2_2sigma_bound": Q2_2SIG}}
    # 1. operator filter of V38.3: AQUAL against QUMOND, two solvers, two external fields
    op = {}
    for g, lab in ((audit.G_MW, "g_1.917e-10"), (GE, "g_2.32e-10")):
        for xi in (8.3, 9.5):
            aq = audit.quadrupole(xi * KAU, g_mw=g, n=4000, lmax=16, nang=96)[0]
            qu = audit.quadrupole(xi * KAU, g_mw=g, mode="QUMOND", n=4000, lmax=16, nang=96)[0]
            ke = audit.quadrupole_kernels(xi * KAU, g_mw=g)
            op[f"{lab}_xi_{xi}"] = {"AQUAL_grid": aq, "QUMOND_grid": qu, "QUMOND_kernels": ke, "QUMOND_over_AQUAL": qu / aq}
            log(f"operator filter {lab} xi {xi}: AQUAL {aq:.3e}, QUMOND {qu:.3e}, kernels {ke:.3e}")
    out["operator_filter_v38_3"] = op
    a07 = json.load(open(os.path.join(BASE, "results", "summary_v38.3.json"), encoding="utf-8"))["07_audit_v38"]["R306_DR4_alpha_vs_xi"]
    xs = np.array([float(k) for k in a07])
    out["operator_filter_alpha_at_9.5_kau_interpolated"] = float(np.exp(np.interp(math.log(9.5), np.log(xs), np.log(list(a07.values())))))
    # 2. local filters in the V45 quadrature
    e = V45.e_newton(V45.nm1_2d, GE / A0)
    q_none = q2_masked(A0, e, None, 2)
    out["local_check_no_filter_Q2"] = q_none
    out["local_check_V45_Q2"] = 3.642e-26
    # 3. wide binaries
    tr = audit.Dr4Translator()
    gref = np.array([boost_unfiltered(lambda y: 0.5 + np.sqrt(0.25 + 1 / y), 1.2e-10, 1.785 ** 2 / 2.785 * 1.2e-10, m)
                     for m in audit._MS])
    out["alpha_check_reference_law"] = alpha_from_grid(tr, gref)
    gen = e * A0
    nu2 = lambda y: 1 + V45.nm1_2d(y)
    b0 = np.array([boost_unfiltered(nu2, A0, gen, m) for m in audit._MS])
    out["alpha_no_filter"] = alpha_from_grid(tr, b0)
    rk = np.exp(audit._LR)
    scan = {}
    for p in (2, 4):
        rows = []
        for xi in XI_GRID:
            q = q2_masked(A0, e, xi * KAU, p)
            g1 = np.array([1 + S_mask(rk, xi, p) * (b0[j] - 1) for j in range(len(audit._MS))])
            g2 = np.array([1 + S_mask(rk, xi * m ** (1 / 3), p) * (b0[j] - 1) for j, m in enumerate(audit._MS)])
            rows.append({"xi0_kau": float(xi), "Q2": q, "n_sigma": (q - Q2_OBS) / Q2_SIG, "alpha_F1": alpha_from_grid(tr, g1),
                         "alpha_F2": alpha_from_grid(tr, g2)})
        scan[f"p{p}"] = rows
        log(f"p = {p} scanned")
    out["local_scan"] = scan
    at95 = {}
    for p in (2, 4):
        g1 = np.array([1 + S_mask(rk, 9.5, p) * (b0[j] - 1) for j in range(len(audit._MS))])
        at95[f"p{p}"] = {"Q2": q2_masked(A0, e, 9.5 * KAU, p), "alpha_F1": alpha_from_grid(tr, g1)}
    out["local_at_9.5_kau"] = at95
    ok = [(r["xi0_kau"], p) for p in (2, 4) for r in scan[f"p{p}"] if r["Q2"] < Q2_2SIG and r["alpha_F1"] >= 0.08]
    ok2 = [(r["xi0_kau"], p) for p in (2, 4) for r in scan[f"p{p}"] if r["Q2"] < Q2_2SIG and r["alpha_F2"] >= 0.08]
    compat4 = [r for r in scan["p4"] if r["Q2"] < Q2_2SIG]
    closed = bool(compat4) and all(r["alpha_F1"] < 0.05 for r in compat4)
    best = {p: max((r for r in scan[f"p{p}"] if r["Q2"] < Q2_2SIG), key=lambda r: r["alpha_F1"], default=None) for p in (2, 4)}
    out["rule_gemini"] = {"window_survives_F1": bool(ok), "pairs_F1": ok, "window_survives_F2": bool(ok2), "pairs_F2": ok2,
                          "window_closed_F1": closed, "best_alpha_F1_compatible": {f"p{p}": best[p] for p in (2, 4)}}
    k = "g_1.917e-10_xi_8.3"
    out["verdicts"] = {"Q7_operator_QUMOND_within_factor_3_of_AQUAL_8.3": bool(1 / 3 <= op[k]["QUMOND_grid"] / 1.31e-27 <= 3),
                       "Q8_window_survives_F1": bool(ok)}
    a = out["operator_filter_alpha_at_9.5_kau_interpolated"]
    out["gemini"] = {"alpha_9.5_0.11_0.17": bool(0.11 <= a <= 0.17),
                     "Q2_p2_9.5_2.5e-27_1.4e-26": bool(2.5e-27 <= at95["p2"]["Q2"] <= 1.4e-26),
                     "Q2_p4_9.5_0.9e-27_4.5e-27": bool(0.9e-27 <= at95["p4"]["Q2"] <= 4.5e-27)}
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(json.dumps({k: out[k] for k in ("local_check_no_filter_Q2", "alpha_check_reference_law", "alpha_no_filter", "local_at_9.5_kau",
                                          "rule_gemini", "verdicts", "gemini", "operator_filter_alpha_at_9.5_kau_interpolated")}, indent=1))
    log(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
