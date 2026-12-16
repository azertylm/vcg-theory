"""
07_audit_v38.py
---------------
Recomputes the audited numbers of VCG V38.3 from constants.yaml.

  297-298  Solar System quadrupole Q2(xi) and phantom density, doubly filtered AQUAL equation
  303      Closed law mu_2D fitted to SPARC (uses 06_sparc_fit.py), and wide-binary boosts
  304      Dust budget of the phase flip phi: 0 -> 1, and recoil-weighted quench criterion
  305      Smallest boson mass allowed for the complex field of Saddle 0
  306      Translation of the public Gaia DR4 analysis into xi, and the corrected side results

Usage: python scripts/07_audit_v38.py            (about a minute)
"""
import importlib.util
import os

import numpy as np
import yaml
from numpy.polynomial import chebyshev as Ch
from numpy.polynomial.legendre import Legendre, leggauss
from scipy.integrate import solve_ivp
from scipy.interpolate import RegularGridInterpolator
from scipy.linalg import solve_banded
from scipy.optimize import brentq

G, C, HBAR = 6.67430e-11, 2.99792458e8, 1.054571817e-34
GMSUN, MSUN = 1.32712440018e20, 1.98847e30
AU, PC = 1.495978707e11, 3.0856775814913673e16
KPC, MPC, GYR = 1e3 * PC, 1e6 * PC, 3.15576e16
KAU = 1e3 * AU
H0 = 67.4e3 / MPC
A0_LEGACY = 0.875e-10   # value used in notes V25-V37, kept only for comparison
_trapz = np.trapezoid if hasattr(np, "trapezoid") else np.trapz   # NumPy 1.x and 2.x

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "constants.yaml"), encoding="utf-8") as _f:
    CONSTANTS = yaml.safe_load(_f)
_FUND, _REF = CONSTANTS["fundamental_constants"], CONSTANTS["reference_systems"]
A0, C2 = _FUND["a0_2d_si"], _FUND["c2_canonical"]
G_MW, G_MW_GAIA = _REF["milky_way"]["g_mw_si"], _REF["milky_way"]["g_mw_gaia_edr3_si"]
H_LAMBDA = _REF["h_lambda_s1"]
Q2_OBS, Q2_SIGMA = _REF["saturn"]["cassini_q2_2026_s2"], _REF["saturn"]["cassini_q2_2026_sigma_s2"]
RHO_SATURN = _REF["saturn"]["dark_density_max_g_cm3"]


# ---------------------------------------------------------------- closed law
def mu2d(x):
    s = np.sqrt(2 * np.asarray(x, float))
    return np.where(s < 1e-3, s**2 / 2 - s**3 / 3 + s**4 / 8, -np.expm1(-s) - s * np.exp(-s))


_LX = np.linspace(np.log(1e-9), np.log(1e7), 40001)
_LY = np.log(np.exp(_LX) * mu2d(np.exp(_LX)))


def nu2d(y):
    """nu(y) = x/y with x mu_2D(x) = y."""
    y = np.asarray(y, float)
    x = np.exp(np.interp(np.log(y), _LY, _LX))
    for _ in range(3):
        m = mu2d(x)
        x = x - (x * m - y) / (m + x * np.exp(-np.sqrt(2 * x)))
    return x / y


# ---------------------------------------------------------------- filtered field equation
def external_field(g_mw, a0):
    xe = g_mw / a0
    ye = xe * float(mu2d(xe))
    h = 1e-5
    slope = (float(nu2d(ye * (1 + h))) - float(nu2d(ye * (1 - h)))) / (2 * h)
    return ye, float(nu2d(ye)), slope


