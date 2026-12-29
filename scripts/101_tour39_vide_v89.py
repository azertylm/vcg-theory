#!/usr/bin/env python3
"""Note V89, tour 39 : l'inertie venue du vide. Relecture de Gemini, orbite exacte en de Sitter, Saturne, étoiles doubles, a0(z), lumière.

    python scripts/101_tour39_vide_v89.py checks     # cas connus (ligne droite, orbite ultra-relativiste, vide au repos) ; aucune donnée lue
    python scripts/101_tour39_vide_v89.py            # environ 3 min
Sorties : results/tour39_vide_checks_v89.json et results/tour39_vide_v89.json

Volet B : champ scalaire sans masse à couplage conforme, W = 1 / (4 pi^2 (X - X')^2) dans l'espace plat à cinq dimensions qui contient de Sitter.
Unités : c = hbar = k_B = 1 et rayon de l'horizon = 1, donc a_Lambda = 1.
"""
import importlib.util
import json
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import yaml
from scipy.optimize import brentq, minimize

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour39_vide_v89.json")
OUT_C = os.path.join(BASE, "results", "tour39_vide_checks_v89.json")
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    LIT = yaml.safe_load(fh)
Q = LIT["round39"]
P = Q["planck2018"]
C, G, HBAR, KB = 299792458.0, 6.67430e-11, 1.054571817e-34, 1.380649e-23
MPC, AU, YR, GMSUN = 3.0856775814913673e22, 1.495978707e11, 3.15576e7, 1.32712440018e20
H0 = 100 * P["h"] * 1000 / MPC
A_LAMBDA = C * H0 * math.sqrt(P["omega_lambda"])
A0 = Q["a0_ref"]


# --- the laws : g_N as a function of the true acceleration a, both in units of a0 -------------------------------------------------------

def gn_family(a, n):
    """Local vacuum reading : g_N = (A^n - 1) / A^(n-1), A = sqrt(a^2 + 1), a in units of a_Lambda (Gemini ; n = 1 is Milgrom 1999)."""
    a = np.asarray(a, float)
    s = 0.5 * np.log1p(a * a)
    return np.expm1(n * s) * np.exp(-(n - 1) * s)


def gn_law(name, x):
    """x = a / a0 -> g_N / a0."""
    x = np.asarray(x, float)
    if name.startswith("family"):
        n = float(name[6:])
        k = 2 / n                                                            # a0 = 2 a_Lambda / n
        return gn_family(x * k, n) / k
    if name == "mcgaugh":
        y = np.geomspace(1e-9, 1e9, 60001)
        return np.exp(np.interp(np.log(x), np.log(y / -np.expm1(-np.sqrt(y))), np.log(y)))
    raise KeyError(name)


def gemini():
    r = {"a_lambda": A_LAMBDA, "a0_milgrom1999": 2 * A_LAMBDA, "ratio_to_observed": 2 * A_LAMBDA / A0, "horizon_temperature_k": HBAR * A_LAMBDA / (2 * math.pi * C * KB)}
    r["a0_family"] = {str(n): 2 * A_LAMBDA / n for n in (1, 2, 4)}
    r["n_needed_for_observed_a0"] = 2 * A_LAMBDA / A0
    r["verlinde"] = {"cH0_over_6": C * H0 / 6, "with_lambda_only": A_LAMBDA / 6}
    r["a_lambda_over_2pi"] = A_LAMBDA / (2 * math.pi)
    u = np.geomspace(1e-3, 1e3, 200001)
    r["overshoot"] = {}
    for n in (2, 3, 4, 6, 2 * A_LAMBDA / A0):
        m = gn_family(u, n) / u
        i = int(np.argmax(m))
        r["overshoot"][f"{n:.2f}"] = {"max_mu": float(m[i]), "at_a_over_a0": float(u[i] * n / 2)}
    v = 200e3 / C
    r["orbit_gamma_minus_1"] = 1 / math.sqrt(1 - v * v) - 1
    r["circular_flat_low_gap_ratio"] = math.pi * v / 3                        # F_circ(0) / F_line(0), first order in v
    t = A0 / A_LAMBDA
    r["horizon_reading_change_at_a0"] = math.sqrt(1 + t * t) - 1
    r["thermometer_time_gyr"] = 2 * math.pi * C / A0 / YR / 1e9
    return r


# --- B : the exact orbit ------------------------------------------------------------------------------------------------------------------

