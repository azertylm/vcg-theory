#!/usr/bin/env python3
"""Note V44, tour 21 : profils bruts Delta Sigma, par type (KiDS) et avec isolement spectroscopique (DESI) (section 42).

    python scripts/63_tour21_profils_bruts_v44.py convert BROUWER_DIR LI_ZIP   # copie compacte des profils publics dans data/literature
    python scripts/63_tour21_profils_bruts_v44.py mocks                        # témoins du volet B, avant la comparaison aux données
    python scripts/63_tour21_profils_bruts_v44.py                              # volets A et B, environ 5 min
Sorties : results/tour21_temoins_v44.json et results/tour21_profils_bruts_v44.json

Chaque modèle donne une masse effective M(r) = r V^2 / G, projetée en Delta Sigma par un opérateur linéaire. Unités : kpc, Msun, km/s,
Delta Sigma en Msun/pc^2, h = 0.7 comme les données. Les a priori uniformes sont tirés à travers la fonction de répartition normale.
"""
import importlib.util
import json
import math
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import yaml
from numpy.polynomial.hermite_e import hermegauss
from scipy.interpolate import RegularGridInterpolator
from scipy.optimize import minimize
from scipy.special import log_ndtr, ndtr
from scipy.stats import chi2 as CHI2

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LITD = os.path.join(BASE, "data", "literature")
OUT = os.path.join(BASE, "results", "tour21_profils_bruts_v44.json")
OUT_M = os.path.join(BASE, "results", "tour21_temoins_v44.json")
FA, FB = os.path.join(LITD, "brouwer2021_types.npz"), os.path.join(LITD, "li2026_delta_sigma.npz")


def _load(name, file):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", file))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


K = _load("kids42d", "42_tour13_kids_v44.py")
with open(os.path.join(LITD, "paris_v44.yaml"), encoding="utf-8") as fh:
    LIT = yaml.safe_load(fh)
R21, R19, MB16 = LIT["round21"], LIT["round19"], LIT["round19"]["mandelbaum2016"]
G, H = K.G, R21["h70"]
RHOC = 3 * (H / 10) ** 2 / (8 * math.pi * G)
ACC = 1e6 / K.KPC                         # (km/s)^2 / kpc in m/s^2
GD = LIT["round14"]["mcgaugh_a0"] / ACC
SAMPLES = ("clean1", "low30", "clean2", "middle40", "high30", "kids_photometric", "kids_control", "injection_spec", "injection_noisy")
NAMES = ("LCDM", "VCG", "MOND")


# --- public data ------------------------------------------------------------------------------------------------------------

def convert(bdir, lizip):
    import io
    import zipfile
    o = {}
    for s in ("Color", "Sersic"):
        for i in (1, 2):
            d = np.loadtxt(os.path.join(bdir, f"Fig-8_RAR-KiDS-isolated_{s}bin_{i}.txt"), comments="#")
            o[f"{s.lower()}{i}"] = np.column_stack([d[:, 0], d[:, 1] / d[:, 4], d[:, 3] / d[:, 4]])      # g_bar, ESD, error (bias corrected)
    np.savez_compressed(FA, **o)
    z, o = zipfile.ZipFile(lizip), {}
    p = {"clean1": "lensing/combined/clean1", "clean2": "lensing/combined/clean2", "low30": "lensing/combined/low30", "middle40": "lensing/combined/middle40",
         "high30": "lensing/combined/high30", "kids_photometric": "kids/mistele", "kids_control": "kids/control"}
    f = {k: (v + "_delta_sigma.csv", v + "_delta_sigma_covariance.npy") for k, v in p.items()}
    f.update({f"injection_{k}": (f"redshift_injection/delta_sigma_{k}.csv", f"redshift_injection/delta_sigma_{k}_covariance.npy") for k in ("spec", "noisy")})
    for k, (a, b) in f.items():
        t = z.read("wlrotation-data/" + a).decode().strip().split("\n")[1:]
        o[k] = np.array([[float(x) for x in ln.split(",")[:3]] for ln in t])
        o[k + "_cov"] = np.load(io.BytesIO(z.read("wlrotation-data/" + b)), allow_pickle=False)
    for k in ("clean1", "low30", "middle40", "high30"):              # deprojected V^2, used only to reproduce the published table (script 64)
        t = z.read(f"wlrotation-data/rotation/{k}_v2.csv").decode().strip().split("\n")[1:]
        o[k + "_v2"] = np.array([[float(x) for x in ln.split(",")[:3]] for ln in t])
        o[k + "_v2_cov"] = np.load(io.BytesIO(z.read(f"wlrotation-data/rotation/{k}_v2_covariance.npy")), allow_pickle=False)
    np.savez_compressed(FB, **o)


