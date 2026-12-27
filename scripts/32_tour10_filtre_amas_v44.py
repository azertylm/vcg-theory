#!/usr/bin/env python3
"""
32_tour10_filtre_amas_v44.py
----------------------------
Note V60, round 10, parts B and D (filter of V38.3 in QUMOND: Cassini, Gaia DR4, clusters). Protocol and predictions
committed before this script was written (docs/NOTE_V60_TOUR_10_CLOTURE_SPARC.md, section 20, commit 7429f6c).

AI-assisted calculations, not peer-reviewed. Do not use python -I.

B. Solver of scripts/07_audit_v38.py in QUMOND mode (double filter: input field, then flux):
   exact minimum xi from Q2(xi) = 5.2e-27 s^-2; alpha_DR4(xi) with the translator of script 07; alpha(s) at 9.5 kau.
   A binary is treated as a single point mass (one-body approximation).
D. The same equation for a Plummer sphere (scale radius = projected half-light radius) in a uniform external field.
   Global line-of-sight dispersion from the virial theorem, 3 sigma^2 = < r dPhi/dr >, isotropic, no binaries, no tides.
   Checks: Newtonian limit sigma^2 = pi G M / (32 a); isolated deep-MOND limit sigma^4 = (4/81) G M a0;
   point-mass limit against the solver of script 07; dominant external field, sigma^2 / sigma_N^2 = nu_e (1 + L_e / 3);
   isolated sphere against the algebraic relation g = nu(g_N / a0) g_N.
a0 = 0.77e-10 m/s^2 (constants.yaml).

Usage: python scripts/32_tour10_filtre_amas_v44.py   (a few minutes; writes results/tour10_filtre_amas_v44.json)
"""
import importlib.util
import json
import math
import os
import time

import numpy as np
import yaml
from numpy.polynomial.legendre import Legendre, leggauss
from scipy.interpolate import RegularGridInterpolator
from scipy.linalg import solve_banded
from scipy.optimize import brentq

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour10_filtre_amas_v44.json")
_spec = importlib.util.spec_from_file_location("audit_v38", os.path.join(BASE, "scripts", "07_audit_v38.py"))
audit = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(audit)
A0, KAU, PC, GMSUN = audit.A0, audit.KAU, audit.PC, audit.GMSUN
Q2_2SIG = audit.Q2_OBS + 2 * audit.Q2_SIGMA
FIELDS = {"1.917e-10": audit.G_MW, "2.32e-10": audit.G_MW_GAIA}
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as _f:
    R10 = yaml.safe_load(_f)["round10"]
ALPHA_OBS, ALPHA_UP, ALPHA_DOWN = R10["alpha_dr4"]
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.1f} s] {msg}", flush=True)


# ======================================================================= B. Cassini
def q2(xi_kau, g, mode="QUMOND", **kw):
    return float(audit.quadrupole(xi_kau * KAU, g_mw=g, mode=mode, **{"n": 4000, "lmax": 16, "nang": 96, **kw})[0])


# ======================================================================= B. wide binaries
def boost_curve(xi, mass, g, mode):
    r, psi, _ = audit.solve_point_mass(xi, gm=mass * GMSUN, a0=A0, g_mw=g, mode=mode, lmax=12, nang=72, vmin=1e-3, tol=1e-8)
    b = 1 + np.gradient(psi[:, 0], np.log(r), edge_order=2) / r / (mass * GMSUN / r ** 2)
    return np.interp(audit._LR, np.log(r / KAU), b)


def alpha(tr, xi_kau, g, mode):
    grid = np.array([boost_curve(xi_kau * KAU, m, g, mode) for m in audit._MS])
    f = RegularGridInterpolator((np.log(audit._MS), audit._LR), grid, bounds_error=False, fill_value=None)
    dv = np.sqrt(f(np.column_stack([np.log(tr.m), np.log(tr.r)]))) - 1
    num = den = 0.0
    for b in range(7):
        k = tr.bin == b
        num += k.sum() * dv[k].mean() * tr.ref[k].mean()
        den += k.sum() * tr.ref[k].mean() ** 2
    return float(num / den), f


