#!/usr/bin/env python3
"""Note V44, tour 13, volet B : le bord de la bulle phi = 1 face au lentillage faible de KiDS (section 26).

    python scripts/42_tour13_kids_v44.py        # environ 1 min, sans donnée externe
Sortie : results/tour13_kids_v44.json. Si TOUR13_B21 désigne le dossier des profils de Brouwer et al. 2021
(Zenodo 24202463, MICE_n-body/data), le recoupement est ajouté ; sinon le dernier résultat est gardé.

Tout est ajusté en V^2 = R g_obs, qui dépend linéairement de Delta Sigma. Unités : kpc, Msun, km/s.
D1 : V_c suit mu_2D jusqu'à 250 kpc puis (r/250)^(-beta s), s = 1 donnant -18 % à 800 kpc. D2 : s = 0,5. D3 : au-delà du bord
de la bulle, la masse vue est celle du halo LCDM d'origine. Contrôles : courbe plate (s = 0) et halo LCDM.
"""
import csv
import functools
import json
import math
import os

import numpy as np
import yaml
from scipy.optimize import brentq
from scipy.special import jv
from scipy.stats import chi2 as CHI2

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour13_kids_v44.json")
with open(os.path.join(BASE, "constants.yaml"), encoding="utf-8") as fh:
    CST = yaml.safe_load(fh)
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    LIT = yaml.safe_load(fh)
R13, MO, DM = LIT["round13"], LIT["moster2013"], LIT["duttonmaccio2014"]
G = 4.30091e-6
KPC = 3.0856775814913673e19


def _a0(d=None):
    """a0 of the closed law mu_2D (constants.yaml, single source)."""
    for k, v in (CST if d is None else d).items():
        if k == "a0_2d_si":
            return v
        if isinstance(v, dict) and _a0(v) is not None:
            return _a0(v)
    return None



A0_SI = float(_a0())
A0 = A0_SI * KPC / 1e6
H0 = float(CST["v40_2"]["h0_km_s_mpc"])
RHOC = 3 * (H0 / 1000) ** 2 / (8 * math.pi * G)
BETA = math.log(1 / 0.82) / math.log(800 / 250)
R0 = 250.0


# --- models -------------------------------------------------------------------------------------------------------------

def v2_mu2d(r, mb):
    """V^2 of an isolated point mass in the closed law mu_2D(x) = 1 - (1 + sqrt(2x)) exp(-sqrt(2x))."""
    gn = G * mb / np.asarray(r, float) ** 2 / A0
    lo, hi = np.zeros_like(gn), gn + np.sqrt(gn) + 1.0
    for _ in range(80):
        x = 0.5 * (lo + hi)
        s = np.sqrt(2 * x)
        low = x * (1 - (1 + s) * np.exp(-s)) < gn
        lo, hi = np.where(low, x, lo), np.where(low, hi, x)
    return 0.5 * (lo + hi) * A0 * r


def fade(r, s):
    """Decline factor on V^2 (not on V)."""
    return np.where(r > R0, (np.asarray(r) / R0) ** (-2 * BETA * s), 1.0)


def mstar_from_mb(mb, gas):
    if gas == "cold":
        f = lambda m: (11550 * m**-0.46 + 0.07) / (0.75 - 38.2 * (m / 1.5e24) ** 0.22)  # noqa: E731
    else:
        f = lambda m: 10**-5.414 * m**0.47  # noqa: E731
    return brentq(lambda lm: 10**lm * (1 + f(10**lm)) - mb, 7, 13)


def log_m200(lms):
    def f(lm):
        x = 10 ** (lm - MO["log10_M1"])
        return lm + math.log10(2 * MO["N"] / (x ** -MO["beta"] + x ** MO["gamma"])) - lms
    return brentq(f, 8, 17)


def m_nfw(r, lm, cfac=1.0):
    m = 10**lm
    r200 = (3 * m / (800 * math.pi * RHOC)) ** (1 / 3)
    c = cfac * 10 ** (DM["a"] + DM["b"] * (lm + math.log10(H0 / 100) - 12))
    f = lambda x: np.log1p(x) - x / (1 + x)  # noqa: E731
    return m * f(np.asarray(r) / r200 * c) / f(c)


RE = np.geomspace(20, 3000, 1500)


