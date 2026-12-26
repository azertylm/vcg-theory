#!/usr/bin/env python3
"""Note V44, tour 20 : des trous noirs dont la masse grandit comme a^k, source de l'énergie noire ? (section 39)

    TOUR11_DATA=... python scripts/61_tour20_trous_noirs_couples_v44.py      # environ 2 min
Sortie : results/tour20_trous_noirs_v44.json. Les 13 distances de DESI DR2 viennent du dépôt CobayaSampler/bao_data (tour 11).
L'échelle sonore est interpolée sur une petite grille de CLASS v3.4.5 (non modifié), refaite si classy est importable et gardée dans
le JSON sinon.

A : budget (rendement eta et baryons convertis). B : expansion (DESI DR2 et CMB compressé). C : masses à la naissance.
Unités : densités en omega = Omega h^2 (constantes si la densité comobile l'est), temps en 1/H.
"""
import json
import math
import os
import sys

import numpy as np
import yaml
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import brentq, minimize
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour20_trous_noirs_v44.json")
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    R = yaml.safe_load(fh)["round20"]
C_KMS, MPC_GYR = 299792.458, 977.7922
RHO = 2.77536627e11                      # Msun / Mpc^3 for omega = 1
T0_NU, KB = 1.95176, 8.617333e-5         # K (CLASS default 0.71611 T_cmb), eV / K
OG = 2.4728e-5
OUR = OG * 7 / 8 * (4 / 11) ** (4 / 3) * 2.0308


# --- star formation histories ----------------------------------------------------------------------------------------------

def md(z, s):
    return s["imf_factor"] * s["norm"] * (1 + z) ** s["a"] / (1 + ((1 + z) / s["z0"]) ** s["b"])


def s1(z):
    return md(z, R["sfr"]["madau_dickinson2014"])


def s2(z):
    return md(z, R["sfr"]["madau_fragos2017"])


def high(p):
    """Twice S1 up to z = 4, then a power law (1+z)^-p."""
    return lambda z: np.where(z <= 4, 2 * s1(z), 2 * s1(4.0) * ((1 + z) / 5) ** -p)


# --- background -------------------------------------------------------------------------------------------------------------

_q = np.linspace(1e-3, 20, 4000)
_f = 1 / (np.exp(_q) + 1)


def nu_table(m):
    """omega_nu(z) of one massive species of mass m (eV)."""
    lz = np.linspace(0, math.log(3001), 400)
    x = m / (KB * T0_NU * np.exp(lz))
    r = np.array([np.trapezoid(_q**2 * np.sqrt(_q**2 + a * a) * _f, _q) for a in x]) / np.trapezoid(_q**3 * _f, _q)
    o = 7 / 8 * (T0_NU / 2.7255) ** 4 * OG * np.exp(4 * lz) * r
    return lambda z: np.exp(np.interp(np.log1p(z), lz, np.log(o)))


NU = {}
ZH = np.r_[np.linspace(0, 3, 601), np.geomspace(3.01, 20, 300)]          # late grid
ZE = np.geomspace(20, 3000, 1500)
NN = np.linspace(-math.log(1 + R["z_start"]), 0, 801)


def rad(z, m=0.06):
    if m not in NU:
        NU[m] = nu_table(m)
    return (OG + OUR) * (1 + z) ** 4 + NU[m](z)


def ccbh(psi, ob, oc, eta, k=3.0, m=0.06):
    """Forward integration from z = 20. With k < 3 the physical density of coupled holes falls as a^(k-3)."""
    z = np.exp(-NN) - 1
    p, r = psi(z), rad(z, m)
    zm = np.exp(-0.5 * (NN[1:] + NN[:-1])) - 1
    pm, rm = psi(zm), rad(zm, m)
    h, b, d = NN[1] - NN[0], np.empty_like(NN), np.empty_like(NN)
    b[0], d[0] = ob, 0.0

    def rate(zz, pp, rr, bb, dd):
        H = 100 * math.sqrt(rr + (oc + bb) * (1 + zz) ** 3 + dd)
        q = eta * pp * MPC_GYR * 1e9 / H / RHO
        return -q, q * (1 + zz) ** 3 - (3 - k) * dd
    for i in range(len(NN) - 1):
        a1, c1 = rate(z[i], p[i], r[i], b[i], d[i])
        a2, c2 = rate(zm[i], pm[i], rm[i], b[i] + h * a1 / 2, d[i] + h * c1 / 2)
        a3, c3 = rate(zm[i], pm[i], rm[i], b[i] + h * a2 / 2, d[i] + h * c2 / 2)
        a4, c4 = rate(z[i + 1], p[i + 1], r[i + 1], b[i] + h * a3, d[i] + h * c3)
        b[i + 1] = b[i] + h * (a1 + 2 * a2 + 2 * a3 + a4) / 6
        d[i + 1] = d[i] + h * (c1 + 2 * c2 + 2 * c3 + c4) / 6
    lz = np.log1p(ZH)
    return np.interp(lz, -NN[::-1], b[::-1]), np.interp(lz, -NN[::-1], d[::-1])


