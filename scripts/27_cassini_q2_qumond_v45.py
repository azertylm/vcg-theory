"""Note V45 : quadrupole Q2 de l'effet de champ externe en QUMOND, face à Cassini (docs/NOTE_V45_CASSINI_Q2.md).

Protocole : les sections 1 à 8 de la note sont pré-enregistrées sur GitHub (Commit 1) avant ce script.
Ordre d'exécution : A (asymptotique), C (calibration) puis D (μ2D). Si la calibration échoue, aucun verdict n'est émis.

Équation (QUMOND) : Lap Phi = 4 pi G rho - div F,  F = (nu(|g_N|/a0) - 1) g_N,  g_N = g_e z_hat - GM r_hat / r^2.
Le terme uniforme (nu_e - 1) g_e z_hat est retiré de F (il est sans divergence). Le moment l = 2 du potentiel fantôme
près du Soleil est  delta Phi = -(1/2) Q2 r^2 (cos^2 theta - 1/3),  d'où, après intégration par parties (r = rho R_M) :
    Q2 = -(9/2) (a0 / R_M) Int drho rho^-2 Int du [ P2(u) F_r + u sin(theta) F_theta ] / a0,   u = cos(theta)
avec F_r/a0 = d e u - nm1 rho^-2,  F_theta/a0 = -e sin(theta) d,  d = nm1(y) - nm1(e),  nm1 = nu - 1,
y = sqrt(e^2 - 2 e u / rho^2 + rho^-4).
Contrôle indépendant : formule de Milgrom (2009) telle que publiée par Park et al. (2026), Éqs. 9a-9b.

Lancement : python scripts/27_cassini_q2_qumond_v45.py   (quelques minutes, écrit results/cassini_q2_v45.json)
"""
import importlib.util
import json
import os
import sys

import numpy as np
import yaml
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("audit_v38", os.path.join(BASE, "scripts", "07_audit_v38.py"))
audit = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(audit)          # mu2d(x) (loi gelée), GMSUN, AU : jamais réécrites ici

with open(os.path.join(BASE, "constants.yaml"), encoding="utf-8") as _f:
    CONST = yaml.safe_load(_f)
GMSUN, AU = audit.GMSUN, audit.AU
MSUN_KG = audit.MSUN
G_NEWTON = GMSUN / MSUN_KG
A0_FROZEN = CONST["fundamental_constants"]["a0_2d_si"]                      # 0,77e-10
G_EXT_GAIA = CONST["reference_systems"]["milky_way"]["g_mw_gaia_edr3_si"]   # 2,32e-10
G_EXT_V380 = CONST["reference_systems"]["milky_way"]["g_mw_si"]             # 1,917e-10
Q2_PARK, Q2_PARK_SIG = 1.6e-27, 1.8e-27                                     # Park et al. 2026 (constants.yaml)
Q2_HEES, Q2_HEES_SIG = 3.0e-27, 3.0e-27                                     # Hees et al. 2014
RHO_DM_MAX = CONST["reference_systems"]["saturn"]["dark_density_max_g_cm3"]  # Pitjev & Pitjeva 2013
R_SATURN_AU = 9.54                                                          # demandé dans la note V45 (constants.yaml : 9,58)


# ------------------------------------------------------------------ lois : nm1 = nu - 1 en fonction de y = g_N / a0
def nm1_mu1(y):
    y = np.asarray(y, float)
    return (2 / y) / (np.sqrt(1 + 4 / y) + 1)            # mu1 = x/(1+x)


def nm1_mu2(y):
    y = np.asarray(y, float)
    w = np.sqrt(1 + 4 / y**2)                            # mu2 = x/sqrt(1+x^2)
    nu = np.sqrt((1 + w) / 2)
    return ((2 / y**2) / (w + 1)) / (nu + 1)


def nm1_mls(y):
    y = np.asarray(y, float)
    with np.errstate(over="ignore"):
        return 1.0 / np.expm1(np.sqrt(y))                # nu = 1/(1 - exp(-sqrt y))


