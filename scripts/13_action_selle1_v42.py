"""
13_action_selle1_v42.py
-----------------------
Note V42 : action explicite de la phase polarisée (Selle 1) et stabilité de son plongement khronométrique.

Calculs assistés par IA, non relus par des pairs. Ne pas utiliser python -I.
Les constantes VCG viennent de constants.yaml ; G, c, UA et pc sont des constantes physiques.

  A  Lagrangien fermé : H(z) = 30 P(5, s) + (s^4/4) e^-s, avec s = sqrt(2x) et z = x^2 ; H'(z) = 1 - mu_2D(x).
  B  Cohérence variationnelle (grille spectrale 2D) : l'équation doublement filtrée de 07_audit_v38.py est
     exactement la dérivée de l'action ; la version à filtre simple n'a pas de jacobien symétrique (pas d'action).
  C  Dictionnaire khronométrique tensoriel (alpha_perp, alpha_par), comparé au Résultat 279 (note V36.1) ;
     vitesse du khronon (Blas, Pujolàs et Sibiryakov 2011), comparée à la valeur 0,0724 c codée dans 07.
  D  Critère de stabilité (x mu)' <= 1, équivalent à l'éq. (54) de Flanagan (2023) : mu_2D le viole pour
     x > 2 + sqrt(3) ; points SPARC concernés ; temps de croissance avec le filtre.
  E  Lois stables ajustées sur SPARC, avec la vraisemblance de 06_sparc_fit.py : coût en -2 ln L.
  F  Système solaire avec la loi stable retenue : xi minimal (Cassini 2026 à 2 sigma, densité à Saturne),
     avec le solveur de 07_audit_v38.py ; contrôle : mu_2D redonne R298.
  G  Ordres de grandeur : PPN locaux avec filtre, borne BBN sur c2 (alpha local nul), khronon en régime profond,
     coupure Tcherenkov due au filtre.

Usage : python scripts/13_action_selle1_v42.py          (environ 5 minutes ; écrit results/action_selle1_v42.json)
        python scripts/13_action_selle1_v42.py --fast   (A, B, C, D, G seulement ; n'écrit rien)
"""
import argparse
import importlib.util
import json
import os
import sys
import time

import numpy as np
import yaml
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import gammainc

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "action_selle1_v42.json")

G, C = 6.67430e-11, 2.99792458e8
GMSUN = 1.32712440018e20
AU, PC = 1.495978707e11, 3.0856775814913673e16
KAU, KPC_M = 1e3 * AU, 1e3 * PC
YR = 365.25 * 86400.0

with open(os.path.join(BASE, "constants.yaml"), encoding="utf-8") as _f:
    CONST = yaml.safe_load(_f)
FUND, REF = CONST["fundamental_constants"], CONST["reference_systems"]
A0 = FUND["a0_2d_si"]
G_MW = REF["milky_way"]["g_mw_si"]
H_LAMBDA = REF["h_lambda_s1"]
C2, C2_MIN, C2_MAX = FUND["c2_canonical"], FUND["c2_range"]["min"], FUND["c2_range"]["max"]
XI_A = FUND["xi_branch_a_pc"] * PC
XI_SAT = FUND["xi_saturn_bound_kau"] * KAU
XI_BP_MAX = FUND["xi_branch_b_prime_range_kau"]["max"] * KAU
SATURN_AU = REF["saturn"]["semi_major_axis_au"]
Q2_LIMIT = REF["saturn"]["cassini_q2_2026_s2"] + 2 * REF["saturn"]["cassini_q2_2026_sigma_s2"]
RHO_SATURN = REF["saturn"]["dark_density_max_g_cm3"]
ALPHA1_MAX, ALPHA2_MAX = 4e-5, 1.6e-9   # bornes de pulsars citées par la Note 6 (non recalculées ici)
PULSAR_ORBIT_M = 1e9                    # ordre de grandeur d'une orbite de pulsar binaire serré


def _load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", f"{name}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def r4(v):
    if isinstance(v, dict):
        return {str(k): r4(x) for k, x in v.items()}
    if isinstance(v, (list, tuple, np.ndarray)):
        return [r4(x) for x in v]
    if isinstance(v, (bool, np.bool_)):
        return bool(v)
    if isinstance(v, (int, np.integer)):
        return int(v)
    if isinstance(v, (float, np.floating)):
        return float(f"{float(v):.6g}")
    return v