def edge(v_in, mb, mh):
    """Radius where the mu_2D curve (v_in on RE) meets baryons + undisturbed halo (mh on RE): the edge of the phi = 1 bubble (D3)."""
    d = v_in - G * (mb + mh) / RE
    i = np.flatnonzero((d[:-1] < 0) & (d[1:] >= 0))
    return float(RE[i[-1]]) if len(i) else (0.0 if d[-1] >= 0 else math.inf)


def growth_ratio(z, om):
    a = np.linspace(1e-4, 1, 20000)
    e = np.sqrt(om / a**3 + 1 - om)
    c = np.cumsum(1 / (a * e) ** 3) * (a[1] - a[0]) * e
    return float(np.interp(1 / (1 + z), a, c) / c[-1])


def power():
    """Linear P(k) at the lens redshift: Eisenstein and Hu 1998 no-wiggle shape, normalised to sigma_8. k in 1/Mpc comoving."""
    p = R13["two_halo"]
    h, om = p["h"], p["omega_m"] * p["h"] ** 2
    ob = p["omega_b_h2"]
    k = np.geomspace(1e-5, 200, 30000)
    s = 44.5 * np.log(9.83 / om) / np.sqrt(1 + 10 * ob**0.75)
    a = 1 - 0.328 * np.log(431 * om) * ob / om + 0.38 * np.log(22.3 * om) * (ob / om) ** 2
    q = k * (2.7255 / 2.7) ** 2 / (om * (a + (1 - a) / (1 + (0.43 * k * s) ** 4)))
    lo = np.log(2 * np.e + 1.8 * q)
    pk = k ** p["n_s"] * (lo / (lo + (14.2 + 731 / (1 + 62.5 * q)) * q * q)) ** 2
    x = k * 8 / h
    s2 = np.trapezoid(pk * (3 * (np.sin(x) - x * np.cos(x)) / x**3) ** 2 * k**3 / (2 * np.pi**2), np.log(k))
    return k, pk * p["sigma8"] ** 2 / s2 * growth_ratio(p["z"], p["omega_m"]) ** 2


KP = power()
RHOM0 = R13["two_halo"]["omega_m"] * 3 * (100 * R13["two_halo"]["h"]) ** 2 / (8 * math.pi * G / 1e3)  # Msun / Mpc^3, today


@functools.lru_cache(maxsize=None)
def _v2_2halo(r):
    """V^2 of the linear correlated matter for b = 1, no exclusion; r in physical kpc."""
    k, pk = KP
    z = R13["two_halo"]["z"]
    out = []
    for x in r:
        q = k * x * (1 + z) / 1000
        w = np.where(q < 0.02, 1 - q * q / 10, 3 * (np.sin(q) - q * np.cos(q)) / np.maximum(q, 1e-9) ** 3)
        d = np.trapezoid(pk * w * np.exp(-((k / 100) ** 2)) * k**3 / (2 * np.pi**2), np.log(k))
        out.append(G * 4 / 3 * math.pi * RHOM0 * (1 + z) ** 3 / 1e9 * d * x**2)
    return np.array(out)


def v2_2halo(r):
    return _v2_2halo(tuple(np.atleast_1d(r).tolist()))


def dsigma_2halo(r):
    """Delta Sigma in Msun/pc^2 for b = 1, Gemini's formula."""
    k, pk = KP
    z = R13["two_halo"]["z"]
    return np.array([(1 + z) ** 2 * RHOM0 * np.trapezoid(pk * jv(2, k * x * (1 + z) / 1000) * np.exp(-((k / 100) ** 2)) * k * k / (2 * np.pi), np.log(k))
                     for x in np.atleast_1d(r)]) / 1e12


# --- data ---------------------------------------------------------------------------------------------------------------

def deprojection(R, n=4001):
    """g(R_a) = 4G int_0^{pi/2} dtheta DS(R_a / sin theta), DS linear between bins and DS ~ 1/R beyond the last one."""
    t = (np.arange(n) + 0.5) / n * np.pi / 2
    D = np.zeros((len(R), len(R)))
    for a, ra in enumerate(R):
        x = ra / np.sin(t)
        for i in range(len(R)):
            e = np.zeros(len(R))
            e[i] = 1
            y = np.interp(np.minimum(x, R[-1]), R, e)
            D[a, i] = np.mean(np.where(x > R[-1], y * R[-1] / x, y)) * np.pi / 2
    return D