def orbit(a, v):
    """Radius and angular speed (horizon units) of a circular orbit with proper acceleration a and speed v = r Omega."""
    def f(lr):
        r = math.exp(lr)
        w = v / r
        k = 1 - r * r
        return math.sqrt(k) * r * (1 + w * w) / (k - v * v) - a
    lr = brentq(f, math.log(v * v / a) - 3, math.log(v * v / a) + 0.5) if a > 20 * v else brentq(f, -40, math.log(v))
    r = math.exp(lr)
    return r, v / r


def first_pole(r, w):
    g = lambda y: math.sqrt(1 - r * r) * math.sin(y / 2) - r * math.sinh(min(w * y / 2, 700))   # noqa: E731
    hi = min(2 * math.pi, 2 / w * (math.log(1 / r) + 40)) if w * r > 0 else 2 * math.pi
    return brentq(g, 1e-9 * hi, hi) if g(hi) < 0 else 2 * math.pi             # first singularity on the imaginary axis


def rate(gap, r, w, share=0.5, n=400001):
    """Excitation rate F(E > 0) along the orbit, contour shifted by i eta below the real axis (exact, no expansion)."""
    N = math.sqrt(1 - r * r - (r * w) ** 2)                                  # proper time = N t
    d = lambda t: (1 - r * r) * np.sinh(t / 2) ** 2 - r * r * np.sin(w * t / 2) ** 2   # noqa: E731
    y1 = first_pole(r, w)
    eta = max(share * y1, y1 - 3 / (gap * N))                                # close to the pole when the gap is large, so that nothing cancels
    dl = min(eta, y1 - eta)
    s = np.sinh(np.linspace(-1, 1, n) * math.asinh(60 / dl)) * dl             # dense near zero, reaches 60 horizon times
    t = s - 1j * eta
    f = np.exp(-1j * gap * N * s - gap * N * eta) * -1 / (16 * math.pi**2 * d(t))
    return float(np.trapezoid(f.real, s) * N), y1


def log_rate_pole(gap, r, w):
    """ln F(E) from the first pole alone : exact up to terms smaller by exp(-E x distance to the next pole), for E >> Omega."""
    N = math.sqrt(1 - r * r - (r * w) ** 2)
    y = first_pole(r, w)
    x = min(w * y, 700)
    dp = abs((1 - r * r) * 0.5 * math.sin(y) - r * r * w * 0.5 * math.sinh(x))
    return math.log(N / (8 * math.pi * dp)) - gap * N * y


def reading(gap, r, w, n=400001):
    """2 pi T_eff : equals sqrt(a^2 + 1) for an eternal straight-line acceleration."""
    if gap > 8 * max(w, 1.0):
        lf = log_rate_pole(gap, r, w)
        return 2 * math.pi * gap / (math.log(gap / (2 * math.pi)) - lf + math.log1p(math.exp(min(lf, 0)) * 2 * math.pi / gap))
    f = rate(gap, r, w, 0.5, n)[0]
    return 2 * math.pi * gap / math.log1p(gap / (2 * math.pi * f)) if f > 0 else float("nan")


def low_gap(a, v):
    """4 pi^2 F(0) - 1 : what a zero-gap thermometer adds to the horizon, to first order in v^2 (Omega >> 1). Should be ~ a for Newton."""
    r, w = orbit(a, v)
    return 4 * math.pi**2 * rate(1e-9, r, w)[0] - 1