def delta_2d(x):
    """1 - mu2D(x) = (1 + s) exp(-s), s = sqrt(2x) : complément algébrique exact, sans soustraction."""
    s = np.sqrt(2 * np.asarray(x, float))
    return (1 + s) * np.exp(-s)


def _solve_x_2d(y):
    """x tel que x * mu2D(x) = y (mu2D importée du module gelé), bissection en log x."""
    y = np.asarray(y, float)
    lo = np.log(y)
    hi = np.log(3 * (y + np.sqrt(y)) + 1)
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        x = np.exp(mid)
        f = x * audit.mu2d(x) - y
        lo = np.where(f < 0, mid, lo)
        hi = np.where(f < 0, hi, mid)
    return np.exp(0.5 * (lo + hi))


def nm1_2d(y):
    """nu2D(y) - 1 = delta/mu, sans soustraction (mu2D du module gelé ; delta algébrique) : exact jusqu'à l'underflow."""
    y = np.asarray(y, float)
    x = _solve_x_2d(y)
    return delta_2d(x) / audit.mu2d(x)


def log10_nm1_2d(y):
    """log10(nu2D - 1) par logarithme direct : valable bien au-delà de l'underflow (exp(-s) < 1e-300)."""
    x = _solve_x_2d(np.asarray(y, float))
    s = np.sqrt(2 * x)
    return (np.log1p(s) - s) / np.log(10) - np.log10(audit.mu2d(x))


def one_minus_mu(name, x):
    x = np.asarray(x, float)
    if name == "mu1":
        return 1 / (1 + x)
    if name == "mu2":
        q = np.sqrt(1 + x**2)
        return 1 / (q * (q + x))
    if name == "mls":                                    # x = y nu(y), 1 - mu = exp(-sqrt y)
        y = x.copy()
        for _ in range(200):
            y = x * (1 - np.exp(-np.sqrt(y)))
        return np.exp(-np.sqrt(y))
    return delta_2d(x)


LAWS = {"mu1": nm1_mu1, "mu2": nm1_mu2, "mls": nm1_mls, "mu2d": nm1_2d}


def const_nm1(c):
    return lambda y: np.full_like(np.asarray(y, float), c)


def e_newton(nm1, x_e):
    """Champ newtonien externe e_N (en unités de a0) tel que nu(e_N) e_N = x_e (champ total observé / a0)."""
    return brentq(lambda e: e * (1 + float(nm1(e))) - x_e, 1e-8 * x_e, x_e, xtol=1e-14, rtol=1e-13)


# ------------------------------------------------------------------ Partie B : quadrature 2D
def _gauss_panels(t0, t1, width, nodes):
    n = max(1, int(round((t1 - t0) / width)))
    xs, ws = leggauss(nodes)
    edges = np.linspace(t0, t1, n + 1)
    t = np.concatenate([0.5 * (a + b) + 0.5 * (b - a) * xs for a, b in zip(edges[:-1], edges[1:])])
    w = np.concatenate([0.5 * (b - a) * ws for a, b in zip(edges[:-1], edges[1:])])
    return t, w


def q2_qumond(nm1, a0, e, rho_lo=1e-3, rho_hi=1e3, width=0.5, nodes=12, nu=96, rho_start=None):
    """Q2 (s^-2) par la quadrature décrite en tête de fichier. rho_start : borne basse physique (r/R_M) pour Q2(r)."""
    rm = np.sqrt(GMSUN / a0)
    lo = np.log(rho_lo if rho_start is None else rho_start)
    t, w = _gauss_panels(lo, np.log(rho_hi), width, nodes)
    rho = np.exp(t)[:, None]
    u, wu = leggauss(nu)
    u = u[None, :]
    nm1e = float(nm1(e))
    y = np.sqrt((e * u - rho**-2) ** 2 + e**2 * (1 - u**2) + 1e-300)
    nm = nm1(y)
    d = nm - nm1e
    p2 = 0.5 * (3 * u**2 - 1)
    g = p2 * (d * e * u - nm * rho**-2) - e * d * u * (1 - u**2)
    gint = (g * wu[None, :]).sum(axis=1)
    integral = float(np.sum(w * gint / np.exp(t)))
    boundary = 0.0
    if rho_start is not None:                            # terme de bord -F_r2(r)/r de l'intégration par parties
        yb = np.sqrt((e * u[0] - rho_start**-2) ** 2 + e**2 * (1 - u[0] ** 2))
        nb = nm1(yb)
        fr = (nb - nm1e) * e * u[0] - nb * rho_start**-2
        boundary = float(np.sum(wu * 0.5 * (3 * u[0]**2 - 1) * fr)) / rho_start
        return -1.5 * (3 * integral - boundary) * (a0 / rm) * (1.0)
    return -4.5 * (a0 / rm) * integral