@functools.lru_cache(maxsize=None)
def load(sample):
    p = os.path.join(BASE, R13["mistele2024"]["file"])
    rows = [r for r in csv.DictReader(x for x in open(p, encoding="utf-8") if x[0] != "#") if r["sample"] == sample]
    R = np.array([float(r["R_kpc"]) for r in rows])
    D = deprojection(R)
    C = D @ np.diag(R**-2.0) @ D.T  # shape noise: the error on DS falls as 1/R in logarithmic annuli
    rho = C / np.sqrt(np.outer(np.diag(C), np.diag(C)))
    out = []
    for i in range(1, 5):
        if not any(r[f"Vc{i}"] for r in rows):
            continue
        ok = np.array([bool(r[f"Vc{i}"]) for r in rows])
        v, e, s = (np.array([float(r[f"Vc{i}{x}"]) for r in rows if r[f"Vc{i}"]]) for x in ("", "_err_stat", "_err_syst"))
        out.append({"bin": i, "lmb": R13["mistele2024"]["log10_mb"][sample][i - 1], "R": R[ok], "y": v * v, "stat": 2 * v * e, "syst": 2 * v * s,
                    "rho": rho[np.ix_(ok, ok)]})
    return out


def cut(b, rmax, syst="corr", diag=False, rmin=0.0):
    m = (b["R"] <= rmax) & (b["R"] >= rmin)
    C = np.outer(b["stat"][m], b["stat"][m]) * (np.eye(m.sum()) if diag else b["rho"][np.ix_(m, m)])
    C = C + (np.outer(b["syst"][m], b["syst"][m]) if syst == "corr" else np.diag(b["syst"][m] ** 2))
    return b["R"][m], b["y"][m], np.linalg.inv(C)


# --- fits ---------------------------------------------------------------------------------------------------------------

SG = np.round(np.arange(-4, 6.001, 0.05), 3)
DG = np.round(np.arange(-0.8, 0.8001, 0.01), 3)
BG = np.round(np.arange(0, 1.5001, 0.025), 4)
HG = np.round(np.arange(-0.6, 0.6001, 0.04), 3)


def quad_b(base, t2, y, P):
    """chi2 for every b of BG, base shape (..., n)."""
    r = y - base
    Pr = r @ P
    a, c, d = np.sum(Pr * r, -1), Pr @ t2, float(t2 @ P @ t2)
    return a[..., None] - 2 * BG * c[..., None] + BG**2 * d


def table_decline(b, rmax, **k):
    """chi2[s, delta, b2h] for one mass bin."""
    R, y, P = cut(b, rmax, **k)
    base = np.array([v2_mu2d(R, 10 ** (b["lmb"] + d)) for d in DG])
    f = np.array([fade(R, s) for s in SG])
    return quad_b(base[None] * f[:, None], v2_2halo(R), y, P), len(R)


def table_halo(b, rmax, gas, bubble, **k):
    """chi2[halo shift, delta, b2h], including the 0.2 dex prior on the halo mass; bubble: mu_2D inside the edge (D3)."""
    R, y, P = cut(b, rmax, **k)
    lm = log_m200(mstar_from_mb(10 ** b["lmb"], gas))
    out, ed = np.zeros((len(HG), len(DG), len(R))), {}
    mbs = 10 ** (b["lmb"] + DG)
    vr, ve = (np.array([v2_mu2d(x, m) for m in mbs]) if bubble else None for x in (R, RE))
    for i, h in enumerate(HG):
        mr, me = m_nfw(R, lm + h), m_nfw(RE, lm + h)
        for j, mb in enumerate(mbs):
            v = G * (mb + mr) / R
            if bubble:
                e = edge(ve[j], mb, me)
                v = np.where(R < e, vr[j], v)
                if h == 0 and DG[j] == 0:
                    ed = {"edge_kpc": e, "V_out_800_over_V_in_250": float(np.sqrt(G * (mb + m_nfw(800.0, lm)) / 800 / v2_mu2d(np.array([250.0]), mb)[0]))}
            out[i, j] = v
    return quad_b(out, v2_2halo(R), y, P) + (HG / 0.2)[:, None, None] ** 2, len(R), dict(ed, log10_m200=lm)


def table_nfw(b, rmax, cfac=1.0, **k):
    """chi2[log M200, b2h] of the LCDM control with a free halo mass (added after the results of the planned control were seen)."""
    R, y, P = cut(b, rmax, **k)
    lm = np.arange(10.6, 14.001, 0.02)
    v = np.array([G * (10 ** b["lmb"] + m_nfw(R, x, cfac)) / R for x in lm])
    return quad_b(v, v2_2halo(R), y, P), len(R), lm