def vacuum():
    q = Q["vacuum"]
    vs, xs = [x * 1000 / C for x in q["speeds_km_s"]], q["a_over_a0"]
    o = {"low_gap": [], "scan": {}}
    for v in vs:
        for x in xs:
            a = x * A0 / A_LAMBDA
            e = low_gap(a, v)
            o["low_gap"].append({"v_km_s": v * C / 1000, "a_over_a0": x, "extra_over_a": e / a, "pi_v_over_3": math.pi * v / 3, "milgrom_rule_extra_over_a": (math.sqrt(1 + a * a) - 1) / a})
    lo, hi = q["gaps_a_lambda"]
    gaps = np.geomspace(lo, hi, 41)
    best = None
    tab = np.full((len(gaps), len(vs), len(xs)), np.nan)
    for j, v in enumerate(vs):
        for k, x in enumerate(xs):
            r, w = orbit(x * A0 / A_LAMBDA, v)
            for i, E in enumerate(gaps):
                try:
                    tab[i, j, k] = reading(E, r, w)
                except (ValueError, OverflowError, ZeroDivisionError):
                    pass
    ex = tab - 1                                                             # reading beyond the horizon's own temperature
    sp = np.nanmax(ex, 1) / np.nanmin(ex, 1) - 1
    ok = np.isfinite(ex).all((1, 2)) & (ex > 1e-9).all((1, 2))
    worst = np.where(ok, sp.max(1), np.nan)
    i = int(np.nanargmin(worst))
    best = {"gap_over_a_lambda": float(gaps[i]), "worst_spread_30_to_300_km_s": float(worst[i])}
    o["scan"] = {"gaps": gaps.tolist(), "worst_spread": [None if not np.isfinite(x) else float(x) for x in worst], "best": best, "usable_gaps": int(ok.sum())}
    kx = xs.index(1.0)
    o["at_a0"] = {"gaps": gaps.tolist(), "reading_over_straight_line": {str(q["speeds_km_s"][j]): [None if not np.isfinite(z) else float(z) for z in tab[:, j, kx] / math.sqrt(1 + (A0 / A_LAMBDA) ** 2)] for j in range(len(vs))}}
    o["universal"] = bool(best["worst_spread_30_to_300_km_s"] <= q["universal_max_spread"])
    r, w = orbit(A0 / A_LAMBDA, 200e3 / C)
    _, y1 = rate(1.0, r, w)
    o["large_gap_limit_200_km_s"] = {"reading": 2 * math.pi / (y1 * math.sqrt(1 - r * r - (r * w) ** 2)), "turns_per_horizon_time": w}
    tau = np.array([1e-3, 1e-2, 0.1, 0.5]) / w                                # short times : only a^2 + a_Lambda^2 is seen
    N2 = 1 - r * r - (r * w) ** 2
    t = tau / math.sqrt(N2)
    from mpmath import mp, mpf
    from mpmath import sin as msin
    from mpmath import sinh as msinh
    mp.dps = 60
    k = []
    for x in t:
        T, R, W = mpf(float(x)), mpf(r), mpf(w)
        D = 4 * ((1 - R * R) * msinh(T / 2) ** 2 - R * R * msin(W * T / 2) ** 2)
        tt = T * T * (1 - R * R - R * R * W * W)
        k.append(float((D / tt - 1) * 12 / tt))
    o["short_time"] = {"omega_tau": [1e-3, 1e-2, 0.1, 0.5], "curvature_read": k, "expected_a2_plus_1": 1 + (A0 / A_LAMBDA) ** 2}
    return o


def checks():
    o = {"script": "scripts/101_tour39_vide_v89.py"}
    e = [0.05, 0.3, 1.0, 3.0]
    o["horizon_at_rest"] = {"reading": [reading(x, 1e-12, 1e-12) for x in e], "expected": 1.0}
    r = 0.6                                                                  # static detector at radius r : straight-line acceleration
    a = r / math.sqrt(1 - r * r)
    o["straight_line"] = {"reading": [reading(x, r, 1e-12) for x in e], "expected": math.sqrt(1 + a * a)}
    v = 0.9999                                                               # flat, ultra-relativistic : F = a exp(-2 sqrt(3) E / a) / (8 sqrt(3) pi)
    r = 1e-6
    w = v / r
    a = r * (1 + w * w) / (1 - r * r - v * v)
    o["ultra_relativistic"] = {"ratio_to_known": [rate(x * a, r, w)[0] / (a * math.exp(-2 * math.sqrt(3) * x) / (8 * math.sqrt(3) * math.pi)) for x in (0.1, 0.5, 1.0)], "expected": 1.0}
    r, w = orbit(0.2, 1e-3)
    o["contour_independence"] = [rate(5.0, r, w, q)[0] for q in (0.3, 0.5, 0.7)]
    r2, w2 = orbit(0.2, 1e-3)
    o["pole_against_contour"] = {"gap_over_omega": [6.0, 8.0, 10.0, 15.0], "ratio": [math.exp(log_rate_pole(x * w2, r2, w2)) / rate(x * w2, r2, w2)[0] for x in (6.0, 8.0, 10.0, 15.0)], "expected": 1.0}
    o["orbit_inversion"] = {"a": math.sqrt(1 - r * r) * r * (1 + w * w) / (1 - r * r - 1e-6), "expected": 0.2}
    x = np.geomspace(1e-4, 1e3, 9)
    o["family1_is_milgrom"] = float(np.max(abs(gn_law("family1", x) / x / (np.sqrt(1 + 1 / (4 * x * x)) - 1 / (2 * x)) - 1)))
    o["family2_is_standard"] = float(np.max(abs(gn_law("family2", x) / x / (x / np.sqrt(1 + x * x)) - 1)))
    o["deep_limit"] = {k: float(gn_law(k, 1e-4) / 1e-8) for k in ("family1", "family2", "family4", "family9", "mcgaugh")}
    d = 2 * math.pi / (29.457 * YR)
    o["precession_constant_pull"] = {"value": precession(lambda r: GMSUN / r**2 + 6e-11), "expected": -d * 6e-11 / (GMSUN / (9.537 * AU) ** 2) * 100 * YR * 206264806.247}
    return o