def solve_point_mass(xi, gm=GMSUN, mode="AQUAL", g_mw=G_MW, a0=A0, n=3000, lmax=14, nang=80,
                     vmin=1e-4, vmax=3e3, tol=1e-9):
    """Point mass in a uniform external field, operator O_xi = (1 - xi^2 Lap)^-1 applied on input and output.

    AQUAL : Lap psi = 4 pi G rho + div O[(mu - 1) A],  A = O grad(total potential)
    QUMOND: Lap psi = 4 pi G rho - div O[(nu - 1) A],  A = O g_N
    Returns r, the l=0 and l=2 parts of the extra potential and its l=0 source.
    """
    ye, ne, _ = external_field(g_mw, a0)
    ge = g_mw if mode == "AQUAL" else ye * a0
    t = np.linspace(np.log(vmin), np.log(vmax), n)
    h, v = t[1] - t[0], np.exp(t)
    r = v * xi
    u, w = leggauss(nang)
    s_ = np.sqrt(1 - u**2)
    ell = np.arange(lmax + 1)
    pl = np.array([Legendre.basis(k)(u) for k in ell])
    dpl = np.array([Legendre.basis(k).deriv()(u) if k else 0 * u for k in ell])
    proj = (2 * ell[:, None] + 1) / 2 * pl * w
    projd = (2 * ell[:, None] + 1) / 2 * dpl * s_ * w

    def ddt(f):
        return np.gradient(f, h, axis=0, edge_order=2)

    def solve(k, kind, rhs):
        lo, di, up = 1 / h**2 - 1 / (2 * h), -2 / h**2 - k * (k + 1.0), 1 / h**2 + 1 / (2 * h)
        e2 = v**-2
        if kind == "filter":
            a, b, c, rhs = -e2 * lo, 1 - e2 * di, -e2 * up, rhs.copy()
        else:
            a, b, c, rhs = np.full(n, lo), np.full(n, di), np.full(n, up), rhs * v**2
        ab = np.zeros((3, n))
        ab[0, 1:], ab[1], ab[2, :-1] = c[:-1], b, a[1:]
        ab[1, 0], ab[0, 1] = b[0] - 2 * h * k * a[0], c[0] + a[0]
        if kind == "filter":
            ab[1, -1], ab[2, -2] = 1, 0
        else:
            ab[1, -1], ab[2, -2] = b[-1] - 2 * h * (k + 1) * c[-1], a[-1] + c[-1]
        return solve_banded((1, 1), ab, rhs)

    f = np.where(v < 1e-3, v**2 / 2 - v**3 / 3 + v**4 / 8, -np.expm1(-v) - v * np.exp(-v))
    a_star = -gm / r**2 * f
    psi_f = np.zeros((n, lmax + 1))
    for _ in range(200):
        ar = a_star[:, None] + ge * u - (ddt(psi_f) / r[:, None]) @ pl
        at = -ge * s_ + ((psi_f / r[:, None]) @ dpl) * s_
        amp = np.hypot(ar, at)
        if mode == "AQUAL":
            m, me, sign = mu2d(amp / a0) - 1, float(mu2d(g_mw / a0)) - 1, 1
        else:
            m, me, sign = nu2d(amp / a0) - 1, ne - 1, -1
        pr, pt = (m * ar - me * ge * u) @ proj.T, (m * at + me * ge * s_) @ projd.T
        src = sign * (ddt(pr) + 2 * pr + pt) / v[:, None]
        q = np.column_stack([solve(k, "filter", src[:, k]) for k in ell])
        psi = np.column_stack([solve(k, "poisson", q[:, k]) for k in ell]) * xi
        if mode != "AQUAL":
            break
        new = np.column_stack([solve(k, "filter", psi[:, k]) for k in ell])
        err = np.abs(new - psi_f).max() / np.abs(new).max()
        psi_f = new
        if err < tol:
            break
    return r, psi, q


def quadrupole(xi, **kw):
    """Q2 (s^-2) and phantom density (g/cm^3) at the Sun."""
    r, psi, q = solve_point_mass(xi, **kw)
    i = np.searchsorted(r / xi, 3e-3)
    return -3 * psi[i, 2] / r[i]**2, q[i, 0] / xi / (4 * np.pi * G) * 1e-3


def quadrupole_kernels(xi, g_mw=G_MW, a0=A0, single_kernel=False):
    """Independent QUMOND check with the exact radial and angular kernels (or the single kernel of V30.0)."""
    ye, ne, _ = external_field(g_mw, a0)
    ge = ye * a0
    v = np.exp(np.linspace(np.log(1e-6), np.log(60), 6000))
    r = v * xi
    u, w = leggauss(300)
    s_ = np.sqrt(1 - u**2)
    f = np.where(v < 1e-3, v**2 / 2 - v**3 / 3 + v**4 / 8, -np.expm1(-v) - v * np.exp(-v))
    g_s = (GMSUN / r**2 * f)[:, None]
    m = nu2d(np.sqrt(g_s**2 + ge**2 - 2 * g_s * ge * u) / a0) - 1
    pr = m * (-g_s + ge * u) - (ne - 1) * ge * u
    pt = -(m - (ne - 1)) * ge * s_
    e = np.exp(-v)
    if single_kernel:
        kr = kt = np.where(v < 1e-2, v**4 / 24 - v**5 / 30, 1 - (1 + v + v**2 / 2 + v**3 / 6) * e)
    else:
        kr = np.where(v < 3e-3, v**2 / 18, 1 - (1 + v + 4 * v**2 / 9 + v**3 / 9) * e)
        kt = np.where(v < 3e-3, v**2 / 6, 1 - (1 + v + v**2 / 3) * e)
    integrand = kr * ((3 * u**2 - 1) / 2 * pr * w).sum(1) + kt * (u * s_ * pt * w).sum(1)
    return -4.5 * _trapz(integrand / r, np.log(r))