def background(model, q, m=0.06):
    """H(z) on ZH and ZE (km/s/Mpc), from omega_b, omega_bc and the dark energy parameters."""
    ob, oc = q[0], q[1] - q[0]
    if model == "LCDM":
        b, d = np.full_like(ZH, ob), np.full_like(ZH, q[2])
    elif model == "w0wa":
        b, d = np.full_like(ZH, ob), q[2] * (1 + ZH) ** (3 * (1 + q[3] + q[4])) * np.exp(-3 * q[4] * ZH / (1 + ZH))
    else:
        b, d = ccbh(model, ob, oc, q[2], m=m)
    late = rad(ZH, m) + (oc + b) * (1 + ZH) ** 3 + d
    de = d[-1] if model == "LCDM" else (q[2] * (1 + ZE) ** (3 * (1 + q[3] + q[4])) * np.exp(-3 * q[4] * ZE / (1 + ZE)) if model == "w0wa" else 0.0)
    early = rad(ZE, m) + (ob + oc) * (1 + ZE) ** 3 + de
    return 100 * np.sqrt(np.maximum(late, 1e-9)), 100 * np.sqrt(early), b, d


# --- likelihood --------------------------------------------------------------------------------------------------------------

def sound_grid():
    """r_s(z_star), z_star, r_d on a grid of (omega_b, omega_bc), from CLASS.

    Reionisation is switched off: theta_* is defined by an optical depth of one to recombination alone (CAMB, Planck and DESI),
    while CLASS counts reionisation in z_star when it is on, which shifts z_star by 5 and H0 by 1 km/s/Mpc.
    """
    p = os.environ.get("TOUR11_CLASS_REF", "/home/claude/cosmo/py_ref")
    if os.path.isdir(p):
        sys.path.insert(0, p)
    try:
        from classy import Class
    except ImportError:
        with open(OUT, encoding="utf-8") as fh:
            return json.load(fh)["sound_horizon_fit"]
    X, Y = [], []
    for ob in np.linspace(0.0215, 0.0230, 4):
        for bc in np.linspace(0.136, 0.148, 5):
            c = Class()
            c.set({"omega_b": ob, "omega_cdm": bc - ob, "h": 0.68, "N_ur": 2.0308, "N_ncdm": 1, "m_ncdm": 0.06, "T_cmb": 2.7255, "output": "", "reio_parametrization": "reio_none"})
            c.compute()
            d = c.get_current_derived_parameters(["rs_star", "z_star", "rs_d"])
            X.append([math.log(ob / 0.0223), math.log(bc / 0.142)])
            Y.append([math.log(d["rs_star"]), math.log(d["z_star"]), math.log(d["rs_d"])])
            c.struct_cleanup()
            c.empty()
    X, Y = np.array(X), np.array(Y)
    A = np.column_stack([np.ones(len(X)), X, X**2, X[:, 0] * X[:, 1]])
    co, *_ = np.linalg.lstsq(A, Y, rcond=None)
    return {"coefficients": co.tolist(), "max_residual": float(np.abs(A @ co - Y).max())}


FIT = None


def sound(ob, bc):
    x, y = math.log(ob / 0.0223), math.log(bc / 0.142)
    return np.exp(np.array([1, x, y, x * x, y * y, x * y]) @ np.array(FIT["coefficients"]))


def _bao():
    p = os.path.join(BASE, "scripts")
    sys.path.insert(0, p)
    import tour11_likelihoods as T
    return T.BAO()


CMB_M = np.array(R["compressed_cmb"]["mean"])
CMB_P = np.linalg.inv(np.array(R["compressed_cmb"]["cov_1e-9"]) * 1e-9)