def q2_park(nm1, a0, e, v_lo=10**-2.5, v_hi=1e3, width=0.5, nodes=12, nxi=96):
    """Contrôle : Q2 = -(3 a0 / 2 R_M) q, q = (3/2) Int dv Int dxi (nu-1) [e (3 xi - 5 xi^3) + v^2 (1 - 3 xi^2)], v = R_M/r
    (forme de Park et al. 2026, Éqs. 9a-9b, d'après Milgrom 2009). Le facteur e_N ne multiplie que le premier terme :
    la transcription lue sur la page de l'article le plaçait devant le crochet et ne reproduisait pas 3,387e-26."""
    rm = np.sqrt(GMSUN / a0)
    t, w = _gauss_panels(np.log(v_lo), np.log(v_hi), width, nodes)
    v = np.exp(t)[:, None]
    xi, wxi = leggauss(nxi)
    xi = xi[None, :]
    y = np.sqrt((e + v**2 * xi) ** 2 + v**4 * (1 - xi**2) + 1e-300)
    f = nm1(y) * (e * (3 * xi - 5 * xi**3) + v**2 * (1 - 3 * xi**2))
    q = 1.5 * float(np.sum(w * np.exp(t) * (f * wxi[None, :]).sum(axis=1)))
    return -1.5 * (a0 / rm) * q


def converged(nm1, a0, e, **kw):
    base = dict(width=0.5, nodes=12, nu=96)
    q_a = q2_qumond(nm1, a0, e, **base, **kw)
    fine = dict(width=0.25, nodes=16, nu=160)
    q_b = q2_qumond(nm1, a0, e, **fine, **kw)
    wide = dict(width=0.5, nodes=12, nu=96)
    q_c = q2_qumond(nm1, a0, e, rho_lo=1e-5, rho_hi=1e5, **wide, **{k: v for k, v in kw.items() if k != "rho_start"})
    scale = max(abs(q_a), abs(q_b), 1e-300)
    return q_b, abs(q_b - q_a) / scale, abs(q_c - q_a) / scale


# ------------------------------------------------------------------ parties A, C, D
def partie_A():
    xs = 10.0 ** np.arange(2, 9)
    out = {"x": xs.tolist()}
    for name in ("mu1", "mu2", "mls", "mu2d"):
        out[f"one_minus_mu_{name}"] = [float(v) for v in one_minus_mu(name, xs)]
        out[f"nu_minus_1_{name}"] = [float(v) for v in LAWS[name](xs)]
    out["mu2d_log10_nu_minus_1"] = [float(v) for v in log10_nm1_2d(xs)]
    xc = np.array([0.5, 1, 3, 10, 30])                   # recoupement de delta algébrique avec 1 - mu2d du module gelé
    out["check_delta_vs_module"] = float(np.max(np.abs(delta_2d(xc) - (1 - audit.mu2d(xc)))))
    yc = np.array([1e-3, 0.1, 1, 10, 1e3, 1e5])
    out["check_nu2d_vs_module"] = float(np.max(np.abs((nm1_2d(yc) + 1) / audit.nu2d(yc) - 1)))
    out["decay_law"] = {"mu1": "1/x", "mu2": "1/(2 x^2)", "mls": "exp(-sqrt(x))", "mu2d": "(1 + sqrt(2x)) exp(-sqrt(2x))"}
    return out