# ---------------------------------------------------------------- wide binaries
_LR = np.log(np.geomspace(0.2, 200, 400))
_MS = np.array([0.5, 0.7, 1.0, 1.4, 2.0, 2.8])


def boost_curve(xi, mass, a0, g_mw=G_MW):
    """Angle-averaged g/g_N around a total mass (solar masses), on the grid exp(_LR) in kau."""
    r, psi, _ = solve_point_mass(xi, gm=mass * GMSUN, a0=a0, g_mw=g_mw, lmax=12, nang=72, vmin=1e-3, tol=1e-8)
    g = 1 + np.gradient(psi[:, 0], np.log(r), edge_order=2) / r / (mass * GMSUN / r**2)
    return np.interp(_LR, np.log(r / KAU), g)


def boost(s_kau, xi, mass, a0, g_mw=G_MW):
    return float(np.interp(np.log(s_kau), _LR, boost_curve(xi, mass, a0, g_mw)))


def mass_splitting(xi, a0, g_mw=G_MW, g_n=1e-11):
    """Excess (%) of a 2.2 Msun pair over a 0.6 Msun pair at the same Newtonian acceleration."""
    heavy, light = (boost(np.sqrt(m * GMSUN / g_n) / KAU, xi, m, a0, g_mw) for m in (2.2, 0.6))
    return (heavy / light - 1) * 100


def boost_simple_qumond(r_kau, mass, a0=1.2e-10, ge=1.785 * 1.2e-10):
    u, w = leggauss(64)
    x = ge / a0
    gn = x * x / (1 + x) * a0
    gi = (mass * GMSUN / (r_kau * KAU)**2)[:, None]
    ar, at = -gi + gn * u, -gn * np.sqrt(1 - u**2)
    y = np.hypot(ar, at) / a0
    return -((0.5 + np.sqrt(0.25 + 1 / y)) * ar * w).sum(1) / 2 / gi[:, 0]


class Dr4Translator:
    """alpha = 0 for Newton, 1 for Simple QUMOND, as in the public DR4 analysis (Kupferberg 2026)."""

    def __init__(self, n=300000, slope=1.6):
        rng = np.random.default_rng(1)
        m = np.clip(np.exp(rng.normal(np.log(1.13), 0.36, n)), 0.5, 2.8)
        lo, hi = 0.35**(1 - slope), 120.0**(1 - slope)
        r = (lo + rng.random(n) * (hi - lo))**(1 / (1 - slope))
        sky = r * np.sqrt(1 - rng.uniform(-1, 1, n)**2)
        keep = (sky > 0.5) & (sky < 30)
        self.m, self.r = m[keep], r[keep]
        self.bin = np.digitize(sky[keep], np.geomspace(0.5, 30, 8)) - 1
        self.ref = np.sqrt(boost_simple_qumond(self.r, self.m)) - 1

    def alpha(self, xi, a0, g_mw=G_MW):
        grid = np.array([boost_curve(xi, m, a0, g_mw) for m in _MS])
        f = RegularGridInterpolator((np.log(_MS), _LR), grid, bounds_error=False, fill_value=None)
        dv = np.sqrt(f(np.column_stack([np.log(self.m), np.log(self.r)]))) - 1
        num = den = 0.0
        for b in range(7):
            k = self.bin == b
            num += k.sum() * dv[k].mean() * self.ref[k].mean()
            den += k.sum() * self.ref[k].mean()**2
        return num / den