# --- D : Saturn ---------------------------------------------------------------------------------------------------------------------------

def precession(g, au=None):
    """Milliarcseconds per century from kappa^2 / Omega^2 = 3 + dln g / dln r (near-circular orbit), minus the Newtonian zero."""
    from mpmath import mp, mpf
    mp.dps = 40
    q = Q["saturn"]
    r = mpf((au or q["semi_major_axis_au"]) * AU)
    h = r * mpf(10) ** -8
    s = r * (g(r + h) - g(r - h)) / (2 * h) / g(r)
    k = (3 + s) ** mpf("0.5")
    s0 = r * (GMSUN / (r + h) ** 2 - GMSUN / (r - h) ** 2) / (2 * h) / (GMSUN / r**2)
    om = 2 * math.pi / (q["period_yr"] * YR)
    return float(((3 + s0) ** mpf("0.5") - k) * om * 100 * YR * 206264806.247)


def saturn():
    from mpmath import exp as mexp
    from mpmath import mpf, sqrt as msqrt
    q = Q["saturn"]

    def pull(n, a0):
        al = mpf(n * a0 / 2)

        def g(r):
            gn = mpf(GMSUN) / r**2
            a = gn
            for _ in range(60):                                              # a = g_N + (a - F(a)), quick to converge when a >> a0
                A = msqrt(a * a + al * al)
                a = gn + a - (A**n - al**n) / A ** (n - 1)
            return a
        return g
    r = mpf(q["semi_major_axis_au"] * AU)
    gn = GMSUN / float(r) ** 2
    o = {"newton": gn, "over_a0": gn / A0}
    for k, n, a0 in (("milgrom1999", 1, A0), ("milgrom1999_own_a0", 1, 2 * A_LAMBDA), ("standard", 2, A0), ("n4", 4, A0)):
        g = pull(n, a0)
        p = precession(g)
        o[k] = {"extra_pull": float(g(r) - mpf(GMSUN) / r**2), "precession_mas_cy": p, "sigma": abs(p - q["precession_mas_cy"]) / q["err"]}
    g = lambda r: mpf(GMSUN) / r**2 / (1 - mexp(-msqrt(mpf(GMSUN) / r**2 / A0)))    # noqa: E731
    o["mcgaugh"] = {"extra_pull": float(g(r) - mpf(GMSUN) / r**2), "precession_mas_cy": precession(g)}
    return o


# --- E : wide binaries -------------------------------------------------------------------------------------------------------------------

def boost(gi, name, ge):
    """Speed over Newton for modified inertia mu(|a|) a = g : internal Newtonian pull gi, galactic pull ge (true acceleration), mean over angles.
    ge = 0 : no external field. Units of a0."""
    gi = np.atleast_1d(np.asarray(gi, float))
    x = np.geomspace(1e-5, 1e7, 40001)
    y = gn_law(name, x)
    inv = lambda g: np.exp(np.interp(np.log(g), np.log(y), np.log(x)))       # noqa: E731
    if ge == 0:
        return np.sqrt(inv(gi) / gi)
    gne = float(gn_law(name, ge))
    c, w = np.polynomial.legendre.leggauss(24)
    out = np.zeros_like(gi)
    for ci, wi in zip(c, w):
        par, per = gne + gi * ci, gi * np.sqrt(1 - ci * ci)
        t = np.hypot(par, per)
        nu = inv(t) / t
        dpar, dper = nu * par - ge, nu * per
        out += 0.5 * wi * (dpar * ci + dper * np.sqrt(1 - ci * ci)) / gi       # pull along the line of the pair
    return np.sqrt(out)