# ======================================================================= A. Lagrangien fermé
def mu2d(x):
    s = np.sqrt(2 * np.asarray(x, float))
    return np.where(s < 1e-3, s**2 / 2 - s**3 / 3 + s**4 / 8, -np.expm1(-s) - s * np.exp(-s))


def xmu_prime_mu2d(x):
    """d(x mu_2D)/dx = 1 - (1 + s - s^2/2) e^-s (exact, mu_2D' = e^-s)."""
    s = np.sqrt(2 * np.asarray(x, float))
    return np.where(s < 1e-3, s**2 - 5 * s**3 / 6, 1 - (1 + s - s * s / 2) * np.exp(-s))


def H_mu2d(x):
    """H(z) = int_0^z (1 - mu_2D(sqrt z')) dz', écrit en x = sqrt z : 30 P(5, s) + (s^4/4) e^-s."""
    s = np.sqrt(2 * np.asarray(x, float))
    return 30 * gammainc(5, s) + 0.25 * s**4 * np.exp(-s)


def section_a():
    xs = np.geomspace(1e-3, 60, 25)
    quad_err = max(abs(H_mu2d(x) - quad(lambda t: 2 * t * (1 - float(mu2d(t))), 0, x, limit=200,
                                         epsabs=0, epsrel=1e-13)[0]) / H_mu2d(x) for x in xs)
    x = np.geomspace(1e-6, 1e4, 200001)
    small = np.geomspace(1e-5, 1e-3, 20)
    eps = 30 * A0**2 / (8 * np.pi * G)
    rho_l = 3 * H_LAMBDA**2 * C**2 / (8 * np.pi * G)
    return {
        "H_closed_form": "H = 30 P(5,s) + (s^4/4) e^-s = 30 - e^-s (s^4 + 5 s^3 + 15 s^2 + 30 s + 30), s = sqrt(2x), x = sqrt(z)",
        "max_rel_error_H_vs_quadrature": quad_err,
        "H_at_x_1e4": float(H_mu2d(1e4)),
        "H_infinity": 30.0,
        "deep_limit_max_rel_error_vs_x2_minus_2x3_over_3": float(np.max(np.abs(H_mu2d(small) / (small**2 - 2 * small**3 / 3) - 1))),
        "min_mu_over_grid": float(mu2d(x).min()), "max_mu_over_grid": float(mu2d(x).max()),
        "min_xmu_prime_over_grid": float(xmu_prime_mu2d(x).min()),
        "elliptic_everywhere": bool((xmu_prime_mu2d(x) > 0).all() and (mu2d(x) > 0).all()),
        "saturation_energy_density_J_m3": eps,
        "rho_lambda_c2_J_m3": rho_l,
        "saturation_over_rho_lambda": eps / rho_l,
        "same_as_10_a0sq_over_cHLambda_sq": 10 * (A0 / (C * H_LAMBDA))**2,
    }