# --- projection ---------------------------------------------------------------------------------------------------------------

RG = np.geomspace(0.5, 3e4, 700)
LG = np.log(RG)


def operator(R):
    """Rows A so that Delta Sigma(R) = A @ M(RG), in Msun/pc^2 for M in Msun."""
    D = np.gradient(np.eye(len(RG)), LG, axis=0)
    out = []
    for x in np.atleast_1d(R):
        t = np.linspace(0, math.acosh(RG[-1] / x), 3001)
        w = np.full(len(t), t[1] - t[0])
        w[[0, -1]] *= 0.5
        lr = np.log(x * np.cosh(t))
        j = np.clip(np.searchsorted(LG, lr) - 1, 0, len(LG) - 2)
        f = np.clip((lr - LG[j]) / (LG[j + 1] - LG[j]), 0, 1)
        k = w * (np.tanh(t) * (1 - np.tanh(t)) / math.pi - 1 / (2 * math.pi * np.cosh(t) ** 2))
        v = np.bincount(j, k * (1 - f), len(LG)) + np.bincount(j + 1, k * f, len(LG))
        i = int(np.clip(np.searchsorted(LG, math.log(x)) - 1, 0, len(LG) - 2))
        q = (math.log(x) - LG[i]) / (LG[i + 1] - LG[i])
        m = np.zeros(len(LG))
        m[i], m[i + 1] = (1 - q) / math.pi, q / math.pi
        out.append((v @ D + m) / x**2 / 1e6)
    return np.array(out)


RT = np.geomspace(15, 4000, 90)            # radii of the tables
LRT = np.log(RT)
OP = operator(RT)
LMH = np.round(np.arange(9.0, 15.501, 0.05), 3)
DCG = np.round(np.arange(-1.2, 0.8001, 0.05), 3)
X9, W9 = hermegauss(9)
W9 = W9 / W9.sum()


def halo_table(tau, cfac):
    """log Delta Sigma of one halo (NFW if tau is None, BMO with r_t = tau r200 otherwise) on LMH x DCG x RT."""
    T = np.empty((len(LMH), len(DCG), len(RT)))
    x = RG[:, None]
    for i, lm in enumerate(LMH):
        r2 = (3 * 10**lm / (800 * math.pi * RHOC)) ** (1 / 3)
        rs = r2 / (cfac * 10 ** (DCG + K.DM["a"] + K.DM["b"] * (lm + math.log10(H) - 12)))
        rho = 1 / (x / rs * (1 + x / rs) ** 2)
        if tau is not None:
            rho = rho * (tau * r2) ** 2 / ((tau * r2) ** 2 + x * x)
        q = 4 * math.pi * x**3 * rho
        M = np.vstack([q[:1] / 2, q[:1] / 2 + np.cumsum(0.5 * (q[1:] + q[:-1]) * np.diff(LG)[:, None], 0)])
        m2 = np.array([np.interp(math.log(r2), LG, M[:, j]) for j in range(len(DCG))])
        T[i] = np.log(OP @ (M * 10**lm / m2)).T
    return T