def population(n=3_000_000, slope=1.6):
    """Pairs of Dr4Translator (same laws), without its cut at 30 kau of projected separation."""
    rng = np.random.default_rng(1)
    m = np.clip(np.exp(rng.normal(np.log(1.13), 0.36, n)), 0.5, 2.8)
    lo, hi = 0.35 ** (1 - slope), 120.0 ** (1 - slope)
    r = (lo + rng.random(n) * (hi - lo)) ** (1 / (1 - slope))
    return m, r, r * np.sqrt(1 - rng.uniform(-1, 1, n) ** 2)


def alpha_of_s(f, pop, edges):
    m, r, sky = pop
    out = []
    for a, b in zip(edges[:-1], edges[1:]):
        k = (sky >= a) & (sky < b)
        dv = np.sqrt(f(np.column_stack([np.log(m[k]), np.log(r[k])]))) - 1
        ref = np.sqrt(audit.boost_simple_qumond(r[k], m[k])) - 1
        out.append(float(dv.mean() / ref.mean()))
    return np.array(out)


def crossing(s, a, level):
    for i in range(len(s) - 1):
        if (a[i] - level) * (a[i + 1] - level) <= 0 and a[i] != a[i + 1]:
            t = (level - a[i]) / (a[i + 1] - a[i])
            return float(math.exp(math.log(s[i]) + t * math.log(s[i + 1] / s[i])))
    return None


# ======================================================================= D. Plummer sphere in the filtered QUMOND equation
def solve_plummer(xi, gm, a, g_ext, a0=A0, n=6000, lmax=12, nang=72):
    """Extra potential psi_0(r) (l = 0) of a Plummer sphere (GM = gm, scale a) in a uniform field g_ext.

    Copy of the QUMOND branch of audit.solve_point_mass, with r in units of a and the input field O g_N computed by
    the same filter solver. xi = 0: no filter.
    """
    ye, ne, _ = audit.external_field(g_ext, a0) if g_ext > 0 else (0.0, 1.0, 0.0)
    ge = ye * a0
    t = np.linspace(math.log(1e-4), math.log(1e6), n)
    h, v = t[1] - t[0], np.exp(t)
    r = v * a
    u, w = leggauss(nang)
    s_ = np.sqrt(1 - u ** 2)
    ell = np.arange(lmax + 1)
    pl = np.array([Legendre.basis(k)(u) for k in ell])
    dpl = np.array([Legendre.basis(k).deriv()(u) if k else 0 * u for k in ell])
    proj = (2 * ell[:, None] + 1) / 2 * pl * w
    projd = (2 * ell[:, None] + 1) / 2 * dpl * s_ * w
    x2 = (xi / a) ** 2

    def solve(k, kind, rhs):
        if kind == "filter" and x2 == 0:
            return rhs.copy()
        lo, di, up = 1 / h ** 2 - 1 / (2 * h), -2 / h ** 2 - k * (k + 1.0), 1 / h ** 2 + 1 / (2 * h)
        e2 = x2 * v ** -2
        if kind == "filter":
            aa, b, c, rhs = -e2 * lo, 1 - e2 * di, -e2 * up, rhs.copy()
        else:
            aa, b, c, rhs = np.full(n, lo), np.full(n, di), np.full(n, up), rhs * v ** 2
        ab = np.zeros((3, n))
        ab[0, 1:], ab[1], ab[2, :-1] = c[:-1], b, aa[1:]
        ab[1, 0], ab[0, 1] = b[0] - 2 * h * k * aa[0], c[0] + aa[0]
        if kind == "filter":
            ab[1, -1], ab[2, -2] = 1, 0
        else:
            ab[1, -1], ab[2, -2] = b[-1] - 2 * h * (k + 1) * c[-1], aa[-1] + c[-1]
        return solve_banded((1, 1), ab, rhs)

    phi_n = -gm / np.sqrt(r ** 2 + a ** 2)
    # O g_N: filter the potential, subtracting phi_n itself to keep the small-r precision
    phi_f = solve(0, "filter", phi_n)
    ar0 = -np.gradient(phi_f, h, edge_order=2) / r if xi > 0 else -gm * r / (r ** 2 + a ** 2) ** 1.5
    ar = ar0[:, None] + ge * u
    at = np.broadcast_to(-ge * s_, ar.shape)
    m = audit.nu2d(np.maximum(np.hypot(ar, at) / a0, 2e-9)) - 1
    me = ne - 1
    pr, pt = (m * ar - me * ge * u) @ proj.T, (m * at + me * ge * s_) @ projd.T
    src = -(np.gradient(pr, h, axis=0, edge_order=2) + 2 * pr + pt) / v[:, None]
    psi = solve(0, "poisson", solve(0, "filter", src[:, 0])) * a
    return r, psi, pr[:, 0]