# ======================================================================= B. Cohérence variationnelle
def variational_check(n=48, L=1.0, xi=0.06, grad_rms=6.0, seed=20261218):
    """Grille spectrale 2D périodique, a0 = 1. S[phi] = sum[-|grad phi|^2 + H(|O grad phi|)] dA.

    E_double = 2[Lap phi - div O((1 - mu) A)], A = O grad phi  (équation de 07_audit_v38.py)
    E_single = 2[Lap phi - div((1 - mu) A)]                     (filtre appliqué une seule fois)
    """
    rng = np.random.default_rng(seed)
    k = 2 * np.pi * np.fft.fftfreq(n, d=L / n)
    kd = k.copy()
    kd[n // 2] = 0.0
    KX, KY = np.meshgrid(kd, kd, indexing="ij")
    KF = np.meshgrid(k, k, indexing="ij")
    O = 1 / (1 + xi**2 * (KF[0]**2 + KF[1]**2))
    dA = (L / n)**2
    f2, if2 = np.fft.fft2, np.fft.ifft2

    def grad(f):
        h = f2(f)
        return if2(1j * KX * h).real, if2(1j * KY * h).real

    def div(ax, ay):
        return if2(1j * KX * f2(ax) + 1j * KY * f2(ay)).real

    def filt(f):
        return if2(O * f2(f)).real

    def field(scale):
        env = np.exp(-(KF[0]**2 + KF[1]**2) / (2 * (6 * 2 * np.pi / L)**2))
        f = if2(env * (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))).real
        gx, gy = grad(f)
        return f * scale / np.sqrt(np.mean(gx**2 + gy**2))

    def action(phi):
        gx, gy = grad(phi)
        ax, ay = filt(gx), filt(gy)
        return float(np.sum(-(gx**2 + gy**2) + H_mu2d(np.hypot(ax, ay))) * dA)

    def euler(phi, double=True):
        gx, gy = grad(phi)
        ax, ay = filt(gx), filt(gy)
        m = 1 - mu2d(np.hypot(ax, ay))
        if double:
            return 2 * (div(gx, gy) - div(filt(m * ax), filt(m * ay)))
        return 2 * (div(gx, gy) - div(m * ax, m * ay))

    phi = field(grad_rms)
    etas = [field(1.0) for _ in range(3)]
    amp = np.hypot(*[filt(g) for g in grad(phi)])
    eps = 1e-4
    dir_err = []
    for eta in etas:
        fd = (action(phi + eps * eta) - action(phi - eps * eta)) / (2 * eps)
        an = float(np.sum(euler(phi) * eta) * dA)
        dir_err.append(abs(fd - an) / abs(an))

    def asym(double):
        jv = lambda v: (euler(phi + eps * v, double) - euler(phi - eps * v, double)) / (2 * eps)
        a12, a21 = float(np.sum(etas[1] * jv(etas[0]))), float(np.sum(etas[0] * jv(etas[1])))
        return abs(a12 - a21) / max(abs(a12), abs(a21))

    return {"grid": n, "xi_over_box": xi / L, "filtered_acceleration_range_over_a0": [float(amp.min()), float(amp.max())],
            "directional_derivative_max_rel_error_double_filter": max(dir_err),
            "jacobian_asymmetry_double_filter": asym(True),
            "jacobian_asymmetry_single_filter": asym(False)}


# ======================================================================= C. Dictionnaire khronométrique
def cs2_bps(alpha, c2):
    """Mode scalaire de la théorie khronométrique à beta = 0 (BPS 2011, éq. 5.7) : (lambda-1)(2-alpha)/((3 lambda-1) alpha)."""
    return c2 * (2 - alpha) / (alpha * (2 + 3 * c2))


def hessian_alpha(xe, h=1e-4):
    """alpha_ij = d^2 H(|b|^2) / db_i db_j en b = x_e e_z (a0 = 1), par différences finies : (radial, tangentiel)."""
    f = lambda bx, bz: float(H_mu2d(np.hypot(bx, bz)))
    rad = (f(0, xe + h) - 2 * f(0, xe) + f(0, xe - h)) / h**2
    tan = (f(h, xe) - 2 * f(0, xe) + f(-h, xe)) / h**2
    return rad, tan


def section_c(cs_repo):
    xe = G_MW / A0
    rad, tan = hessian_alpha(xe)
    ap, aq, av = float(2 * (1 - mu2d(xe))), float(2 * (1 - xmu_prime_mu2d(xe))), float(1 / mu2d(xe) - 1)
    c4_legacy = float(2 * (1 - mu2d(G_MW / 0.875e-10)))   # a0 = 0,875e-10 : valeur retirée, diagnostic seulement
    return {
        "x_e": xe, "mu_2D_x_e": float(mu2d(xe)), "xmu_prime_x_e": float(xmu_prime_mu2d(xe)),
        "alpha_perp_x_e": ap, "alpha_par_x_e": aq, "alpha_result279_V36_1_x_e": av,
        "hessian_check_alpha_par_alpha_perp": [rad, tan],
        "G_eff_over_G_perp_exact_1_over_mu": float(1 / mu2d(xe)),
        "G_eff_over_G_par_exact_1_over_xmu_prime": float(1 / xmu_prime_mu2d(xe)),
        "G_eff_over_G_from_result279_dictionary": 1 / (1 - av / 2),
        "c_s_perp_over_c_bps": float(np.sqrt(cs2_bps(ap, C2))),
        "c_s_par_over_c_bps": float(np.sqrt(cs2_bps(aq, C2))),
        "c_s_perp_over_c_decoupling": float(np.sqrt(C2 / ap)),
        "c_s_repo_over_c": cs_repo,
        "c4_with_retracted_a0_0p875": c4_legacy,
        "sqrt_2c2_over_c4_retracted": float(np.sqrt(2 * C2 / c4_legacy)),
        "c_s_bps_with_retracted_c4": float(np.sqrt(cs2_bps(c4_legacy, C2))),
    }