def parabola(x, y):
    i = int(np.clip(np.argmin(y), 1, len(x) - 2))
    a, b, c = np.polyfit(x[i - 1:i + 2] - x[i], y[i - 1:i + 2], 2)
    return (float(x[i] - b / (2 * a)), float(c - b * b / (4 * a))) if a > 0 else (float(x[np.argmin(y)]), float(y.min()))


def profile(tabs, amp, bmode, bias=None):
    """chi2(s) after profiling the nuisances. amp: 'free' or a prior width in dex on a common shift; bmode: 0, 1, 'common', 'per_bin', 'M24'."""
    n = len(tabs)
    if bmode in (0, 1):
        t = [x[:, :, [int(np.argmin(np.abs(BG - bmode)))]] for x in tabs]
    elif bmode == "M24":
        t = [x[:, :, [int(np.argmin(np.abs(BG - bias[i])))]] for i, x in enumerate(tabs)]
    elif bmode == "per_bin":
        t = [x.min(2, keepdims=True) for x in tabs]
    else:
        t = tabs
    if amp == "free":
        t = [x.min(1, keepdims=True) for x in t]
        tot = sum(t)
    else:
        tot = sum(t) + (DG / amp)[None, :, None] ** 2
    c = tot.reshape(len(tot), -1)
    j = c.argmin(1)
    best = c.min(1)
    where = []
    for i in range(len(c)):
        d, b = np.unravel_index(j[i], tot.shape[1:])
        if bmode == "per_bin":
            row = []
            for x in tabs:
                y = x[i] if amp != "free" else x[i]
                dd = d if amp != "free" else int(np.argmin(y.min(1)))
                row.append(float(BG[int(np.argmin(y[dd]))]))
            where.append(row)
        elif bmode == "common":
            where.append(float(BG[b]))
        else:
            where.append(bmode if bmode != "M24" else list(bias[:n]))
    return best, where


def tension(tabs, npts, amp, bmode, bias=None):
    c, w = profile(tabs, amp, bmode, bias)
    s, m = parabola(SG, c)
    at = lambda x: float(np.interp(x, SG, c))  # noqa: E731
    below = SG[c <= m + 1]
    ds = {1.0: "D1", 0.5: "D2", 0.0: "flat"}
    k = (len(tabs) if amp == "free" else 0) + {"per_bin": len(tabs), "common": 1}.get(bmode, 0)
    o = {"s_best": s, "sigma_s": float((below[-1] - below[0]) / 2), "s_range_1sigma": [float(below[0]), float(below[-1])], "n_points": npts, "n_free": k}
    for x, name in ds.items():
        i = int(np.argmin(np.abs(SG - x)))
        o[name] = {"chi2": at(x), "tension_sigma": float(np.sign(s - x) * np.sqrt(max(at(x) - m, 0))), "p_value": float(CHI2.sf(at(x), npts - k)), "b_eff": w[i]}
    o["chi2_D1_minus_flat"] = o["D1"]["chi2"] - o["flat"]["chi2"]
    return o


AMPS = {"amplitude_libre": "free", "decalage_commun_0.10": 0.10, "decalage_commun_0.15": 0.15}
BMODES = {"b=0": 0, "b=1": 1, "b_commun_0_1.5": "common", "b_par_tranche_0_1.5": "per_bin", "b_Mistele": "M24"}
GAS = {"LTG": ["cold"] * 4, "ETG": ["hot"] * 4, "All": ["cold"] * 3 + ["hot"]}


def decline(sample, rmax, **k):
    d = load(sample)
    t = [table_decline(b, rmax, **k) for b in d]
    bias = [R13["mistele2024"]["two_halo_bias"][b["bin"] - 1] for b in d]
    tabs, n = [x[0] for x in t], sum(x[1] for x in t)
    return {a: {m: tension(tabs, n, v, w, bias) for m, w in BMODES.items()} for a, v in AMPS.items()}