def binaries():
    q = Q["binaries"]
    o = {"prediction_10_kau_1_msun": {}}
    gi = GMSUN / (10e3 * AU) ** 2 / A0
    ge = q["galactic_field"] / A0
    laws = {"milgrom1999": "family1", "standard": "family2", "n4": "family4", "mcgaugh": "mcgaugh"}
    for k, n in laws.items():
        o["prediction_10_kau_1_msun"][k] = {"without_field": float(boost(gi, n, 0)[0]), "with_field": float(boost(gi, n, ge)[0])}
    o["g_newton_over_a0"] = gi
    files = {"dr3": "elbadry2021_dr3_pairs.npz", "dr4": "kadlec2026_gaia_dr4_pairs.npz"}
    rng = np.random.default_rng(39)
    e = [q["calibration_kau"]] + [[a, b] for a, b in zip(q["bins_kau"][:-1], q["bins_kau"][1:])]
    for f, fn in files.items():
        z = np.load(os.path.join(BASE, "data", "literature", fn))
        s, m, v, sg = (z[k].astype(float) for k in ("s_kAU", "M_tot", "v_tilde", "sig_v_tilde"))
        good = np.isfinite(s * m * v * sg) & (sg < 0.25) & (v < 2.5)
        r = []
        for lo, hi in e:
            k = good & (s >= lo) & (s < hi)
            x = v[k]
            b = np.median(rng.choice(x, (2000, len(x))), 1)
            g = GMSUN * m[k] / (s[k] * 1e3 * AU) ** 2 / A0
            d = {"kau": [lo, hi], "n": int(k.sum()), "median": float(np.median(x)), "err": float(b.std())}
            d["expected"] = {kk: {"without_field": float(np.median(boost(g, n, 0))), "with_field": float(np.median(boost(g, n, ge)))} for kk, n in laws.items()}
            r.append(d)
        c = r[0]
        for d in r[1:]:
            d["ratio"] = d["median"] / c["median"]
            d["ratio_err"] = d["ratio"] * math.hypot(d["err"] / d["median"], c["err"] / c["median"])
            d["sigma_from_newton"] = (d["ratio"] - 1) / d["ratio_err"]
            d["sigma"] = {kk: {t: (d["ratio"] - x[t] / c["expected"][kk][t]) / d["ratio_err"] for t in x} for kk, x in d["expected"].items()}
        o[f] = r
    with open(os.path.join(BASE, "results", "tour18_binaires_v44.json"), encoding="utf-8") as fh:
        t18 = json.load(fh)["fits"]
    o["round18_full_model"] = {k: {x: t18[k][x] for x in ("A", "sigma", "n")} for k in ("dr4_simple", "dr3_simple") if k in t18}
    return o


# --- F : a0 in the past --------------------------------------------------------------------------------------------------------------------