# ======================================================================= D. Stabilité
def section_d(sparc_rows=None):
    xc, sc = 2 + np.sqrt(3), 1 + np.sqrt(3)
    x = np.geomspace(1e-3, 1e4, 400001)
    over = xmu_prime_mu2d(x) - 1
    i = int(np.argmax(over))
    a_perp8, a_par8 = float(2 * (1 - mu2d(8.0))), float(2 * (1 - xmu_prime_mu2d(8.0)))
    t_star = brentq(lambda t: 1 - t / 2 - np.exp(-t), 0.5, 1.99)
    xs = np.geomspace(1e-3, 1e4, 200001)
    simple_max = float(np.max(-1 / (1 + xs)**2))    # (x mu)' - 1 = -1/(1+x)^2 pour mu = x/(1+x)
    out = {
        "x_c_exact": xc, "x_c_formula": "2 + sqrt(3)", "s_c": sc, "g_c_m_s2": xc * A0,
        "xmu_prime_at_x_c_minus_1": float(xmu_prime_mu2d(xc) - 1),
        "worst_x_grid": float(x[i]), "worst_excess_grid": float(over[i]), "worst_excess_exact_3_exp_minus_4": 3 * np.exp(-4),
        "alpha_perp_at_8": a_perp8, "alpha_par_at_8": a_par8,
        "unstable_cone_half_angle_deg_at_8": float(np.degrees(np.arctan(np.sqrt(-a_par8 / a_perp8)))),
        "x_e_stable": bool(xmu_prime_mu2d(G_MW / A0) < 1),
        "mcgaugh_violation_y_star": t_star**2, "mcgaugh_t_star": t_star,
        "standard_mu_violation_x_star": float(np.sqrt((np.sqrt(5) - 1) / 2)),
        "simple_mu_max_of_xmu_prime_minus_1": simple_max,
    }
    growth = {"theta_non_filtre": {}, "theta_filtre": {}}
    for c2 in (C2_MIN, C2, 0.074):
        for kx in (1.0, 10.0):
            k2f = 1 / (1 + kx**2)**2
            alpha = a_par8 * k2f
            for variant, lam in (("theta_non_filtre", c2), ("theta_filtre", c2 * k2f)):
                gamma = C * kx / XI_A * np.sqrt(lam * (2 - alpha) / ((2 + 3 * lam) * abs(alpha)))
                growth[variant][f"c2={c2:g}, k={kx:g}/xi"] = 1 / gamma / YR
    out["efold_time_yr_at_x8_xi_40pc"] = growth
    out["mw_radius_kpc_g_equals_g_c_if_vc_220kms"] = (220e3)**2 / (xc * A0) / KPC_M   # V_c = 220 km/s : hypothèse
    # Près du Soleil, le champ filtré est la somme du champ galactique et du champ solaire filtré, au plus GM/(2 xi^2).
    xe = G_MW / A0
    out["x_bar_max_near_sun"] = {lab: xe + GMSUN / (2 * xi**2) / A0
                                 for lab, xi in (("8.3 kau", XI_SAT), ("14 kau", XI_BP_MAX), ("40 pc", XI_A))}
    out["xi_kau_below_which_sun_neighbourhood_unstable"] = np.sqrt(GMSUN / (2 * (xc - xe) * A0)) / KAU
    if sparc_rows is not None:
        gobs = [r[:, 1]**2 * 1e6 / (r[:, 0] * KPC_M) for r in sparc_rows]
        hit = [int((g > xc * A0).sum()) for g in gobs]
        out["sparc_points_total"] = int(sum(len(g) for g in gobs))
        out["sparc_points_above_g_c"] = int(sum(hit))
        out["sparc_fraction_above_g_c"] = sum(hit) / sum(len(g) for g in gobs)
        out["sparc_galaxies_with_points_above_g_c"] = int(sum(h > 0 for h in hit))
        out["sparc_galaxies"] = len(gobs)
    return out