# ---------------------------------------------------------------- SPARC
def sparc():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "06_sparc_fit.py")
    if not os.path.exists(path):
        return {"skipped": "06_sparc_fit.py not found next to this script"}
    spec = importlib.util.spec_from_file_location("sparc_fit", path)
    s6 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(s6)
    meta, rows, _ = s6.load_sample()
    fit, nu = s6.Fit(meta, rows), s6.tabulated_nu(mu2d)
    ref = fit.best(lambda e: s6.nu_mcgaugh, [-9.95, -1.44])
    own = fit.best(lambda e: nu, [-10.1, -1.44])

    def fixed(a0):
        return min(fit.galaxies(nu, a0, s)[0] for s in np.linspace(0.033, 0.039, 7)) - ref["m2"]

    # Sensitivity to the mean stellar mass-to-light ratios: the prior centre is shifted by a factor
    def shifted(factor):
        other = s6.Fit(meta, rows)
        other.Vd, other.Vb = other.Vd * np.sqrt(factor), other.Vb * np.sqrt(factor)
        return other.best(lambda e: nu, [-10.1, -1.44])["a0"]

    return {
        "mcgaugh_a0": ref["a0"], "mcgaugh_rms_dex": ref["rms"],
        "mu2d_a0": own["a0"], "mu2d_rms_dex": own["rms"], "mu2d_delta_m2lnL": own["m2"] - ref["m2"],
        "mu2d_delta_at_0p875": fixed(A0_LEGACY),
        "mu2d_delta_at_cHLambda_over_2pi": fixed(C * H_LAMBDA / (2 * np.pi)),
        "mu2d_a0_for_M/L x0.8 and x1.2": [shifted(0.8), shifted(1.2)],
        "Sigma_M (Msun/pc2) at own a0 and at 0.875": [a / (2 * np.pi * G) * PC**2 / MSUN
                                                      for a in (own["a0"], A0_LEGACY)],
    }


# ---------------------------------------------------------------- dust budget
R_MATCH_KPC = 285.0   # outer edge of the phi = 1 bubble, Result 246


def dust_budget(conc=9.0, a0=A0):
    """Milky Way of constants.yaml. Note: e_pol_j was computed in V30.3 with a0 = 0.875e-10."""
    mw = _REF["milky_way"]
    mb, m2, e_pol = mw["m_baryon_msun"] * MSUN, mw["m200_msun"] * MSUN, mw["e_pol_j"]
    rho_c = 3 * H0**2 / (8 * np.pi * G)
    r200 = (3 * m2 / (4 * np.pi * 200 * rho_c))**(1 / 3)
    shape = lambda x: np.log1p(x) - x / (1 + x)
    halo = lambda r: m2 * shape(r * conc / r200) / shape(conc)

    def v_mond(m, r):
        g = G * m / r**2
        return float(np.sqrt(r * nu2d(g / a0) * g)) / 1e3

    r = np.linspace(0.2, R_MATCH_KPC, 6000) * KPC
    m, dm = halo(r), np.gradient(halo(r), r)
    cum = lambda f: np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(r))])
    bound = -cum(G * (m + mb) / r * dm)
    shell = -G * m**2 / (2 * r) - G * mb * m / r
    cold, virial = shell - bound, shell - bound / 2
    times = {}
    for name, work in (("no_cost", 0 * r), ("virialised_halo", np.maximum(virial, 0))):
        speed = np.sqrt(2 * (e_pol * r / r[-1] - work) / m)
        k = r > 2 * KPC
        times[name] = float(_trapz(1 / speed[k], r[k]) / GYR)
    md, r80, r20 = m[-1], 80 * KPC, 20 * KPC
    return {
        "v80_phi1_kms": v_mond(mb, r80), "v80_if_dust_stays_kms": v_mond(mb + halo(r80), r80),
        "excess_dex": 2 * np.log10(v_mond(mb + halo(r80), r80) / v_mond(mb, r80)),
        "v20_phi1_kms": v_mond(mb, r20), "v20_baryons_only_kms": float(np.sqrt(G * mb / r20) / 1e3),
        "dust_mass_inside_msun": md / MSUN, "rest_energy_over_Epol": md * C**2 / e_pol,
        "work_cold_over_Epol": cold[-1] / e_pol, "work_virialised_over_Epol": virial[-1] / e_pol,
        "evacuation_Gyr": times, "kinetic_energy_at_0p0724c_over_Epol": 0.5 * md * (0.0724 * C)**2 / e_pol,
        "free_fall_back_Gyr": [float(np.pi / 2 * x**1.5 / np.sqrt(2 * G * (md + mb)) / GYR) for x in (r200, r[-1])],
    }