def mixed(T, s):
    """Log-normal mass scatter s (dex) whose mean mass is the table entry."""
    out, shift = 0.0, -0.5 * math.log(10) * s * s
    for a, w in zip(X9, W9):
        l1 = np.clip(LMH + shift + s * a, LMH[0], LMH[-1])
        j = np.clip(np.searchsorted(LMH, l1) - 1, 0, len(LMH) - 2)
        f = ((l1 - LMH[j]) / (LMH[j + 1] - LMH[j]))[:, None, None]
        out = out + w * np.exp(T[j] * (1 - f) + T[j + 1] * f)
    return RegularGridInterpolator((LMH, DCG, LRT), np.log(out), bounds_error=False, fill_value=None)


def nu_rar(y):
    return 1 / -np.expm1(-np.sqrt(y))


LMB = np.round(np.arange(8.6, 12.601, 0.05), 3)
LE = np.round(np.arange(-5.0, 1.0001, 0.1), 3)
_LY = np.linspace(-9, 6, 15001)
_LGL = np.log10(10**_LY * nu_rar(10**_LY))


def law_tables():
    """log Delta Sigma(log Mb, ln R) of the MOND law, with external field (extra axis), and of mu_2D with and without the 18 % decline."""
    m = 10 ** LMB[:, None]
    y = G * m / RG**2 / GD
    t = {"MOND": y * nu_rar(y) * GD}
    v2 = np.array([K.v2_mu2d(RG, 10**x) for x in LMB])
    t["mu2D"], t["mu2D_decline"] = v2 / RG, v2 * K.fade(RG, 1.0) / RG
    out = {k: RegularGridInterpolator((LMB, LRT), np.log((g * RG**2 / G) @ OP.T), bounds_error=False, fill_value=None) for k, g in t.items()}
    E = []
    for le in LE:                                                    # 1D form of Famaey and McGaugh 2012: g = G(gN + F(e)) - e
        e = 10**le
        q = y + 10 ** np.interp(le, _LGL, _LY)
        g = np.maximum(q * nu_rar(q) - e, 1e-12) * GD
        E.append(np.log((g * RG**2 / G) @ OP.T))
    out["MOND+EFE"] = RegularGridInterpolator((LE, LMB, LRT), np.array(E), bounds_error=False, fill_value=None)
    return out


_TAB = {}


def tab(name):
    if name in _TAB:
        return _TAB[name]
    if name.startswith("BMO") or name.startswith("NFW"):
        q = R21["halo_recipe"]
        T = halo_table(q["tau"], q["concentration_factor"]) if name.startswith("BMO") else halo_table(None, 1.0)
        for t in ("red", "blue"):
            _TAB[name[:3] + "_" + t] = mixed(T, q["scatter_dex"][t] if name.startswith("BMO") else R19["mass_mixing_dex"])
    else:
        _TAB.update(law_tables())
    return _TAB[name]


T2H = np.interp(LRT, LRT, K.dsigma_2halo(RT))


def two_halo(lr):
    return np.interp(lr, LRT, T2H)


# --- ingredients ----------------------------------------------------------------------------------------------------------------

def f_cold(lms):
    return 10 ** (-0.69 * lms + 6.63)


_LS = np.linspace(8, 13, 2001)
_LMG = _LS + np.log10(1 + f_cold(_LS))


def lms_of_mgal(lm):
    return np.interp(lm, _LMG, _LS)


def _m200(kind):
    """log10 M200c as a function of log10 M*, from table B1 of Mandelbaum et al. 2016 (M200m), linear extrapolation."""
    c = []
    for lm in MB16[kind]:
        m = 10 ** (lm - math.log10(H))
        r = (3 * m / (800 * math.pi * RHOC * MB16["omega_m"])) ** (1 / 3)
        f = lambda s: np.log1p(s) - s / (1 + s)  # noqa: E731
        lo, hi = lm - 1.5, lm + 0.5
        for _ in range(60):
            q = 0.5 * (lo + hi)
            r2 = (3 * 10**q / (800 * math.pi * RHOC)) ** (1 / 3)
            cc = 10 ** (K.DM["a"] + K.DM["b"] * (q + math.log10(H) - 12))
            lo, hi = (q, hi) if 10**q * f(r / r2 * cc) / f(cc) < m else (lo, q)
        c.append(0.5 * (lo + hi))
    return np.array(c)