# ======================================================================= E. Lois stables et SPARC
H_C = (2 + np.sqrt(3)) * (2 + np.sqrt(3)) * np.exp(-(1 + np.sqrt(3)))   # x (1 - mu_2D) en x_c


def mu2d_stab(x):
    """mu_2D jusqu'à x_c = 2 + sqrt 3, puis 1 - h_c/x : (x mu)' = 1 au-delà (limite marginale)."""
    x = np.asarray(x, float)
    return np.where(x <= 2 + np.sqrt(3), mu2d(x), 1 - H_C / np.maximum(x, 1e-300))


def mu_family(x, n):
    """mu_n = 1 - h_n/x, h_n' = (1 + 2x/n)^-n : stable pour tout x ; n = 2 donne x/(1+x)."""
    x = np.asarray(x, float)
    h = n / (2 * (n - 1)) * -np.expm1((1 - n) * np.log1p(2 * x / n))
    small = x < 1e-6
    return np.where(small, x - 2 * (n + 1) / (3 * n) * x**2, 1 - h / np.where(small, 1.0, x))


def nu_mcgaugh(y):
    return 1 / (1 - np.exp(-np.sqrt(np.asarray(y, float))))


T_STAR = brentq(lambda t: 1 - t / 2 - np.exp(-t), 0.5, 1.99)
Y_STAR = T_STAR**2
D_MAX = float(Y_STAR * (nu_mcgaugh(Y_STAR) - 1))


def nu_mcgaugh_stab(y, eps=0.0):
    """McGaugh jusqu'à y*, puis g = g_bar + (D_max + eps ln(y/y*)) a0.

    eps = 0 : d(g)/d(g_bar) = 1 au-delà de y* (limite marginale, alpha_par = 0) ;
    eps > 0 : d(g)/d(g_bar) = 1 + eps/y > 1 (strictement stable)."""
    y = np.asarray(y, float)
    tail = (y + D_MAX + eps * np.log(np.maximum(y, Y_STAR) / Y_STAR)) / np.maximum(y, 1e-300)
    return np.where(y <= Y_STAR, nu_mcgaugh(y), tail)


EPS_STRICT = 0.01   # pente résiduelle de la version strictement stable (choix de cette note, non ajusté)


def mu_from_nu(nu):
    y = np.geomspace(1e-12, 1e8, 60001)
    lx, lm = np.log(y * nu(y)), -np.log(nu(y))
    return lambda x: np.exp(np.interp(np.log(np.asarray(x, float)), lx, lm))


def family_profile(fit, ref, tab):
    """Profil de -2 ln L en n (a0 et sigma_int libres à chaque n), puis affinage borné en log10(n - 1)."""
    from scipy.optimize import minimize_scalar
    cache = {}

    def m2(u):
        if u not in cache:
            cache[u] = fit.best(lambda e: tab(lambda x: mu_family(x, 1 + 10 ** u)), [-10.0, -1.44])
        return cache[u]["m2"]

    grid = np.log10(np.array([0.3, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 6.0, 9.0, 30.0]))
    vals = [m2(float(u)) for u in grid]
    i = int(np.argmin(vals))
    lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
    best_u = minimize_scalar(m2, bounds=(lo, hi), method="bounded", options={"xatol": 1e-3}).x
    b = dict(cache[min(cache, key=lambda u: cache[u]["m2"])])
    u_best = min(cache, key=lambda u: cache[u]["m2"])
    b["k"] = 3
    b["shape"] = [u_best]
    return b, {f"n={1 + 10 ** u:.3g}": cache[u]["m2"] - ref["m2"] for u in sorted(cache)}, float(best_u)