# ---------------------------------------------------------------- quench criterion
def r_quench_kpc(v_kms, recoil=1.0, a0=A0):
    return C * v_kms * 1e3 / a0 * np.sqrt(C2 / 60) * recoil / KPC


def quench():
    """Recoil speed of the galaxy that carries the bubble: v q / (1 + q), with q = companion / host."""
    mw, lmc, m31 = _REF["milky_way"]["m200_msun"], _REF["lmc"], _REF["m31_approach"]
    part = lambda companion, host: companion / (companion + host)
    d, v = lmc["separation_kpc"], lmc["v_rel_kms"]
    f = part(lmc["mass_msun"], mw)
    return {
        "LMC_r_quench_without_recoil_kpc": r_quench_kpc(v), "LMC_r_quench_kpc": r_quench_kpc(v, f),
        "LMC_energy_ratio_without_and_with_recoil": [(r_quench_kpc(v) / d)**2, (r_quench_kpc(v, f) / d)**2],
        "M31_approach_r_quench_without_recoil_kpc": r_quench_kpc(m31["v_rel_kms"]),
        "M31_approach_r_quench_MilkyWay_kpc": r_quench_kpc(m31["v_rel_kms"], part(m31["mass_msun"], mw)),
        "M31_approach_r_quench_Andromeda_kpc": r_quench_kpc(m31["v_rel_kms"], part(mw, m31["mass_msun"])),
    }


# ---------------------------------------------------------------- boson mass of Saddle 0
def boson_mass():
    """Half-mode of the wave dark matter cut-off, k = 4.5 (m / 1e-22 eV)^(4/9) Mpc^-1 (Hu, Barkana & Gruzinov 2000)."""
    half_mode = lambda m: 4.5 * (m / 1e-22)**(4 / 9)
    wavelength = lambda m, v_kms: 2 * np.pi * HBAR / 1.602176634e-19 * C / (m * v_kms * 1e3 / C) / KPC
    draft = HBAR / 1.602176634e-19 * C / (_FUND["xi_branch_a_pc"] * PC)
    return {
        "mass_for_50_per_Mpc_eV": 1e-22 * (50 / 4.5)**(9 / 4),
        "draft_mass_hbar_c_over_xi_eV": draft, "draft_half_mode_per_Mpc": half_mode(draft),
        "draft_de_Broglie_kpc_at_200_and_4500_kms": [wavelength(draft, 200), wavelength(draft, 4500)],
    }