def partie_C():
    res, ok = {}, True
    # (b) Park et al. 2026 : forme RAR/McGaugh, a0 = 1,02e-10, e_N = 1,643 -> Q2 = 3,387e-26
    a0 = 1.02e-10
    qa, ca, cb = converged(nm1_mls, a0, 1.643)
    qp = q2_park(nm1_mls, a0, 1.643)
    e_obs = e_newton(nm1_mls, 2.32e-10 / a0)
    qa2 = q2_qumond(nm1_mls, a0, e_obs)
    res["park_rar"] = {"Q2_solver": qa, "Q2_park_formula": qp, "Q2_published": 3.387e-26,
                       "rel_diff_solver_vs_published": abs(qa / 3.387e-26 - 1),
                       "rel_diff_formula_vs_published": abs(qp / 3.387e-26 - 1),
                       "e_N_from_a_e_2.32e-10": e_obs, "Q2_at_that_e_N": qa2,
                       "conv_grid": ca, "conv_range": cb}
    ok &= res["park_rar"]["rel_diff_solver_vs_published"] < 0.02
    # (a) test exact : nu constant => aucune déformation quadrupolaire (tolérance 1e-4 du Q2 de référence RAR ci-dessus)
    q0 = q2_qumond(const_nm1(0.4), 1.02e-10, 2.0)
    res["null_test_const_nu"] = {"Q2": q0, "tolerance_1e-4_of_Q2_RAR": 1e-4 * abs(qa), "pass": bool(abs(q0) < 1e-4 * abs(qa))}
    ok &= res["null_test_const_nu"]["pass"]
    # (c) Blanchet & Novak 2011 (AQUAL) : a0 = 1,2e-10, g_e = 1,9e-10
    bn = {"mu1": 3.8e-26, "mu2": 2.2e-26, "mls": None}
    a0 = 1.2e-10
    res["blanchet_novak"] = {}
    for name in ("mu1", "mu2"):
        e_n = e_newton(LAWS[name], 1.9e-10 / a0)
        qq, ca, cb = converged(LAWS[name], a0, e_n)
        qpk = q2_park(LAWS[name], a0, e_n)
        ratio = qq / bn[name]
        res["blanchet_novak"][name] = {"Q2_QUMOND": qq, "Q2_Park_formula": qpk, "Q2_AQUAL_published": bn[name],
                                       "ratio_QUMOND_over_AQUAL": ratio, "e_N": e_n, "conv_grid": ca, "conv_range": cb,
                                       "pass": bool(0.5 <= ratio <= 1.1)}
        ok &= res["blanchet_novak"][name]["pass"]
    res["agreement_solver_vs_park_formula_max_rel"] = max(
        abs(res["blanchet_novak"][n]["Q2_QUMOND"] / res["blanchet_novak"][n]["Q2_Park_formula"] - 1) for n in ("mu1", "mu2"))
    ok &= res["agreement_solver_vs_park_formula_max_rel"] < 0.01
    res["pass_all"] = bool(ok)
    return res


def sigmas(q2):
    return {"n_sigma_park2026": abs(q2 - Q2_PARK) / Q2_PARK_SIG, "n_sigma_hees2014": abs(q2 - Q2_HEES) / Q2_HEES_SIG}