def chi2(model, q, bao, m=0.06, full=False):
    if q[0] < 0.015 or q[1] < 0.1 or q[2] <= 0 or (model == "w0wa" and q[3] + q[4] > -0.05):
        return 1e6 if not full else None
    hl, he, b, d = background(model, q, m)
    if hl[0] < 20:
        return 1e6 if not full else None
    rs, zs, rd = sound(q[0], q[1])
    dl = np.r_[0, cumulative_trapezoid(C_KMS / hl, ZH)]
    k = np.searchsorted(ZE, zs)
    x = np.r_[ZE[:k], zs]
    dstar = dl[-1] + np.trapezoid(C_KMS / np.interp(x, ZE, he), x)
    r = np.array([rs / dstar, q[0], q[1]]) - CMB_M
    t = bao.theory(lambda z: float(np.interp(z, ZH, dl)), lambda z: float(C_KMS / np.interp(z, ZH, hl)), rd)
    e = bao.y - t
    cb, cd = float(r @ CMB_P @ r), float(e @ bao.prec @ e)
    if not full:
        return cb + cd
    h = hl[0] / 100
    o = {"chi2": cb + cd, "chi2_cmb": cb, "chi2_bao": cd, "H0": hl[0], "omega_m_today": float((q[1] - q[0] + b[0] + rad(np.array([0.0]), m)[0] - (OG + OUR)) / h**2), "params": list(map(float, q))}
    if callable(model):
        w = -1 + np.gradient(np.log(np.maximum(d, 1e-12)), np.log1p(ZH)) / 3
        o.update(eta=float(q[2]), baryons_converted=float(1 - b[0] / q[0]), omega_de=float(d[0] / h**2),
                 rho_de_over_today={str(z): float(np.interp(z, ZH, d) / d[0]) for z in (0.5, 1, 2, 3, 5)}, w_eff={str(z): float(np.interp(z, ZH, w)) for z in (0, 0.5, 1, 2)})
    return o


def best(model, bao, m=0.06):
    if model == "LCDM":
        x0, sc = [0.02223, 0.142, 0.32], [2e-4, 1e-3, 5e-3]
    elif model == "w0wa":
        x0, sc = [0.02223, 0.142, 0.27, -0.45, -1.6], [2e-4, 1e-3, 1e-2, 0.1, 0.3]
    else:
        g = lambda e: background(model, [0.02223, 0.142, e], m)[0][0] - 69.0  # noqa: E731
        e0 = brentq(g, 1e-3, 60)
        x0, sc = [0.02223, 0.142, e0], [2e-4, 1e-3, 0.01 * e0]
    f = lambda u: chi2(model, np.array(x0) + np.array(sc) * u, bao, m)  # noqa: E731
    u = np.zeros(len(x0))
    for _ in range(3):
        u = minimize(f, u, method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-5, "maxiter": 4000, "maxfev": 4000, "initial_simplex": u + np.vstack([np.zeros(len(u)), np.eye(len(u))])}).x
    return chi2(model, np.array(x0) + np.array(sc) * u, bao, m, full=True)


def best_mnu(model, bao):
    """Total neutrino mass profiled over [0, 0.4] eV, carried by one species: only the late-time density matters here."""
    g = np.r_[1e-4, np.arange(0.02, 0.401, 0.02)]
    c = [best(model, bao, float(m)) for m in g]
    i = int(np.argmin([x["chi2"] for x in c]))
    return dict(c[i], m_nu=float(g[i]))


# --- volet A ---------------------------------------------------------------------------------------------------------------

def kroupa_yield(frac, mmin):
    lo = np.trapezoid(np.linspace(0.08, 0.5, 2000) ** -0.3, np.linspace(0.08, 0.5, 2000))
    x = np.geomspace(0.5, 100, 20000)
    w = 0.5 * x**-1.3
    return float(np.trapezoid(np.where(x >= mmin, frac * w, 0), x) / (lo + np.trapezoid(w, x)))


# --- volet C ---------------------------------------------------------------------------------------------------------------

def draws(b, n, rng, zage):
    if "mass" in b:
        M = rng.normal(*b["mass"], n)
    else:
        M = rng.normal(*b["msini"], n) / np.sqrt(1 - rng.uniform(0, 1, n) ** 2)
    if "age_quantiles" in b:
        t = np.interp(rng.uniform(0.0015, 0.9985, n), b["age_quantiles"]["p"], b["age_quantiles"]["gyr"])
    elif "age_split" in b:
        m, up, dn = b["age_split"]
        g = np.abs(rng.standard_normal(n))
        t = np.where(rng.uniform(size=n) < up / (up + dn), m + up * g, m - dn * g)
    elif "age_uniform" in b:
        t = rng.uniform(*b["age_uniform"], n)
    else:
        t = rng.normal(*b["age_normal"], n)
    ok = (t > 0.1) & (t < 13.6)
    return M[ok], 1 + zage(t[ok])


KG = np.linspace(0, 4, 401)