XM = np.array(MB16["log10_mstar"])
M200 = {k: _m200(k) for k in ("red", "blue")}


def m200(kind, lms):
    y = M200[kind]
    lo, hi = y[0] + (lms - XM[0]) * (y[1] - y[0]) / (XM[1] - XM[0]), y[-1] + (lms - XM[-1]) * (y[-1] - y[-2]) / (XM[-1] - XM[-2])
    return np.where(lms < XM[0], np.maximum(lo, y[0] - 0.3), np.where(lms > XM[-1], hi, np.interp(lms, XM, y)))


def uni(u, a, b):
    return a + (b - a) * ndtr(u)


def ev(t, *cols):
    """Evaluate a table for vectors of parameters and an (n, k) array of ln R; the last column is ln R."""
    lr = cols[-1]
    c = [np.broadcast_to(np.asarray(x)[:, None], lr.shape) for x in cols[:-1]]
    return np.exp(tab(t)(np.stack(c + [lr], -1)))


def central(lmb, lr):
    return 10 ** lmb[:, None] / (math.pi * np.exp(2 * lr)) / 1e6


# --- models ---------------------------------------------------------------------------------------------------------------------

class Model:
    """Unit-Gaussian parameters. Volet A: gas+stars mass, baryons blue, baryons red, [halo mass, red-blue, concentration] or [external field].
    Volet B: stellar mass, red fraction, baryons blue, baryons red, then the same. The environment amplitude is integrated analytically."""

    def __init__(self, name, data, env=None, halo="BMO", red=None):
        self.name, self.d, self.halo = name, data, halo
        self.env = env or ((0.0, 1.0) if data["volet"] == "A" else tuple(R21["li2026"]["environment_range"]))
        self.red = red or tuple(R21["baryon_red_range_dex"])
        self.k0 = 3 if data["volet"] == "A" else 4
        self.dim = self.k0 + {"LCDM": 3, "VCG": 3, "MOND+EFE": 1}.get(name, 0)

    def typed(self, kind, u, lms, lmg, db, dr, lr):
        n, k0 = self.name, self.k0
        red = kind == "red"
        lmb = lmg + (dr if red else db)
        if n in ("MOND", "mu2D", "mu2D_decline"):
            return ev(n, lmb, lr)
        if n == "MOND+EFE":
            a, s = R21["efe_log10_g_over_a0"]
            return ev(n, a + s * u[:, k0], lmb, lr)
        if n == "VCG" and not red:
            return ev("mu2D_decline", lmb, lr)
        lm = m200(kind, lms) + R19["common_mass_prior_dex"] * u[:, k0] + (0.5 if red else -0.5) * R19["red_blue_prior_dex"][0] * u[:, k0 + 1]
        dc = np.clip(R19["concentration_prior_dex"] * u[:, k0 + 2], DCG[0], DCG[-1])
        star = lmg + (dr * 0.15 / 0.35 if red else db)               # stars only for the red ones: hot gas is already in M200
        return ev(f"{self.halo}_{kind}", lm, dc, lr) + central(star, lr)

    def blocks(self, u):
        """List of (y, P, model, environment template), arrays of shape (n, k)."""
        u, d = np.atleast_2d(u), self.d
        n = len(u)
        if d["volet"] == "A":
            a, s = R21["brouwer2021_types"]["log10_mgal"]
            lmg = a + s * u[:, 0]
            lms, db, dr = lms_of_mgal(lmg), R21["baryon_blue_dex"] * u[:, 1], uni(u[:, 2], *self.red)
            out = []
            for kind in ("blue", "red"):
                q = d[kind]
                lr = 0.5 * np.log(G * 10 ** lmg[:, None] / (q["g"][None] / ACC))
                out.append((q["y"], q["P"], self.typed(kind, u, lms, lmg, db, dr, lr), two_halo(lr)))
            return out
        lms, f = uni(u[:, 0], *R21["li2026"]["log10_mstar_range"]), uni(u[:, 1], *R21["li2026"]["red_fraction_range"])[:, None]
        db, dr = R21["baryon_blue_dex"] * u[:, 2], uni(u[:, 3], *self.red)
        lr = np.broadcast_to(d["lr"], (n, len(d["lr"])))
        m = (1 - f) * self.typed("blue", u, lms, lms + np.log10(1 + f_cold(lms)), db, dr, lr) + f * self.typed("red", u, lms, lms, db, dr, lr)
        return [(d["y"], d["P"], m, two_halo(lr))]

    def parts(self, u):
        o = []
        for y, P, m, t in self.blocks(u):
            r = y - m
            tP = t @ P
            o.append((np.sum(tP * t, 1), np.sum(tP * r, 1), np.sum((r @ P) * r, 1)))
        return o

    def loglike(self, u):
        s, (lo, hi) = 0.0, self.env
        for A, B, C in self.parts(u):
            if lo == hi:
                s = s - 0.5 * (C - 2 * lo * B + lo * lo * A)
                continue
            q, b0 = np.sqrt(A), B / A
            a, b = (lo - b0) * q, (hi - b0) * q
            f = a > 0
            x, z = np.where(f, -a, b), np.where(f, -b, a)
            lh, ll = log_ndtr(x), log_ndtr(z)
            s = s - 0.5 * (C - B * b0) + 0.5 * np.log(2 * math.pi / A) - math.log(hi - lo) + lh + np.log1p(-np.exp(np.minimum(ll - lh, -1e-300)))
        return s

    def logpost(self, u):
        u = np.atleast_2d(u)
        return self.loglike(u) - 0.5 * np.sum(u**2, 1) - 0.5 * self.dim * math.log(2 * math.pi)

    def fit(self, n=20000, seed=0):
        f = lambda u: -float(self.logpost(u)[0]) + 1e3 * float(np.sum(np.maximum(np.abs(u) - 6, 0) ** 2))  # noqa: E731
        k = self.dim
        starts = [np.zeros(k), np.r_[1.0, np.zeros(k - 1)], np.r_[-1.0, np.zeros(k - 1)], np.r_[np.full(k - 1, 0.5), -1.0]]
        best = min((minimize(f, x0, method="Nelder-Mead", options={"maxiter": 4000, "maxfev": 4000, "xatol": 1e-3, "fatol": 1e-4, "adaptive": True}) for x0 in starts), key=lambda r: r.fun)
        u, e = best.x, 0.1
        E = np.eye(k) * e
        Hs = np.array([[f(u + E[i] + E[j]) - f(u + E[i] - E[j]) - f(u - E[i] + E[j]) + f(u - E[i] - E[j]) for j in range(k)] for i in range(k)]) / (4 * e * e)
        w, Q = np.linalg.eigh(0.5 * (Hs + Hs.T))
        S = (Q / np.sqrt(np.clip(w, 0.6, None))) * 1.2
        rng, nu = np.random.default_rng(seed), 5
        mu = u
        for it in range(2):                                         # second pass: proposal re-centred on the weighted sample
            m0 = 4000 if it == 0 else n
            z = rng.standard_normal((m0, k)) / np.sqrt(rng.chisquare(nu, m0) / nu)[:, None]
            x = mu + z @ S.T
            lq = (math.lgamma((nu + k) / 2) - math.lgamma(nu / 2) - 0.5 * k * math.log(nu * math.pi) - 0.5 * (nu + k) * np.log1p(np.sum(z * z, 1) / nu)
                  - math.log(abs(np.linalg.det(S))))
            lw = self.logpost(x) - lq
            m = lw.max()
            p = np.exp(lw - m)
            ess, mean_w = p.sum() ** 2 / np.sum(p * p), np.mean(p)
            p = p / p.sum()
            mean = p @ x
            if it == 0 and ess > 50:
                mu, S = mean, np.linalg.cholesky((x - mean).T @ ((x - mean) * p[:, None]) + 1e-6 * np.eye(k)) * 1.15
        chi, npt, env = 0.0, 0, []
        for (A, B, C), bl in zip(self.parts(u), self.blocks(u)):
            b = float(np.clip(B[0] / A[0], *self.env))
            env.append(b)
            chi += float(C[0] - 2 * b * B[0] + b * b * A[0])
            npt += len(bl[0])
        o = {"lnZ": float(m + math.log(mean_w)), "lnZ_err": float(1 / math.sqrt(ess)), "ess": float(ess), "chi2": chi, "n_points": npt, "chi2_per_n": chi / npt,
             "p_value": float(CHI2.sf(chi, npt)), "environment": env, "mode": u.tolist()}
        c = {"baryon_red_dex": uni(x[:, self.k0 - 1], *self.red)}
        if self.d["volet"] == "A":
            c["log10_mgal"] = R21["brouwer2021_types"]["log10_mgal"][0] + R21["brouwer2021_types"]["log10_mgal"][1] * x[:, 0]
        else:
            c["log10_mstar"], c["red_fraction"] = uni(x[:, 0], *R21["li2026"]["log10_mstar_range"]), uni(x[:, 1], *R21["li2026"]["red_fraction_range"])
        if self.name in ("LCDM", "VCG"):
            c["log10_c_ratio"] = R19["concentration_prior_dex"] * x[:, self.k0 + 2]
            c["halo_mass_shift_dex"] = R19["common_mass_prior_dex"] * x[:, self.k0]
        if self.name == "MOND+EFE":
            c["log10_gext_over_a0"] = R21["efe_log10_g_over_a0"][0] + R21["efe_log10_g_over_a0"][1] * x[:, self.k0]
        o["posterior"] = {a: [float(p @ v), float(math.sqrt(max(p @ (v - p @ v) ** 2, 0)))] for a, v in c.items()}
        return o