def halos(sample, rmax, **k):
    d = load(sample)
    bias = [R13["mistele2024"]["two_halo_bias"][b["bin"] - 1] for b in d]
    out = {}
    for name, bubble in (("D3", True), ("LCDM", False)):
        t = [table_halo(b, rmax, GAS[sample][b["bin"] - 1], bubble, **k) for b in d]
        n, r = sum(x[1] for x in t), {"bins": [x[2] for x in t]}
        for m, w in BMODES.items():
            # baryonic mass: free (D3, where it sets the inner speed), nominal for the LCDM control
            z = [x[0] if bubble else x[0][:, [int(np.argmin(np.abs(DG)))], :] for x in t]
            if w in (0, 1):
                j = [int(np.argmin(np.abs(BG - w)))] * len(z)
                c = [x[:, :, i].min() for x, i in zip(z, j)]
                bb = [float(w)] * len(z)
            elif w == "M24":
                j = [int(np.argmin(np.abs(BG - q))) for q in bias]
                c, bb = [x[:, :, i].min() for x, i in zip(z, j)], bias
            elif w == "per_bin":
                c = [x.min() for x in z]
                bb = [float(BG[np.unravel_index(x.argmin(), x.shape)[2]]) for x in z]
            else:
                s = sum(x.min((0, 1)) for x in z)
                c, bb = [s.min()], [float(BG[s.argmin()])]
            free = (len(z) if bubble else 0) + {"per_bin": len(z), "common": 1}.get(w, 0)
            r[m] = {"chi2": float(sum(c)), "n_points": n, "n_free": free, "p_value": float(CHI2.sf(sum(c), n - free)), "b_eff": bb}
        out[name] = r
    return out


def after_the_fact(sample, rmin=50.0, rmax=800.0):
    """Controls added after the planned results: points under 50 kpc removed (as Mistele et al. do for V_flat), and free halo masses."""
    d = load(sample)
    bias = [R13["mistele2024"]["two_halo_bias"][b["bin"] - 1] for b in d]
    out = {}
    for lab, rm in (("R>50", rmin), ("R>0", 0.0)):
        t = [table_decline(b, rmax, rmin=rm) for b in d]
        q = [table_nfw(b, rmax, rmin=rm) for b in d]
        n, o = sum(x[1] for x in t), {}
        for m, w in BMODES.items():
            o[m] = tension([x[0] for x in t], n, "free", w, bias)
            if w == "per_bin":
                i = [np.unravel_index(x[0].argmin(), x[0].shape) for x in q]
            elif w == "common":
                j = int(np.argmin(sum(x[0].min(0) for x in q)))
                i = [(int(x[0][:, j].argmin()), j) for x in q]
            else:
                j = [int(np.argmin(np.abs(BG - (bias[a] if w == "M24" else w)))) for a in range(len(q))]
                i = [(int(x[0][:, a].argmin()), a) for x, a in zip(q, j)]
            c = float(sum(x[0][a] for x, a in zip(q, i)))
            k = len(q) + {"per_bin": len(q), "common": 1}.get(w, 0)
            o[m]["LCDM_free_halo"] = {"chi2": c, "n_free": k, "p_value": float(CHI2.sf(c, n - k)), "log10_m200": [float(x[2][a[0]]) for x, a in zip(q, i)],
                                      "b_eff": [float(BG[a[1]]) for a in i], "chi2_minus_flat": c - o[m]["flat"]["chi2"]}
        out[lab] = o
    out["LCDM_concentration"] = {}
    for lab, a, z in (("50-300", 50.0, 300.0), ("50-800", 50.0, 800.0), ("0-800", 0.0, 800.0)):
        flat = sum(float(table_decline(b, z, rmin=a)[0][int(np.argmin(np.abs(SG)))].min()) for b in d)
        out["LCDM_concentration"][lab] = {"flat_chi2": flat, "n_points": int(sum(((b["R"] >= a) & (b["R"] <= z)).sum() for b in d)),
                                          "LCDM_minus_flat": {str(c): float(sum(table_nfw(b, z, c, rmin=a)[0].min() for b in d)) - flat for c in (0.5, 0.7, 1.0)}}
    return out


def bubble_example(mb=6.5e10, masses=(1.1e12, 1.5e12, 1.8e12, 2.0e12)):
    """Edge and decline of D3 for the reference spiral of the notes (6.5e10 Msun of baryons), for several halo masses."""
    vin, out = v2_mu2d(RE, mb), []
    for m in masses:
        lm = math.log10(m)
        e = edge(vin, mb, m_nfw(RE, lm))
        v = [math.sqrt(v2_mu2d(np.array([x]), mb)[0] if x < e else G * (mb + m_nfw(x, lm)) / x) for x in (250.0, 800.0)]
        out.append({"m200": m, "edge_kpc": e, "V250": v[0], "V800": v[1], "decline": v[1] / v[0] - 1})
    return out