def section_e(s6, meta, rows):
    fit = s6.Fit(meta, rows)
    ref = fit.best(lambda e: s6.nu_mcgaugh, [-9.95, -1.44])
    tab = s6.tabulated_nu
    fam, profile, _ = family_profile(fit, ref, tab)
    runs = {
        "mcgaugh": ref,
        "mu2d": fit.best(lambda e: tab(mu2d), [-10.1, -1.44]),
        "mu2d_stabilisee": fit.best(lambda e: tab(mu2d_stab), [-10.1, -1.44]),
        "mcgaugh_stabilisee": fit.best(lambda e: nu_mcgaugh_stab, [-9.95, -1.44]),
        "mcgaugh_stabilisee_stricte": fit.best(lambda e: (lambda y: nu_mcgaugh_stab(y, EPS_STRICT)), [-9.95, -1.44]),
        "simple": fit.best(lambda e: s6.nu_simple, [-9.95, -1.44]),
        "famille_stable_n": fam,
    }
    stable = {"mcgaugh": False, "mu2d": False, "mu2d_stabilisee": "marginal", "mcgaugh_stabilisee": "marginal",
              "mcgaugh_stabilisee_stricte": True, "simple": True, "famille_stable_n": True}
    out = {}
    for name, b in runs.items():
        d2 = b["m2"] - ref["m2"]
        out[name] = {"a0_m_s2": b["a0"], "sigma_int_dex": b["sint"], "rms_dex": b["rms"], "k": b["k"],
                     "delta_m2lnL_vs_mcgaugh": d2, "delta_AIC_vs_mcgaugh": d2 + 2 * (b["k"] - ref["k"]),
                     "stable_khronometric": stable[name]}
    n = 1 + 10 ** fam["shape"][0]
    out["famille_stable_n"].update({"n": n, "tail_coefficient_C": n / (2 * (n - 1))})
    out["famille_stable_n_profile_delta_m2lnL"] = profile
    out["mcgaugh_stabilisee_stricte"]["eps"] = EPS_STRICT
    out["n_galaxies"], out["n_points"] = fit.ng, fit.N
    out["mcgaugh_stab_y_star"], out["mcgaugh_stab_D_max"] = Y_STAR, D_MAX
    out["mu2d_stab_h_c"] = H_C
    return out


# ======================================================================= F. Système solaire (solveur de 07)
def solar_system(mu_fun, a0, label):
    m7 = _load("07_audit_v38")
    m7.mu2d = mu_fun
    x = np.geomspace(1e-9, 1e7, 40001)
    lx, ly = np.log(x), np.log(x * mu_fun(x))
    m7.nu2d = lambda y: np.exp(np.interp(np.log(np.asarray(y, float)), ly, lx)) / np.asarray(y, float)

    def xi_for(target, which):
        f = lambda t: np.log(m7.quadrupole(np.exp(t) * KAU, a0=a0)[which] / target)
        return float(np.exp(brentq(f, np.log(1.0), np.log(60.0), xtol=1e-3)))

    q15 = m7.quadrupole(15 * KAU, a0=a0, n=4000)[0]
    xe = G_MW / a0
    return {"law": label, "a0_m_s2": a0, "x_e": xe, "mu_x_e": float(mu_fun(xe)),
            "xi_min_cassini_2026_2sigma_kau": xi_for(Q2_LIMIT, 0),
            "xi_min_saturn_density_kau": xi_for(RHO_SATURN, 1),
            "Q2_at_40pc_s-2": q15 * (15 * KAU / XI_A)**3}


# ======================================================================= G. Ordres de grandeur
def section_g(alpha_bg, c2=C2):
    ppn = {}
    for xl, xi in (("8.3 kau", XI_SAT), ("14 kau", XI_BP_MAX), ("40 pc", XI_A)):
        for rl, r in (("1 UA", AU), ("Saturne", SATURN_AU * AU), ("pulsar binaire 1e9 m", PULSAR_ORBIT_M)):
            k2f = 1 / (1 + (xi / r)**2)**2
            a, lam_f = alpha_bg * k2f, c2 * k2f
            a2, a2f = a * (a - c2) / (2 * c2), a * (a - lam_f) / (2 * lam_f)
            ppn[f"xi={xl}, r={rl}"] = {"alpha_eff": a, "alpha1": -4 * a, "alpha2": a2, "alpha2_theta_filtre": a2f,
                                       "alpha1_over_bound": 4 * a / ALPHA1_MAX,
                                       "alpha2_over_bound": abs(a2) / ALPHA2_MAX,
                                       "alpha2_theta_filtre_over_bound": abs(a2f) / ALPHA2_MAX}
    bbn = {f"{eps:.0%}": 2 * eps / (3 * (1 - eps)) for eps in (0.05, 0.10, 0.13)}
    deep = {}
    for c2v in (C2_MIN, c2):
        for v in (30.0, 200.0):
            beta = v * 1e3 / C
            xq = brentq(lambda t: cs2_bps(2 * (1 - float(mu2d(t))), c2v) - beta**2, 1e-12, 50)
            deep[f"c2={c2v:g}, v={v:g} km/s"] = {"x": xq, "g_m_s2": xq * A0}
    kstar = np.sqrt(np.sqrt(alpha_bg * (1 + 2 * c2) / c2) - 1)
    return {"ppn_local_filtered": ppn, "c2_max_bbn_alpha_local_0": bbn, "c2_corridor_repo_max": C2_MAX,
            "deep_mond_khronon_slower_than_v": deep,
            "cherenkov_theta_non_filtre_superluminal_above_k_xi": kstar,
            "cherenkov_theta_non_filtre_subluminal_wavelength_min_pc_branch_A": 2 * np.pi * FUND["xi_branch_a_pc"] / kstar,
            "cherenkov_theta_filtre_c_s_short_scales_over_c": float(np.sqrt(c2 / alpha_bg))}