# --- data ---------------------------------------------------------------------------------------------------------------------------

def g_of_r(r):
    return G * 10 ** R21["brouwer2021_types"]["log10_mgal"][0] / r**2 * ACC


def data_a(split="color", lo=50.0, hi=800.0, rho=0.0):
    z = np.load(FA)
    a = {k: z[f"{split}{i}"] for i, k in ((1, "?1"), (2, "?2"))}
    first, second = a["?1"], a["?2"]
    # Bin 1 = blue (u-r < 2.5) or disc (n < 2), bin 2 = red or bulge: order used by the code of Zenodo 24202463, not stated in the file headers.
    o = {"volet": "A"}
    for kind, d in (("blue", first), ("red", second)):
        m = (d[:, 0] <= g_of_r(lo) * 1.0001) & (d[:, 0] >= g_of_r(hi) * 0.9999)
        d = d[m]
        C = np.outer(d[:, 2], d[:, 2]) * rho ** np.abs(np.subtract.outer(np.arange(len(d)), np.arange(len(d)))) if rho else np.diag(d[:, 2] ** 2)
        o[kind] = {"g": d[:, 0], "y": d[:, 1], "e": d[:, 2], "P": np.linalg.inv(C)}
    return o


def data_b(sample, lo=50.0, hi=800.0):
    z = np.load(FB)
    d, C = z[sample], z[sample + "_cov"]
    R = d[:, 0] * 1000
    m = (R >= lo) & (R <= hi)
    n = R21["li2026"]["n_jackknife"]
    C = C[np.ix_(m, m)]
    return {"volet": "B", "R": R[m], "lr": np.log(R[m]), "y": d[m, 1], "C": C, "P": np.linalg.inv(C) * (n - m.sum() - 2) / (n - 1)}