def old_holes(names, zage, n=200000, seed=5):
    rng = np.random.default_rng(seed)
    d = {x: draws(R["black_holes"][x], n, rng, zage) for x in names}
    out = {"birth_mass_k3": {x: np.percentile(M / a**3, (2.5, 50, 97.5)).tolist() for x, (M, a) in d.items()}, "limits": {}}
    for mm in (2.2, 1.2, 0.5, 0.1):
        P = {x: np.array([np.mean(M * a**-k >= mm) for k in KG]) for x, (M, a) in d.items()}

        def k95(p):
            c = np.r_[0, cumulative_trapezoid(p, KG)]
            return float(np.interp(0.95, c / c[-1], KG))
        tot = np.prod(list(P.values()), 0)
        out["limits"][str(mm)] = {"k95": k95(tot), "k95_single": {x: k95(p) for x, p in P.items()}, "probability_k3": float(tot[300]), "probability_k1": float(tot[100]),
                                  "probability_k3_single": {x: float(p[300]) for x, p in P.items()}}
    return out


def main():
    global FIT
    FIT = sound_grid()
    bao = _bao()
    out = {"script": "scripts/61_tour20_trous_noirs_couples_v44.py", "sound_horizon_fit": FIT}
    L, W = best("LCDM", bao), best("w0wa", bao)
    out["LCDM"], out["w0wa"] = L, dict(W, delta_chi2=W["chi2"] - L["chi2"], published=R["compressed_cmb"]["published_w0wa_delta_chi2"])
    # S3: slope above z = 4 that reproduces the published 26 % of converted baryons at the best fit
    target = 1 - R["desi_ccbh"]["surviving_baryons"]["trinca"]
    p = brentq(lambda x: best(high(x), bao)["baryons_converted"] - target, -1.0, 4.0, xtol=0.01)
    S = {"S1_madau_dickinson": s1, "S2_madau_fragos": s2, "S3_haute": high(p)}
    g = R["sfr"]["glimpse2025"]
    out["S3_slope"] = p
    out["S3_over_JWST"] = {str(z): float(high(p)(np.array(float(z))) / (g["norm"] * (1 + z) ** g["slope"])) for z in (9, 10, 12, 13)}
    out["S1_over_JWST"] = {str(z): float(s1(float(z)) / (g["norm"] * (1 + z) ** g["slope"])) for z in (9, 10, 12, 13)}
    out["yields_kroupa"] = {"0.3 M, M > 25": kroupa_yield(0.3, 25), "0.5 M, M > 20": kroupa_yield(0.5, 20), "everything above 8 (absolute ceiling)": kroupa_yield(1.0, 8)}
    out["ccbh"] = {}
    for n, f in S.items():
        b = best(f, bao)
        out["ccbh"][n] = dict(b, minus_LCDM=b["chi2"] - L["chi2"], minus_w0wa=b["chi2"] - W["chi2"])
    Lm = best_mnu("LCDM", bao)
    out["free_neutrino_mass"] = {"LCDM": Lm}
    for n, f in S.items():
        b = best_mnu(f, bao)
        out["free_neutrino_mass"][n] = dict(b, minus_LCDM=b["chi2"] - Lm["chi2"])
    # ages in the best LCDM background
    z = np.r_[0, np.geomspace(1e-3, 3000, 6000)]
    H = 100 * np.sqrt(rad(np.minimum(z, 2999)) + L["params"][1] * (1 + z) ** 3 + L["params"][2])
    lb = np.r_[0, cumulative_trapezoid(MPC_GYR / H / (1 + z), z)]
    out["age_of_universe_gyr"] = float(lb[-1])
    zage = lambda t: np.interp(t, lb, z)  # noqa: E731
    base = ["gaia_bh1", "gaia_bh2", "gaia_bh3", "ngc3201_12560", "ngc3201_21859"]
    out["old_holes"] = old_holes(base, zage)
    out["old_holes_bh2_andrae"] = old_holes(["gaia_bh1", "gaia_bh2_andrae"] + base[2:], zage)
    out["old_holes_without_ngc3201"] = old_holes(base[:3], zage)
    m, s = R["pulsar_j0514"]["k"]
    out["pulsar_k95_positive"] = float(m + s * norm.ppf(norm.cdf(-m / s) + 0.95 * norm.sf(-m / s)))
    A = any(x["baryons_converted"] <= 0.25 and x["eta"] <= 0.5 for x in out["ccbh"].values())
    C = out["old_holes"]["limits"]["2.2"]["k95"] >= 3.0
    B = min(x["minus_LCDM"] for x in out["ccbh"].values())
    out["criteria"] = {"A_passes": bool(A), "C_passes": bool(C), "B_delta_chi2_most_favourable": B, "B_zone": "<=-6" if B <= -6 else (">=+6" if B >= 6 else "neutral")}
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(json.dumps(o, indent=1, ensure_ascii=False))