# ---------------------------------------------------------------- khronon around a black hole
def black_hole(cs_target=0.0724, n=90):
    """Schwarzschild background, c1 = c3 = 0, decoupling limit, unfiltered; V = x^2 w(x), x = r_s/r.

    c_s^2 (V''/V - 2/x^2) = U''/U with U^2 = 1 - x + V^2; smoothness selects the sonic-regular solution.
    """
    def cheb(xm):
        k = np.arange(n + 1)
        t = np.cos(np.pi * k / n)
        c = np.ones(n + 1)
        c[0] = c[-1] = 2
        c *= (-1.0)**k
        dx = np.subtract.outer(t, t)
        d = np.outer(c, 1 / c) / (dx + np.eye(n + 1))
        d -= np.diag(d.sum(1))
        return xm * (t + 1) / 2, d * 2 / xm

    coef = xp = None
    for cs in [5, 3, 2, 1.5, 1.2, 1, .85, .7, .6, .5, .42, .35, .3, .25, .21, .18, .155, .135, .12, .107, .096,
               .087, .079, cs_target]:
        cs2, xm = cs * cs, 1.25 if cs >= 1 else max(0.28, min(1.2, 3 * cs / (1 + cs) + 0.12))
        x, d = cheb(xm)
        d2 = d @ d
        w = np.full(n + 1, 3 * np.sqrt(3) / 16) if coef is None else Ch.chebval(np.minimum(2 * x / xp - 1, 1), coef)
        for _ in range(80):
            w1, w2 = d @ w, d2 @ w
            v, v1, v2 = x**2 * w, 2 * x * w + x**2 * w1, 2 * w + 4 * x * w1 + x**2 * w2
            u2, lin = 1 - x + v * v, x**2 * w2 + 4 * x * w1
            b = u2 * (v1**2 + v * v2) - (v * v1 - 0.5)**2
            col = lambda a: a[:, None]
            dv, dv1 = np.diag(x**2), np.diag(2 * x) + col(x**2) * d
            dv2, dlin = 2 * np.eye(n + 1) + 4 * col(x) * d + col(x**2) * d2, col(x**2) * d2 + 4 * col(x) * d
            du2 = 2 * col(v) * dv
            db = du2 * col(v1**2 + v * v2) + col(u2) * (2 * col(v1) * dv1 + col(v2) * dv + col(v) * dv2) \
                - 2 * col(v * v1 - 0.5) * (col(v1) * dv + col(v) * dv1)
            res = cs2 * lin * u2**2 - v * b
            jac = cs2 * (dlin * col(u2**2) + col(2 * lin * u2) * du2) - dv * col(b) - col(v) * db
            safe = np.where(x == 0, 1, x)
            res, jac = res / safe, jac / col(safe)
            i = np.argmin(x)
            res[i], jac[i] = w1[i], d[i]
            step = np.linalg.solve(jac, -res)
            w = w + min(1, 0.5 * max(1, np.abs(w).max()) / np.abs(step).max()) * step
            if np.abs(step).max() < 1e-11 * max(1, np.abs(w).max()):
                break
        coef, xp = Ch.chebfit(2 * x / xm - 1, w, n), xm
    wf = lambda z: Ch.chebval(2 * z / xm - 1, coef)
    dwf = lambda z: Ch.chebval(2 * z / xm - 1, Ch.chebder(coef)) * 2 / xm
    gap = lambda z: (z * z * wf(z))**2 * (1 - cs2) - cs2 * (1 - z)
    z = np.linspace(1e-3, xm, 4000)
    k = np.where(np.diff(np.sign(gap(z))) != 0)[0][0]
    x_sonic = brentq(gap, z[k], z[k + 1])

    def rhs(x_, y):
        v_, p = y
        u2_ = 1 - x_ + v_ * v_
        return [p, v_ * ((v_ * p - 0.5)**2 / u2_ - p * p - 2 * cs2 * u2_ / x_**2) / (v_ * v_ - cs2 * u2_)]

    stop = lambda x_, y: 1 - x_ + y[0]**2 - 1e-8
    stop.terminal = True
    sol = solve_ivp(rhs, [xm, 2.5], [xm**2 * wf(xm), 2 * xm * wf(xm) + xm**2 * dwf(xm)], events=stop,
                    rtol=1e-10, atol=1e-12)
    return {"r_sonic_over_rs": 1 / x_sonic, "r_universal_horizon_over_rs": 1 / sol.t[-1]}


# ---------------------------------------------------------------- driver
def clean(v):
    """Plain Python numbers with four significant digits, ready for JSON."""
    if isinstance(v, dict):
        return {str(k): clean(x) for k, x in v.items()}
    if isinstance(v, (list, tuple, np.ndarray)):
        return [clean(x) for x in v]
    if isinstance(v, (float, np.floating)):
        return float(f"{float(v):.4g}")
    return v


def xi_min(g_mw=G_MW):
    """Smallest coherence length (kau) allowed by the quadrupole and by the phantom density at Saturn."""
    def xi_for(target, quantity):
        f = lambda t: np.log(quadrupole(np.exp(t) * KAU, g_mw=g_mw)[quantity] / target)
        return float(np.exp(brentq(f, np.log(2.0), np.log(20.0), xtol=1e-3)))

    return {"Cassini_2026_2sigma": xi_for(Q2_OBS + 2 * Q2_SIGMA, 0),
            "Cassini_2014_3e-27": xi_for(_REF["saturn"]["cassini_q2_limit_1sigma_s2"], 0),
            "Saturn_density": xi_for(RHO_SATURN, 1)}


DR4_ALPHA, DR4_UP, DR4_DOWN = 0.138, 0.070, 0.060   # Kupferberg 2026, pairs within 200 pc, not peer-reviewed
DR4_XI_KAU = np.array([3.1, 4.1, 5.2, 6.3, 7.3, 8.3, 9.4, 11, 13, 16, 20, 27, 40])


def dr4_window(translator, g_mw=G_MW):
    """alpha(xi), the xi preferred by the public DR4 analysis (centre, 1 sigma) and the rejection of 3.1 and 4.1 kau."""
    alpha = np.array([translator.alpha(k * KAU, A0, g_mw) for k in DR4_XI_KAU])
    inv = lambda a: float(np.exp(np.interp(-a, -alpha, np.log(DR4_XI_KAU))))
    window = [inv(DR4_ALPHA), inv(DR4_ALPHA + DR4_UP), inv(DR4_ALPHA - DR4_DOWN)]
    return alpha, window, [(a - DR4_ALPHA) / DR4_UP for a in alpha[:2]]