def compare(d, names=NAMES + ("MOND+EFE",), **k):
    f = {n: Model(n, d, **k).fit() for n in names}
    z = {n: f[n]["lnZ"] for n in f}
    o = {"fits": f, "order": sorted((n for n in NAMES if n in z), key=lambda n: -z[n])}
    o["lead"] = z[o["order"][0]] - z[o["order"][1]]
    if "MOND" in z:
        o.update({"LCDM-MOND": z["LCDM"] - z["MOND"], "VCG-LCDM": z["VCG"] - z["LCDM"], "VCG-MOND": z["VCG"] - z["MOND"]})
    if "MOND+EFE" in z:
        mix = float(np.logaddexp(z["MOND"], z["MOND+EFE"]) - math.log(2))
        o.update({"EFE-MOND": z["MOND+EFE"] - z["MOND"], "LCDM-MONDmix": z["LCDM"] - mix, "VCG-MONDmix": z["VCG"] - mix})
    return o


def sis_nfw(sample):
    """Check against Table 1 of Li et al.: free NFW (mass, concentration) against a free flat curve, R < 1 Mpc, no environment term."""
    d = data_b(sample, 0, 1000)
    R, y, P = d["R"], d["y"], d["P"]
    s = 1 / R
    c0 = float(y @ P @ y - (s @ P @ y) ** 2 / (s @ P @ s))
    A = operator(R)
    best = 1e9
    for lm in np.arange(11, 14.01, 0.04):
        r2 = (3 * 10**lm / (800 * math.pi * RHOC)) ** (1 / 3)
        for c in np.geomspace(1, 30, 60):
            q = RG / r2 * c
            r = y - A @ (10**lm * (np.log1p(q) - q / (1 + q)) / (math.log1p(c) - c / (1 + c)))
            v = float(r @ P @ r)
            if v < best:
                best, w = v, (float(lm), float(c))
    return {"chi2_flat": c0, "chi2_nfw": best, "delta": c0 - best, "log10_m200c": w[0], "c200c": w[1], "n_points": len(R)}