# --- cross-check with Brouwer et al. 2021 ---------------------------------------------------------------------------------

def projector(R, rgrid):
    """4 G R DS(R) as a linear operator on V^2 tabulated on rgrid (kpc), averaged over logarithmic annuli of the data."""
    M = np.diag(rgrid / G)
    dM = np.vstack([M[:1], np.diff(M, axis=0)])
    rs = np.r_[rgrid[0] / 2, np.sqrt(rgrid[1:] * rgrid[:-1])]
    mp = lambda x: (np.where(rs > x, 1 - np.sqrt(np.maximum(0, 1 - (x / rs) ** 2)), 1.0) @ dM)  # noqa: E731
    q = np.exp(np.median(np.abs(np.diff(np.log(R)))) / 2)
    out = []
    for x in R:
        s = (mp(x * q) - mp(x / q)) / (np.pi * x * x * (q * q - 1 / q / q))
        out.append(4 * G * x * (mp(x) / (np.pi * x * x) - s))
    return np.array(out)


def brouwer(folder, rmax):
    tabs, n = [], 0
    rg = np.geomspace(5, 6000, 700)
    for i in range(1, 5):
        a = np.loadtxt(os.path.join(folder, f"Fig-9_RAR-KiDS-isolated_Massbin-{i}.txt"))
        a = a[np.argsort(a[:, 4])]
        R = a[:, 4] * 1000
        mb = float(np.median(a[:, 0] * (R * KPC) ** 2) / 6.6743e-11 / 1.98847e30)
        m = (R >= 30) & (R <= rmax)
        f = R[m] * KPC / 1e6
        y, e = a[m, 1] * f, (a[m, 3] - a[m, 2]) / 2 * f
        K = projector(R[m], rg)
        base = np.array([v2_mu2d(rg, mb * 10**d) for d in DG])
        c = np.array([quad_b((base * fade(rg, s)) @ K.T, K @ v2_2halo(rg), y, np.diag(e**-2)) for s in SG])
        tabs.append(c)
        n += int(m.sum())
    return {a: {k: tension(tabs, n, v, w, R13["mistele2024"]["two_halo_bias"]) for k, w in BMODES.items()} for a, v in AMPS.items()}


def main():
    out = {"script": "scripts/42_tour13_kids_v44.py", "a0": A0_SI, "beta": BETA,
           "two_halo_dsigma_b1": {"R_kpc": [250, 800], "Msun_pc2": dsigma_2halo([250, 800]).tolist()},
           "two_halo_V_b1_kms": {"R_kpc": [250, 800], "V": np.sqrt(v2_2halo([250, 800])).tolist()}, "samples": {}}
    for s in ("LTG", "All", "ETG"):
        out["samples"][s] = {"R<800": decline(s, 800.0), "R<1000": decline(s, 1000.0), "halos_R<800": halos(s, 800.0), "halos_R<1000": halos(s, 1000.0)}
        out["samples"][s]["syst_non_correlee_R<800"] = decline(s, 800.0, syst="diag")
        out["samples"][s]["stat_diagonale_R<800"] = decline(s, 800.0, diag=True)
        out["samples"][s]["apres_coup_R<800"] = after_the_fact(s)
    out["bulle_D3_spirale_6.5e10"] = bubble_example()
    f = os.environ.get("TOUR13_B21")
    if f:
        out["brouwer2021_R<800"] = brouwer(f, 800.0)
    elif os.path.exists(OUT):
        with open(OUT, encoding="utf-8") as fh:
            out["brouwer2021_R<800"] = json.load(fh).get("brouwer2021_R<800")
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(json.dumps({k: o[k] for k in ("a0", "beta", "two_halo_dsigma_b1", "two_halo_V_b1_kms")}))
    for s, d in o["samples"].items():
        for a in AMPS:
            for m in BMODES:
                t = d["R<800"][a][m]
                print(s, a, m, f"s={t['s_best']:.2f}+-{t['sigma_s']:.2f}", *(f"{n}: {t[n]['tension_sigma']:+.2f} (p={t[n]['p_value']:.3f})" for n in ("D1", "D2", "flat")),
                      f"dchi2(D1-flat)={t['chi2_D1_minus_flat']:+.2f}", "b:", t["D1"]["b_eff"])
        for n in ("D3", "LCDM"):
            print(s, n, d["halos_R<800"][n]["bins"])
            for m in BMODES:
                print("   ", m, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in d["halos_R<800"][n][m].items()})