def run_and_return():
    out = {}
    out["R297_Q2"] = {f"{k} kau": dict(zip(("Q2_s-2", "sigma_vs_Park2026", "density_over_Saturn_bound"),
                                           (q, (q - Q2_OBS) / Q2_SIGMA, rho / RHO_SATURN)))
                      for k in (3.1, 4.1, 5.2, 8.3) for q, rho in [quadrupole(k * KAU, n=4000, lmax=16, nang=96)]}
    out["R297_check_QUMOND_kernels_vs_grid"] = [quadrupole_kernels(3.1 * KAU),
                                                quadrupole(3.1 * KAU, mode="QUMOND", n=4000)[0]]
    x_e = G_MW / A0
    slope = x_e * np.exp(-np.sqrt(2 * x_e))
    q15 = quadrupole(15 * KAU, n=4000)[0]
    out["R297_prefactor_GM_over_N_xi3"] = GMSUN * slope / ((15 * KAU)**3 * q15)
    out["R297_Q2_at_40pc"] = q15 * (15 * KAU / (_FUND["xi_branch_a_pc"] * PC))**3
    out["R298_xi_min_kau"] = xi_min()

    out["R303_SPARC"] = sparc()
    out["R303_boost_1.45Msun"] = {f"xi {x} kau": {f"{s} kau": round(boost(s, x * KAU, 1.45, A0), 3)
                                                  for s in (5, 10, 20, 30, 50)} for x in (3.1, 8.3, 14.0)}
    out["R303_mass_splitting_percent_gN1e-11_xi8.3"] = mass_splitting(8.3 * KAU, A0)
    out["R303_Proxima_excess_ms_xi_8.3_and_14"] = [
        273 * (np.sqrt(boost(12.95, x * KAU, 2.165, A0)) - 1) for x in (8.3, 14.0)]

    out["R304_dust_budget"] = dust_budget()
    out["R304_quench"] = quench()
    out["R305_boson_mass"] = boson_mass()

    translator = Dr4Translator()
    alpha, window, rejection = dr4_window(translator)
    out["R306_DR4_alpha_vs_xi"] = dict(zip(DR4_XI_KAU.tolist(), alpha))
    out["R306_DR4_xi_central_and_1sigma_kau"] = window
    out["R306_DR4_rejection_sigma_3.1_and_4.1_kau"] = rejection

    # The same local tests with the Galactic field measured by Gaia EDR3
    g = G_MW_GAIA
    _, window, rejection = dr4_window(translator, g)
    out["sensitivity_if_g_MW_is_2.32e-10"] = {
        "Cassini_sigma_3.1_and_4.1_kau": [(quadrupole(k * KAU, g_mw=g)[0] - Q2_OBS) / Q2_SIGMA for k in (3.1, 4.1)],
        "xi_min_kau": xi_min(g),
        "boost_1.45Msun_xi_8.3_kau": {f"{s} kau": round(boost(s, 8.3 * KAU, 1.45, A0, g), 3) for s in (10, 20)},
        "mass_splitting_percent_xi_8.3_kau": mass_splitting(8.3 * KAU, A0, g),
        "DR4_xi_central_and_1sigma_kau": window, "DR4_rejection_sigma_3.1_and_4.1_kau": rejection}
    out["R306_black_hole_cs_0.0724"] = black_hole()
    pref = 0.15 * C2 * (C * H_LAMBDA / A0)**2
    out["R306_expansion_lock"] = {"prefactor_over_c2_if_a0_is_a_dS": 0.6 * np.pi**2,
                                  "z_where_ratio_is_1": ((1 / pref - 1) * 0.685 / 0.315)**(1 / 3) - 1}
    a_ds = C * H_LAMBDA / (2 * np.pi)
    out["R306_a_dS_ratio_entropy"] = [a_ds, A0 / a_ds, np.pi * C**5 / (G * HBAR * H_LAMBDA**2)]
    out["R306_c_T_drift"] = C2 / (16 * np.pi**2) * np.log(1e16 / 1.44e-42) / 2
    return clean(out)


if __name__ == "__main__":
    import json
    print(json.dumps(run_and_return(), indent=2))