def a0_z():
    sp = importlib.util.spec_from_file_location("t99", os.path.join(BASE, "scripts", "99_tour38_inertie_v88.py"))
    T = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(T)
    k, L = Q["a0_z_extra"], math.log(10)
    s = {"sparc": T.sparc(), "muse": T.muse(), "rc100": T.rc100(), "kross": T.kross()}

    def m2(names, law, tilt=True, incl=True):
        dd = [s[n] for n in names]
        g = [i for i, d in enumerate(dd) if d["kind"] != "a0"]
        n = len(dd)

        def f(p):
            a, dm, dv, kap = p[0], p[1:1 + n], p[1 + n:1 + 2 * n], p[1 + 2 * n]
            sc = np.zeros(n)
            sc[g] = np.exp(np.clip(p[2 + 2 * n:], -7, 1))
            t = float(np.sum(dm**2) + (np.sum(dv**2) if incl else 0) + (kap**2 if tilt else 0))
            for i, d in enumerate(dd):
                la = a + T.LAWS[law](d["z"], None)
                mass = dm[i] * d.get("sys", T.Z["mass_dex"] * L)
                gas = kap * k["gas_dex_per_z"] * k["gas_share"] * L * d["z"] if tilt else 0 * d["z"]
                gv = 2 * dv[i] * k["velocity_dex"] * L if incl else 0.0
                if d["kind"] == "a0":                                        # published a0 ~ g_obs^2 / g_bar ; baryons too low by exp(mass + gas) make it too high
                    r = d["y"] - la - d["lev"] * (mass + gas) + 2 * gv
                    t += float(np.sum((r / d["sy"]) ** 2))
                    continue
                lu = d["lg"] + gv - la
                if d["kind"] == "f":
                    q = np.exp(T.lnh(lu) - mass - gas)
                    r, sl = d["y"] - q, q * T.dlnh(lu)
                else:
                    r, sl = d["y"] - gv - (T.lnh(lu) - mass - gas), T.dlnh(lu) + 0.5
                w = d["sy"] ** 2 + (sl * d["sg"]) ** 2 + sc[i] ** 2
                t += float(np.sum(r * r / w + np.log(w)))
            return t
        best, rng = None, np.random.default_rng(39)
        for i in range(14):                                                    # many starts : the surface has several valleys
            p = np.r_[0.4 * (i % 2), rng.normal(0, 1.2 * (i > 1), 2 * n + 1), np.full(len(g), -2.0 + 1.5 * (i % 3 == 2))]
            for _ in range(3):
                p = minimize(f, p, method="BFGS", options={"maxiter": 400}).x
                r = minimize(f, p, method="Powell", options={"xtol": 1e-6, "ftol": 1e-10, "maxiter": 40000})
                p = r.x
            if best is None or r.fun < best.fun:
                best = r
        return float(best.fun), best.x, n
    o = {}
    full = ["sparc", "muse", "rc100", "kross"]
    for lab, names, kw in [("round38_errors", full, dict(tilt=False, incl=False)), ("plus_inclination", full, dict(tilt=False)), ("plus_gas", full, dict(incl=False)), ("official", full, {})] + [(f"without_{x}", [n for n in full if n != x], {}) for x in ("muse", "rc100", "kross")]:
        c, pc, n = m2(names, "constant", **kw)
        h, ph, _ = m2(names, "hubble", **kw)
        o[lab] = {"m2lnL": [c, h], "delta_constant_minus_hubble": c - h, "mass_offsets_sigma_constant": pc[1:1 + n].tolist(), "mass_offsets_sigma_hubble": ph[1:1 + n].tolist(), "velocity_offsets_sigma": [pc[1 + n:1 + 2 * n].tolist(), ph[1 + n:1 + 2 * n].tolist()], "names": names, "gas_tilt_sigma": [float(pc[1 + 2 * n]), float(ph[1 + 2 * n])], "a0_today": [float(math.exp(pc[0])), float(math.exp(ph[0]))]}
    return o


# --- G : light has no inertia --------------------------------------------------------------------------------------------------------------

def light():
    z = np.load(os.path.join(BASE, "data", "literature", "li2026_delta_sigma.npz"))
    sp = LIT["round21"]
    d, cov = z["clean1"], z["clean1_cov"]
    r, y = d[:, 0], d[:, 1]
    m = (r > 0.05) & (r < 0.8)
    nj = sp["li2026"]["n_jackknife"]
    ic = np.linalg.inv(cov[np.ix_(m, m)]) * (nj - m.sum() - 2) / (nj - 1)
    b = 1 / (math.pi * (r[m] * 1e6) ** 2)                                     # point of one solar mass, Msun / pc^2
    s = float(b @ ic @ b)
    M = float(b @ ic @ y[m]) / s
    o = {"radius_mpc": r[m].tolist(), "delta_sigma": y[m].tolist(), "best_point_mass_msun": M, "chi2_best_point_mass": float((y[m] - M * b) @ ic @ (y[m] - M * b)), "points": int(m.sum())}
    for lm in (10.5, 10.8, 11.0, 11.4):                                      # stars 10.3 to 11.2 ; 11.4 = heaviest galaxy plus as much again in gas
        t = y[m] - 10**lm * b
        c = float(t @ ic @ t)
        o[f"baryons_only_1e{lm}"] = {"chi2": c, "excess_ratio_at_300_kpc": float(np.interp(0.3, r[m], y[m]) / (10**lm / (math.pi * (0.3e6) ** 2)))}
    return o


def main():
    o = {"script": "scripts/101_tour39_vide_v89.py", "gemini": gemini(), "saturn": saturn(), "vacuum": vacuum(), "binaries": binaries(), "light": light()}
    o["a0_z"] = a0_z()
    return o


if __name__ == "__main__":
    if sys.argv[1:] == ["a0z"]:                                              # only volet F, the rest of the file unchanged
        with open(OUT, encoding="utf-8") as fh:
            res, fn = json.load(fh), OUT
        res["a0_z"] = a0_z()
        print(json.dumps({k: (v["delta_constant_minus_hubble"], v["m2lnL"]) for k, v in res["a0_z"].items()}, indent=1))
    else:
        res, fn = (checks(), OUT_C) if sys.argv[1:] == ["checks"] else (main(), OUT)
    with open(fn, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1)[:12000])