def partie_D():
    out = {"a0_frozen": A0_FROZEN, "points": {}}
    for a0 in (A0_FROZEN, 1.20e-10, 0.89e-10, 1.22e-10):
        for g_ext in (0.75 * G_EXT_GAIA, G_EXT_V380, G_EXT_GAIA, 1.25 * G_EXT_GAIA):
            x_e = g_ext / a0
            e = e_newton(nm1_2d, x_e)
            q, conv_grid, conv_range = converged(nm1_2d, a0, e)
            qpk = q2_park(nm1_2d, a0, e)
            out["points"][f"a0={a0:.3g}|g_ext={g_ext:.4g}"] = {
                "a0": a0, "g_ext": g_ext, "e_N": e, "Q2": q, "Q2_park_formula": qpk, "conv_grid": conv_grid,
                "conv_range": conv_range, **sigmas(q)}
    # verdict mécanique (section 6 de la note) : a0 gelé, trois g_ext, borne principale
    keys = [f"a0={A0_FROZEN:.3g}|g_ext={g:.4g}" for g in (0.75 * G_EXT_GAIA, G_EXT_GAIA, 1.25 * G_EXT_GAIA)]
    ns = [out["points"][k]["n_sigma_park2026"] for k in keys]
    rad = radial()
    out["radial"] = rad
    out["verdict_inputs"] = {"keys": keys, "n_sigma_park2026": ns, "radial_compatible": rad["compatible"]}
    if min(ns) > 3:
        v = "EXCLU"
    elif max(ns) < 2 and rad["compatible"]:
        v = "COMPATIBLE"
    else:
        v = "TENSION"
    out["verdict_mecanique"] = v
    ns_h = [out["points"][k]["n_sigma_hees2014"] for k in keys]
    out["control_hees2014"] = {"n_sigma": ns_h,
                               "verdict": "EXCLU" if min(ns_h) > 3 else ("COMPATIBLE" if max(ns_h) < 2 and rad["compatible"] else "TENSION")}
    # dépendance radiale de Q2 entre 1 UA et 30 UA (valeur nominale)
    e = e_newton(nm1_2d, G_EXT_GAIA / A0_FROZEN)
    rm = np.sqrt(GMSUN / A0_FROZEN)
    q0 = out["points"][keys[1]]["Q2"]
    out["Q2_of_r"] = {}
    for r_au in (1.0, R_SATURN_AU, 30.0):
        qr = q2_qumond(nm1_2d, A0_FROZEN, e, rho_start=r_au * AU / rm)
        out["Q2_of_r"][f"{r_au} AU"] = {"Q2": qr, "rel_diff_to_Q2_0": abs(qr / q0 - 1)}
    out["R_M_AU"] = rm / AU
    return out


def radial():
    """Déviation monopolaire nu - 1 et densité fantôme à r = 9,54 UA (champ du Soleil seul), 1 UA et 30 UA."""
    res = {"saturn_au": R_SATURN_AU, "rho_dm_max_g_cm3": RHO_DM_MAX, "points": {}}
    ok = True
    for r_au in (1.0, R_SATURN_AU, 30.0):
        r = r_au * AU
        y = GMSUN / (A0_FROZEN * r**2)
        nm = float(nm1_2d(y))
        h = 1e-4
        dnm_dlny = (float(nm1_2d(y * np.exp(h))) - float(nm1_2d(y * np.exp(-h)))) / (2 * h)
        rho_ph = abs(MSUN_KG / (4 * np.pi * r**2) * dnm_dlny * (-2) / r) * 1e-3     # kg/m^3 -> g/cm^3
        res["points"][f"{r_au} AU"] = {"y": y, "nu_minus_1": nm, "log10_nu_minus_1": float(log10_nm1_2d(y)),
                                       "rho_ph_g_cm3": rho_ph}
        if r_au == R_SATURN_AU:
            ok = rho_ph < RHO_DM_MAX
    res["compatible"] = bool(ok)
    return res


def main():
    out = {"note": "docs/NOTE_V45_CASSINI_Q2.md", "frozen": {"a0": A0_FROZEN, "g_ext_nominal": G_EXT_GAIA,
                                                                 "GMSUN": GMSUN}}
    out["A"] = partie_A()
    out["C"] = partie_C()
    print("Calibration (partie C) :", "RÉUSSIE" if out["C"]["pass_all"] else "ÉCHEC")
    if not out["C"]["pass_all"]:
        print("Calibration en échec : aucun verdict émis.")
        out["D"] = None
    else:
        out["D"] = partie_D()
        print("Verdict mécanique :", out["D"]["verdict_mecanique"])
    with open(os.path.join(BASE, "results", "cassini_q2_v45.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    return out


if __name__ == "__main__":
    sys.exit(0 if main()["C"]["pass_all"] else 1)