def ratio(d):
    a, b = d["blue"], d["red"]
    q = np.log(b["y"] / a["y"])
    w = 1 / ((a["e"] / a["y"]) ** 2 + (b["e"] / b["y"]) ** 2)
    m = float(np.sum(w * q) / w.sum())
    return {"ratio": math.exp(m), "error": math.exp(m) / math.sqrt(w.sum()), "dex": m / math.log(10), "chi2_identical": float(np.sum(w * q * q)), "n": len(q)}


def one_mock(a):
    truth, k, sample = a
    d = data_b(sample)
    rng = np.random.default_rng(1000 * (NAMES + ("MOND+EFE",)).index(truth) + k)
    m = Model(truth, d)
    _, _, v, t = m.blocks(rng.standard_normal((1, m.dim)))[0]
    b = rng.uniform(-1, 1)
    d["y"] = v[0] + b * t[0] + rng.multivariate_normal(np.zeros(len(d["lr"])), d["C"])
    z = {n: Model(n, d).fit(4000, seed=k)["lnZ"] for n in NAMES + ("MOND+EFE",)}
    return truth, z


def mocks(n=40):
    out = {"script": "scripts/63_tour21_profils_bruts_v44.py mocks", "n_mocks_per_model": n, "samples": {}}
    for sample in ("clean1", "low30"):
        with mp.Pool(2) as p:
            r = p.map(one_mock, [(t, k, sample) for t in NAMES + ("MOND+EFE",) for k in range(n)], chunksize=2)
        o = {}
        for t in NAMES + ("MOND+EFE",):
            z = [x[1] for x in r if x[0] == t]
            q = {}
            for a, b, name in (("LCDM", "MOND", "LCDM-MOND"), ("VCG", "LCDM", "VCG-LCDM"), ("MOND+EFE", "MOND", "EFE-MOND")):
                g = np.array([x[a] - x[b] for x in z])
                q[name] = {"median": float(np.median(g)), "p16_p84": np.percentile(g, (16, 84)).tolist(), "fraction_above_3": float(np.mean(g > 3)), "fraction_below_-3": float(np.mean(g < -3))}
            o[t] = q
        out["samples"][sample] = o
    return out