def sigma_los(gm, a, xi, g_ext, a0=A0, newton=False, **kw):
    """Global line-of-sight dispersion (km/s): 3 sigma^2 = Int rho r (dPhi_N/dr + dpsi_0/dr) dV / M."""
    r, psi, _ = solve_plummer(xi, gm, a, g_ext, a0, **kw)
    h = math.log(r[1] / r[0])
    rho = 3 / (4 * math.pi * a ** 3) * (1 + (r / a) ** 2) ** -2.5
    f_n = gm * r ** 2 / (r ** 2 + a ** 2) ** 1.5
    f = f_n if newton else f_n + np.gradient(psi, h, edge_order=2)
    y = 4 * math.pi * r ** 3 * rho * f
    return math.sqrt(float(np.sum(0.5 * (y[1:] + y[:-1])) * h) / 3) / 1e3


def pull(pred, obs, err):
    """Signed deviation in sigma: error bar on the side of the prediction."""
    return (pred - obs) / (err[0] if pred > obs else err[1])


def main():
    out = {"a0": A0, "Q2_2sigma_bound": Q2_2SIG}
    # B1. exact minimum xi
    ximin = {}
    for lab, g in FIELDS.items():
        x = brentq(lambda k: q2(k, g) / Q2_2SIG - 1, 4.0, 9.0, xtol=1e-4)
        fine = q2(x, g, n=8000, lmax=20, nang=128)
        aq = brentq(lambda k: q2(k, g, "AQUAL") / Q2_2SIG - 1, 4.0, 9.0, xtol=1e-3)
        ximin[lab] = {"QUMOND": x, "AQUAL": aq, "Q2_at_min_finer_grid": fine, "Q2_kernels_at_min": float(audit.quadrupole_kernels(x * KAU, g_mw=g))}
        log(f"xi_min {lab}: QUMOND {x:.3f}, AQUAL {aq:.3f} kau; finer grid Q2 {fine:.3e}")
    out["xi_min_kau"] = ximin
    # B2. alpha(xi)
    tr = audit.Dr4Translator()
    xis = [8.3, 9.0, 9.5, 10.0, 11.0, 12.0, 13.0, 14.0, 16.0, 20.0]
    al = {lab: {} for lab in FIELDS}
    keep = {}
    for lab, g in FIELDS.items():
        for x in xis:
            a, f = alpha(tr, x, g, "QUMOND")
            al[lab][f"{x}"] = a
            if x == 9.5:
                keep[lab] = f
        log(f"alpha QUMOND {lab}: " + ", ".join(f"{k}: {v:.3f}" for k, v in al[lab].items()))
    out["alpha_QUMOND"] = al
    aq95, f_aq = alpha(tr, 9.5, audit.G_MW, "AQUAL")
    out["alpha_AQUAL_9.5_g1.917"] = aq95
    # nearly unfiltered plateau for reference (xi = 0.05 kau)
    out["alpha_QUMOND_xi_0.05"] = {lab: alpha(tr, 0.05, g, "QUMOND")[0] for lab, g in FIELDS.items()}
    # B3. alpha(s) at 9.5 kau
    pop = population()
    edges = np.geomspace(3, 60, 14)
    mid = np.sqrt(edges[1:] * edges[:-1])
    curves = {"s_kau": mid.tolist()}
    half = {}
    for lab, f in (("QUMOND_g1.917", keep["1.917e-10"]), ("QUMOND_g2.32", keep["2.32e-10"]), ("AQUAL_g1.917", f_aq)):
        c = alpha_of_s(f, pop, edges)
        curves[lab] = c.tolist()
        half[lab] = crossing(mid, c, 0.34)
    out["alpha_of_s_9.5_kau"], out["s_half_kau"] = curves, half
    log(f"s where alpha(s) = 0.34: {half}")
    # D. checks
    gm, a = 1e4 * GMSUN, 25 * PC
    checks = {"newton_virial": sigma_los(gm, a, 0.0, 0.0, newton=True) * 1e3 / math.sqrt(math.pi * gm / (32 * a)),
              "deep_mond_isolated": sigma_los(gm * 1e-4, a, 0.0, 0.0) * 1e3 / (4 / 81 * gm * 1e-4 * A0) ** 0.25}
    # weak cluster in a dominant external field: sigma^2 / sigma_N^2 = nu_e (1 + (d ln nu / d ln y)_e / 3)
    _, ne, slope = audit.external_field(2e-11, A0)
    ratio = (sigma_los(gm * 1e-4, a, 0.0, 2e-11) / sigma_los(gm * 1e-4, a, 0.0, 2e-11, newton=True)) ** 2
    checks["external_field_dominated"] = ratio / (ne + slope / 3)      # slope = d nu / d ln y
    # NGC 2419 without external field: spherical, hence algebraic, g = nu(g_N / a0) g_N
    c = R10["clusters"]["NGC2419"]
    gg, aa = c["mass_msun"] * GMSUN, c["r_h_pc"] * PC
    rr = np.geomspace(1e-3, 1e3, 40001) * aa
    gn = gg * rr / (rr ** 2 + aa ** 2) ** 1.5
    y = 4 * math.pi * rr ** 4 * 3 / (4 * math.pi * aa ** 3) * (1 + (rr / aa) ** 2) ** -2.5 * gn * audit.nu2d(gn / A0)
    alg = math.sqrt(float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(np.log(rr)))) / 3) / 1e3
    checks["algebraic_isolated_ngc2419"] = sigma_los(gg, aa, 0.0, 0.0) / alg
    xi = 9.5 * KAU
    r1, p1, _ = audit.solve_point_mass(xi, mode="QUMOND", n=4000)
    f1 = np.gradient(p1[:, 0], np.log(r1), edge_order=2)
    r2, p2, _ = solve_plummer(xi, GMSUN, 0.02 * xi, audit.G_MW, n=8000)
    f2 = np.gradient(p2, np.log(r2), edge_order=2)
    k = (r1 > 0.5 * xi) & (r1 < 20 * xi)
    checks["point_mass_limit_max_rel_diff"] = float(np.max(np.abs(np.interp(np.log(r1[k]), np.log(r2), f2) / f1[k] - 1)))
    pal = R10["clusters"]["Pal14"]
    s1, s2 = (sigma_los(pal["mass_msun"] * GMSUN, pal["r_h_pc"] * PC, x, pal["g_ext_si"], n=nn) for x, nn in ((9.5 * KAU, 6000), (9.5 * KAU, 12000)))
    checks["grid_convergence_pal14"] = s2 / s1 - 1
    out["checks"] = checks
    log(f"checks {checks}")
    # D. clusters
    cl = {}
    for name, c in R10["clusters"].items():
        variants = {"reference": (c["mass_msun"], c["sigma_kms"], c["sigma_err_kms"])}
        if name == "Pal14":
            variants |= {"low_mass": (c["mass_low_msun"], c["sigma_kms"], c["sigma_err_kms"]),
                         "with_star15": (c["mass_msun"], c["sigma_with_star15_kms"], c["sigma_with_star15_err_kms"]),
                         "low_mass_with_star15": (c["mass_low_msun"], c["sigma_with_star15_kms"], c["sigma_with_star15_err_kms"])}
        cl[name] = {}
        for vn, (mass, s_obs, err) in variants.items():
            o = {"mass_msun": mass, "sigma_obs": s_obs, "newton": sigma_los(mass * GMSUN, c["r_h_pc"] * PC, 0.0, c["g_ext_si"], newton=True)}
            o["newton_pull"] = pull(o["newton"], s_obs, err)
            for lab, x in (("unfiltered", 0.0), ("xi_8.3_kau", 8.3 * KAU), ("xi_9.5_kau", 9.5 * KAU), ("xi_14_kau", 14 * KAU), ("xi_40_pc", 40 * PC)):
                p = sigma_los(mass * GMSUN, c["r_h_pc"] * PC, x, c["g_ext_si"])
                o[lab] = {"sigma": p, "pull": pull(p, s_obs, err)}
            cl[name][vn] = o
        log(f"{name}: " + "; ".join(f"{vn} Newton {o['newton']:.2f}, 9.5 kau {o['xi_9.5_kau']['sigma']:.2f} ({o['xi_9.5_kau']['pull']:+.1f}), 40 pc {o['xi_40_pc']['sigma']:.2f} ({o['xi_40_pc']['pull']:+.1f})"
                                    for vn, o in cl[name].items()))
    out["clusters"] = cl
    # joint window 8.3 to 14 kau
    win = []
    for x in [k for k in xis if k <= 14]:
        row = {"xi_kau": x}
        for lab, g in FIELDS.items():
            aa = al[lab][f"{x}"]
            row[f"Q2_{lab}"] = q2(x, g)
            row[f"cassini_ok_{lab}"] = bool(row[f"Q2_{lab}"] < Q2_2SIG)
            row[f"alpha_ok_{lab}"] = bool(ALPHA_OBS - ALPHA_DOWN <= aa <= ALPHA_OBS + ALPHA_UP)
        row["pal14_pulls"] = {vn: pull(sigma_los(o["mass_msun"] * GMSUN, R10["clusters"]["Pal14"]["r_h_pc"] * PC, x * KAU, R10["clusters"]["Pal14"]["g_ext_si"]),
                                       o["sigma_obs"], R10["clusters"]["Pal14"]["sigma_err_kms"] if "star15" not in vn else R10["clusters"]["Pal14"]["sigma_with_star15_err_kms"])
                              for vn, o in cl["Pal14"].items()}
        c = R10["clusters"]["NGC2419"]
        row["ngc2419_pull"] = pull(sigma_los(c["mass_msun"] * GMSUN, c["r_h_pc"] * PC, x * KAU, c["g_ext_si"]), c["sigma_kms"], c["sigma_err_kms"])
        win.append(row)
    out["window"] = win
    ref = "1.917e-10"
    gem_window = [w["xi_kau"] for w in win if w[f"cassini_ok_{ref}"] and w[f"alpha_ok_{ref}"]
                  and abs(w["pal14_pulls"]["reference"]) < 2.5 and abs(w["ngc2419_pull"]) < 2.5]
    my_window = [w["xi_kau"] for w in win if w[f"cassini_ok_{ref}"] and w[f"alpha_ok_{ref}"] and min(abs(v) for v in w["pal14_pulls"].values()) < 3]
    out["rule_conditions"] = {"gemini_window_xi": gem_window, "gemini_window_open": bool(gem_window),
                              "my_window_xi": my_window, "my_window_open": bool(my_window)}
    a95, x1, x2 = al[ref]["9.5"], ximin["1.917e-10"]["QUMOND"], ximin["2.32e-10"]["QUMOND"]
    seg = cl["Segue1"]["reference"]
    out["verdicts"] = {"U5_xi_min_5.8_6.2": bool(5.8 <= x1 <= 6.2), "U6_alpha_0.14_0.22": bool(0.14 <= a95 <= 0.22),
                       "U9_pal14_above_2.5_sigma": bool(cl["Pal14"]["reference"]["xi_9.5_kau"]["pull"] > 2.5),
                       "U10_segue1_below_2_sigma_both": bool(seg["xi_9.5_kau"]["pull"] < -2 and seg["xi_40_pc"]["pull"] < -2)}
    sh = half["QUMOND_g1.917"]
    out["gemini"] = {"xi_min_1.917_5.4_6.5": bool(5.4 <= x1 <= 6.5), "xi_min_2.32_5.1_6.2": bool(5.1 <= x2 <= 6.2),
                     "alpha_0.12_0.26": bool(0.12 <= a95 <= 0.26), "s_half_11_27": bool(sh is not None and 11 <= sh <= 27)}
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(json.dumps({k: out[k] for k in ("rule_conditions", "verdicts", "gemini")}, indent=1))
    log(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