# ======================================================================= driver
def run(fast=False):
    t0 = time.time()
    m7 = _load("07_audit_v38")
    cs_repo = m7.black_hole.__defaults__[0]
    out = {"script": "scripts/13_action_selle1_v42.py", "a0_m_s2": A0, "g_mw_m_s2": G_MW, "c2": C2}
    out["A_lagrangien"] = section_a()
    out["B_variationnel"] = variational_check()
    out["C_dictionnaire"] = section_c(cs_repo)
    s6 = meta = rows = None
    if not fast:
        s6 = _load("06_sparc_fit")
        meta, rows, _ = s6.load_sample()
    out["D_stabilite"] = section_d(rows)
    xe = G_MW / A0
    out["G_ordres_de_grandeur_mu2d"] = section_g(max(2 * (1 - float(mu2d(xe))), abs(2 * (1 - float(xmu_prime_mu2d(xe))))))
    if not fast:
        e = section_e(s6, meta, rows)
        out["E_sparc"] = e
        strict = {k: v for k, v in e.items() if isinstance(v, dict) and v.get("stable_khronometric") is True}
        best = min(strict, key=lambda k: strict[k]["delta_m2lnL_vs_mcgaugh"])
        n = e["famille_stable_n"]["n"]
        laws = {"mcgaugh_stabilisee_stricte": mu_from_nu(lambda y: nu_mcgaugh_stab(y, EPS_STRICT)),
                "famille_stable_n": lambda x: mu_family(x, n), "simple": lambda x: mu_family(x, 2.0)}
        out["F_systeme_solaire"] = {"controle_mu2d": solar_system(mu2d, A0, "mu2d"),
                                    "loi_stable_retenue": solar_system(laws[best], e[best]["a0_m_s2"], best),
                                    "famille_stable_n": solar_system(laws["famille_stable_n"],
                                                                     e["famille_stable_n"]["a0_m_s2"], "famille_stable_n")}
        law, a_b = laws[best], e[best]["a0_m_s2"]
        xb, h = G_MW / a_b, 1e-5
        xmp = ((xb + h) * law(xb + h) - (xb - h) * law(xb - h)) / (2 * h)
        out["G_ordres_de_grandeur_loi_stable"] = dict(section_g(max(2 * (1 - float(law(xb))), 2 * (1 - float(xmp)))),
                                                      law=best, alpha_perp_x_e=2 * (1 - float(law(xb))),
                                                      alpha_par_x_e=2 * (1 - float(xmp)))
    out["references"] = [
        "Blanchet & Marsat 2011, Phys. Rev. D 84, 044056 (arXiv:1107.5264)",
        "Blas, Pujolas & Sibiryakov 2011, JHEP 04, 018 (arXiv:1007.3503)",
        "Bonetti & Barausse 2015, Phys. Rev. D 91, 084053 (arXiv:1502.05554)",
        "Flanagan 2023, arXiv:2302.14846",
        "Blanchet & Skordis 2024, arXiv:2404.06584",
    ]
    print(f"durée : {time.time() - t0:.0f} s", file=sys.stderr)   # hors JSON, pour que le fichier reste déterministe
    return r4(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fast", action="store_true")
    a = ap.parse_args()
    res = run(fast=a.fast)
    if not a.fast:
        with open(OUT, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=2, ensure_ascii=False)
            f.write("\n")
    print(json.dumps(res, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