def main():
    a = data_a()
    out = {"script": "scripts/63_tour21_profils_bruts_v44.py", "A": {}, "B": {}}
    A = out["A"]
    A["ratio"] = {s: ratio(data_a(s)) for s in ("color", "sersic")}
    A["ratio_all_radii"] = {s: ratio(data_a(s, 1, 1e5)) for s in ("color", "sersic")}
    A["official"] = compare(a)
    A["one_type_mu2D"] = {n: Model(n, a).fit() for n in ("mu2D", "mu2D_decline")}
    A["simple_NFW"] = Model("LCDM", a, halo="NFW").fit()
    A["sersic"] = compare(data_a("sersic"))
    A["50-300"] = compare(data_a(hi=300))
    A["with_inner_points"] = compare(data_a(lo=1))
    A["correlated_errors"] = compare(data_a(rho=0.3))
    A["masses_brouwer"] = compare(a, red=(0.0, 0.0001))
    A["masses_mistele"] = compare(a, red=(0.3499, 0.35))
    A["baryon_red_free_0.7"] = compare(a, red=(0.0, 0.7))
    B = out["B"]
    B["check_table1"] = {s: sis_nfw(s) for s in ("low30", "middle40", "high30", "clean1")}
    B["samples"] = {s: compare(data_b(s)) for s in SAMPLES}
    for s in ("clean1", "low30"):
        B["samples"][s]["all_phi1"] = {n: Model(n, data_b(s)).fit() for n in ("mu2D", "mu2D_decline")}
    B["env_0_1"] = {s: compare(data_b(s), env=(0.0, 1.0)) for s in ("clean1", "low30")}
    B["env_zero"] = {s: compare(data_b(s), env=(0.0, 0.0)) for s in ("clean1", "low30")}
    B["50-300"] = {s: compare(data_b(s, 50, 300)) for s in ("clean1", "low30")}
    return out


def show(o):
    for v, r in list(o["A"].items()):
        if isinstance(r, dict) and "order" in r:
            print("A", v, r["order"], {k: round(x, 2) for k, x in r.items() if isinstance(x, float)}, {n: (round(x["chi2"], 1), x["n_points"], round(x["p_value"], 4), round(x["ess"]), [round(e, 2) for e in x["environment"]]) for n, x in r["fits"].items()})
    print(o["A"]["ratio"], o["A"]["ratio_all_radii"], "NFW", o["A"]["simple_NFW"]["lnZ"] - o["A"]["official"]["fits"]["LCDM"]["lnZ"], {n: (x["lnZ"], x["chi2"]) for n, x in o["A"]["one_type_mu2D"].items()})
    print(json.dumps(o["B"]["check_table1"]))
    for g, dd in (("", o["B"]["samples"]), ("env01 ", o["B"]["env_0_1"]), ("env0 ", o["B"]["env_zero"]), ("50-300 ", o["B"]["50-300"])):
        for s, r in dd.items():
            print("B", g + s, r["order"], {k: round(x, 2) for k, x in r.items() if isinstance(x, float)}, {n: (round(x["chi2"], 1), x["n_points"], round(x["p_value"], 4), round(x["ess"]), round(x["environment"][0], 2)) for n, x in r["fits"].items()})


if __name__ == "__main__":
    if sys.argv[1:2] == ["convert"]:
        convert(*sys.argv[2:4])
        sys.exit()
    o, f = (mocks(), OUT_M) if sys.argv[1:] == ["mocks"] else (main(), OUT)
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(json.dumps(o, indent=1)) if f == OUT_M else show(o)
