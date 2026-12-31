#!/usr/bin/env python3
"""Note V102, tour 52, volet C : le lentillage faible de DES (an 6) et de KiDS-Legacy face à la fonction de Gemini.

    python scripts/151_tour52_lentillage_v102.py prepare   # une fois : extrait les données utiles des deux fichiers publics (astropy)
    python scripts/151_tour52_lentillage_v102.py checks    # environ 15 min : la chaîne redonne-t-elle les résultats publiés ?
    python scripts/151_tour52_lentillage_v102.py joint     # environ 20 min : ajustement commun, après les scripts 149 (rapport) et 151 (checks)
    python scripts/151_tour52_lentillage_v102.py controles # environ 10 min : après coup, petites échelles laissées tranquilles
Sorties : results/tour52_lentillage_controles_v102.json, tour52_lentillage_v102.json, tour52_lentillage_apres_coup_v102.json. Hors audit : CLASS (CLASS_KDBI), données du tour 11, données de lentillage (WL_DATA).

Données : bibliothèque CosmoSIS (joezuntz/cosmosis-standard-library, commit a51c641c), fichiers likelihood/des-y6/3x2pt et likelihood/KiDS-Legacy. Rien de son code n'est exécuté.
"""
import hashlib
import importlib.util
import json
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("CLASS_KDBI", "/home/claude/cosmo/py_gdm2")
import numpy as np
from scipy.interpolate import CubicSpline, RectBivariateSpline
from scipy.optimize import least_squares
from scipy.special import jv

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour52_{n}_v102.json")  # noqa: E731
SRC = os.environ.get("WL_SOURCE", "/home/claude/wl/csl/repo/likelihood")
DATA = os.environ.get("WL_DATA", "/home/claude/wl/wl_v102.npz")
AM = math.pi / 180 / 60
CL = 299792.458
C1RHO = 0.0134                                                       # C1 rho_crit, both papers


def _load(name, fn):
    if name in sys.modules:
        return sys.modules[name]
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


import yaml  # noqa: E402

P = yaml.safe_load(open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8"))["round52"]["lensing"]
OLD = lambda n: json.load(open(os.path.join(BASE, "results", n), encoding="utf-8"))  # noqa: E731


def prepare():
    """Only what the test needs, with the fingerprints of the files."""
    from astropy.io import fits
    d, sums = {}, {}
    sha = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()  # noqa: E731
    f = os.path.join(SRC, "des-y6/3x2pt/3x2pt_2025-07-28-20h_UNBLINDED_wmask_nob2.fits")
    sums[os.path.basename(f)] = sha(f)
    with fits.open(f) as h:
        for k in ("xip", "xim"):
            for c in ("BIN1", "BIN2", "ANGBIN", "VALUE", "ANG", "ANGLEMIN", "ANGLEMAX"):
                d[f"des_{k}_{c}"] = np.array(h[k].data[c], float)
        d["des_cov"] = np.array(h["COVMAT"].data[:520, :520], float)
        d["des_z"] = np.array(h["nz_source"].data["Z_MID"], float)
        d["des_nz"] = np.array([h["nz_source"].data[f"BIN{i}"] for i in range(1, 5)], float)
    u = os.path.join(SRC, "des-y6/3x2pt/U_source_v3d1.npz")
    sums[os.path.basename(u)] = sha(u)
    d["des_u"] = np.load(u)["U"][:7]
    d["des_mean"] = np.loadtxt(os.path.join(SRC, "des-y6/3x2pt/mean_multigauss.asc"))
    d["des_pcov"] = np.loadtxt(os.path.join(SRC, "des-y6/3x2pt/covmat_multigauss.asc"))
    cuts = []
    for line in open(os.path.join(SRC, "../examples/desy6/desy6-3x2pt-scale-cuts.ini"), encoding="utf-8"):
        if line.startswith("angle_range_xi"):
            a, b = line.split("=")
            _, _, t, i, j = a.strip().split("_")
            cuts.append((0 if t == "xip" else 1, int(i), int(j), *map(float, b.split())))
    d["des_cuts"] = np.array(cuts)
    f = os.path.join(SRC, "KiDS-Legacy/KiDS_Legacy_cosebis.fits")
    sums[os.path.basename(f)] = sha(f)
    with fits.open(f) as h:
        for c in ("BIN1", "BIN2", "ANGBIN", "VALUE"):
            d[f"kids_{c}"] = np.array(h["En"].data[c], float)
        d["kids_cov"] = np.array(h["COVMAT"].data, float)
        t = h["NZ_SOURCE"].data
        d["kids_z"], d["kids_nz"] = np.array(t["Z_MID"], float), np.array([t[f"BIN{i}"] for i in range(1, 7)], float)
        d["kids_sig"] = np.array([h["NZ_SOURCE"].header[f"SIG_E_{i}"] for i in range(1, 7)])
        d["kids_ngal"] = np.array([h["NZ_SOURCE"].header[f"NGAL_{i}"] for i in range(1, 7)])
    d["kids_dzcov"], d["kids_iacov"] = np.loadtxt(os.path.join(SRC, "KiDS-Legacy/Nz_covariance.txt")), np.loadtxt(os.path.join(SRC, "KiDS-Legacy/massdep_cov.txt"))
    np.savez(DATA, **d)
    return {"sha256": sums, "shapes": {k: list(np.shape(v)) for k, v in d.items()}}


# --- angular kernels -------------------------------------------------------------------------------------------------------------------------------------------

ELL = np.arange(2, 40001) + 0.5
NODES = np.geomspace(2.0, 41000.0, 90)
_B = CubicSpline(np.log(NODES), np.eye(len(NODES)))(np.log(ELL)) / ELL[:, None] ** 2   # C(ell) from l^2 C at the nodes


def xi_kernel(lo, hi, order):
    """Mean of xi over the ring between lo and hi (arcmin)."""
    x, w = np.polynomial.legendre.leggauss(16)
    out = []
    for a, b in zip(lo * AM, hi * AM):
        t = 0.5 * (b - a) * x + 0.5 * (a + b)
        q = w * t / np.sum(w * t)
        out.append((ELL / (2 * np.pi) * sum(u * jv(order, ELL * s) for u, s in zip(q, t))) @ _B)
    return np.array(out)


def cosebi_filters(nmax, t0, t1):
    """T_{+n} of the logarithmic COSEBIs (Schneider, Eifler and Krause 2010): polynomials in ln theta, orthogonal, with their two conditions."""
    zm = math.log(t1 / t0)
    x, w = np.polynomial.legendre.leggauss(400)
    z = 0.5 * zm * (x + 1)
    w = 0.5 * zm * w
    leg = np.array([np.polynomial.legendre.Legendre.basis(k, domain=[0, zm])(z) for k in range(nmax + 2)])
    out = []
    for n in range(1, nmax + 1):
        b = leg[: n + 2]
        rows = [b @ (w * np.exp(2 * z)), b @ (w * np.exp(4 * z))] + [b @ (w * np.exp(z) * t) for t in out]
        c = np.linalg.svd(np.array(rows))[2][-1]                     # the only polynomial of this degree that meets the conditions
        t = c @ b
        t = t / math.sqrt(np.sum(w * np.exp(z) * t * t) / (math.exp(zm) - 1))
        out.append(t * np.sign(t[-1]))
    return t0 * np.exp(z), w * t0 * np.exp(z), np.array(out)         # theta, d theta, T


def cosebi_kernel(nmax=6, t0=2.0, t1=300.0):
    th, dt, t = cosebi_filters(nmax, t0 * AM, t1 * AM)
    zf = np.linspace(0, math.log(t1 / t0), 4000)                     # finer angles for the largest multipoles
    tf = t0 * AM * np.exp(zf)
    p = np.array([np.polynomial.legendre.Legendre.fit(np.log(th / (t0 * AM)), q, nmax + 1, domain=[0, zf[-1]])(zf) for q in t])
    wt = np.gradient(zf) * tf * tf
    wt[[0, -1]] *= 0.5
    ln = np.unique(np.r_[np.arange(2, 200), np.geomspace(200, 40000, 1500).astype(int)]) + 0.5
    w = np.array([(p * wt) @ jv(0, q * tf) for q in ln]).T
    full = np.array([CubicSpline(ln, u)(ELL) for u in w])
    return (full * ELL / (2 * np.pi)) @ _B, (ln, w)


# --- theory ----------------------------------------------------------------------------------------------------------------------------------------------------

KP = np.geomspace(1e-4, 19.0, 240)                                   # 1 / Mpc
ZP = np.r_[np.linspace(0, 1.5, 31), np.linspace(1.6, 3.4, 13)]


def spectrum(p, logt):
    """Matter power (Mpc^3), non-linear with gas (HMCode 2020), and growth, on the grid of ZP and KP. p: omega_b, omega_c, h, ln A, n_s, tau."""
    T = _load("t140", "140_tour49_cmb_khronon_v99.py")
    c = T.run(p, out="mPk", **{"non_linear": "hmcode", "hmcode_version": "2020_baryonic_feedback", "log10T_heat_hmcode": float(logt), "P_k_max_1/Mpc": 20.0, "z_max_pk": 3.4})
    pk = c.get_pk_all(KP, ZP, nonlinear=True)
    d = np.sqrt(np.array(c.get_pk_all(np.array([0.05, 0.051]), ZP, nonlinear=False))[:, 0])
    d = d / d[0]
    ho = c.Hubble(0.0)
    r = {"lnp": np.log(pk), "growth": d, "s8": c.sigma8(), "om": c.Omega_m(), "h": p[2], "h0": ho}
    c.struct_cleanup()
    return r


class Survey:
    """n(z), kernels and data of one survey."""

    def __init__(self, name, wide=False):
        d = np.load(DATA)
        self.name = name
        if name == "des":
            self.z = np.r_[0.0, d["des_z"]] if d["des_z"][0] > 0 and d["des_nz"].shape[1] == d["des_u"].shape[2] else d["des_z"].copy()
            self.nz = d["des_nz"] if len(self.z) == d["des_nz"].shape[1] else np.c_[np.zeros(4), d["des_nz"]]
            self.u, self.nbin = d["des_u"], 4
            self.pm, self.pc = d["des_mean"], np.linalg.cholesky(d["des_pcov"])
            cuts = {(int(q[0]), int(q[1]), int(q[2])): q[3:] for q in d["des_cuts"]}
            keep, blocks = [], []
            for t, k in enumerate(("xip", "xim")):
                g = {c: d[f"des_{k}_{c}"] for c in ("BIN1", "BIN2", "ANGBIN", "VALUE", "ANG", "ANGLEMIN", "ANGLEMAX")}
                s = np.zeros(260, bool)
                for i in range(260):
                    a, b = cuts[(t, int(g["BIN1"][i]), int(g["BIN2"][i]))]
                    lo = max(a, P["wide"][k]) if wide else a
                    s[i] = lo < g["ANG"][i] < b
                keep.append(s)
                n = g["ANGBIN"] == g["ANGBIN"]
                e = [g["BIN1"][0], g["BIN2"][0]]
                f = (g["BIN1"] == e[0]) & (g["BIN2"] == e[1]) & n
                blocks.append((g, xi_kernel(g["ANGLEMIN"][f], g["ANGLEMAX"][f], 0 if t == 0 else 4)))
            self.keep, self.blocks = np.concatenate(keep), blocks
            self.data = np.r_[d["des_xip_VALUE"], d["des_xim_VALUE"]][self.keep]
            cov = d["des_cov"][np.ix_(self.keep, self.keep)]
            self.pairs = [(int(a) - 1, int(b) - 1) for a, b in zip(blocks[0][0]["BIN1"][::26], blocks[0][0]["BIN2"][::26])]
            self.n_nuis = 11 + 2                                     # m (4), n(z) modes (7), A1, eta1
        else:
            self.z, self.nz, self.nbin = d["kids_z"], d["kids_nz"], 6
            self.dz, self.ia = np.linalg.cholesky(d["kids_dzcov"]), np.linalg.cholesky(d["kids_iacov"])
            self.dz0 = np.array([2.5374, -2.44484, -1.37982, -0.494275, 1.40234, 6.26323])                 # published priors (KiDS-Legacy_priors.ini)
            self.ia0 = np.array([19.77069603580704893, 30.74866003109325874, 44.30836735636641777, -32.06136674281972887, 143.9212386242852517, -137.8196728635030013, -202.8513316870826202, 419.8363708097585913])
            self.fr = np.array([0.158, 0.198, 0.206, 0.258, 0.207, 0.026])
            self.k, self.raw = cosebi_kernel()
            self.data, cov = d["kids_VALUE"], d["kids_cov"]
            self.pairs = [(int(a) - 1, int(b) - 1) for a, b in zip(d["kids_BIN1"][::6], d["kids_BIN2"][::6])]
            self.sig, self.ngal, self.cov = d["kids_sig"], d["kids_ngal"], cov
            self.n_nuis = 6 + 8
        self.icov = np.linalg.inv(cov)
        self.w = np.linalg.cholesky(self.icov).T                     # residuals of unit variance

    def cl(self, s, nz, amp, ratio=None):
        """l^2 C(l) at the nodes for every pair. amp(z): alignment amplitude per bin, already with its sign and D(z)."""
        om, h = s["om"], s["h"]
        z = np.linspace(1e-3, min(self.z[-1], 3.4), 500)
        dz = z[1] - z[0]
        zz = np.linspace(0, z[-1], 6001)
        e = 1 / np.sqrt(om * (1 + zz) ** 3 + 8.4e-5 * (1 + zz) ** 4 + 1 - om - 8.4e-5)
        chi = np.interp(z, zz, np.r_[0, np.cumsum(0.5 * (e[1:] + e[:-1]) * np.diff(zz))]) * CL / (100 * h)
        ez = np.interp(z, zz, e)
        n = np.array([np.interp(z, self.z, q, left=0, right=0) for q in nz])
        n = n / np.sum(n, 1)[:, None] / dz
        g = np.array([[np.sum(q[i:] * (1 - chi[i] / chi[i:])) * dz for i in range(len(z))] for q in n])
        lens = 1.5 * om * (100 * h / CL) ** 2 * (1 + z) * chi * g    # per unit of chi
        dcdz = ez * CL / (100 * h)
        ali = amp(z) * n / dcdz                                      # n(chi) x alignment
        tot = lens + ali
        lnp = RectBivariateSpline(ZP, np.log(KP), s["lnp"], kx=3, ky=3)
        k = NODES[:, None] / chi[None, :]
        lk = np.log(k)
        pk = np.exp(lnp.ev(np.broadcast_to(z, k.shape), np.clip(lk, math.log(KP[0]), math.log(KP[-1]))))
        pk = np.where(k > KP[-1], pk * (k / KP[-1]) ** -2.6, np.where(k < KP[0], pk * k / KP[0], pk))
        if ratio is not None:
            pk = pk * ratio(np.broadcast_to(z, k.shape), k)
        wt = pk / chi**2 * dcdz * dz * NODES[:, None] ** 2
        return np.array([wt @ (tot[i] * tot[j]) for i, j in self.pairs])

    def model(self, s, q, ratio=None):
        """Data vector (kept points). q: nuisance parameters of unit prior width, except the alignment of DES."""
        dgr = lambda z: np.interp(z, ZP, s["growth"])  # noqa: E731
        if self.name == "des":
            p = self.pc @ q[:11] + self.pm
            nz = self.nz.copy()
            nz[:, 1:] += np.einsum("ijk,i->jk", self.u, p[4:])
            a = lambda z: -q[11] * C1RHO * s["om"] / dgr(z) * ((1 + z) / 1.3) ** q[12] * np.ones((4, 1))  # noqa: E731
            c = self.cl(s, nz, a, ratio)
            m = np.array([(1 + p[i]) * (1 + p[j]) for i, j in self.pairs])
            return np.concatenate([np.concatenate([ker @ (u * f) for u, f in zip(c, m)]) for _, ker in self.blocks])[self.keep]
        b, t = self.dz @ (q[:6] + self.dz0), self.ia @ (q[6:14] + self.ia0)
        nz = np.array([np.maximum(CubicSpline(self.z, u)(self.z - x), 0) * (self.z - x >= self.z[0]) for u, x in zip(self.nz, b)])
        co = t[0] * self.fr * 10 ** (t[1] * (t[2:] - 13.5))
        a = lambda z: -C1RHO * s["om"] / dgr(z) * co[:, None]  # noqa: E731
        return np.concatenate([self.k @ u for u in self.cl(s, nz, a, ratio)])

    def residuals(self, s, q, ratio=None):
        r = self.w @ (self.model(s, q, ratio) - self.data)
        if self.name == "des":                                       # flat prior on A1 (bounds), Gaussian of width 3 on eta1
            return np.r_[r, q[:11], q[12] / 3]
        return np.r_[r, q]


# --- checks ------------------------------------------------------------------------------------------------------------------------------------------------------

BOUNDS = {"des": ([0.019, 0.05, 0.58, 1.6, 0.93], [0.026, 0.25, 0.80, 3.95, 1.0]), "kids": ([0.019, 0.051, 0.64, 1.5, 0.84], [0.026, 0.255, 0.82, 4.5, 1.1])}
START = [0.02233, 0.1187, 0.685, 3.04, 0.967]


def fit_alone(name, logt=None):
    """Maximum of the posterior of one survey alone, cold dark matter, published priors."""
    sv = Survey(name)
    lo, hi = map(np.array, BOUNDS[name])
    free_t = logt is None
    n0 = 5 + free_t
    cache = {}

    def spec(v):
        key = tuple(np.round(v[:n0], 9))
        if key not in cache:
            if len(cache) > 40:
                cache.clear()
            cache[key] = spectrum([*v[:5], 0.054], v[5] if free_t else logt)
        return cache[key]

    x0 = np.r_[START, [7.8] if free_t else [], np.zeros(sv.n_nuis)]
    lb, ub = np.r_[lo, [7.3] if free_t else [], np.full(sv.n_nuis, -5.0)], np.r_[hi, [8.3] if free_t else [], np.full(sv.n_nuis, 5.0)]
    if name == "des":
        lb[n0 + 11], ub[n0 + 11], x0[n0 + 11] = -1, 3, 0.2
        lb[n0 : n0 + 11], ub[n0 : n0 + 11] = -3, 3
    st = np.r_[3e-4, 3e-3, 0.01, 0.04, 0.01, [0.05] if free_t else [], np.full(sv.n_nuis, 0.05)]

    def jac(v):
        f0, out = sv.residuals(spec(v), v[n0:]), []
        for i, h in enumerate(st):
            w = v.copy()
            w[i] += h if v[i] + h < ub[i] else -h
            out.append((sv.residuals(spec(w), w[n0:]) - f0) / (w[i] - v[i]))
        return np.array(out).T

    r = least_squares(lambda v: sv.residuals(spec(v), v[n0:]), x0, jac, bounds=(lb, ub), x_scale=st * 5, ftol=1e-5, xtol=1e-6, gtol=1e-6, max_nfev=25)
    s = spec(r.x)
    m = sv.w @ (sv.model(s, r.x[n0:]) - sv.data)
    # error of S8 at the maximum, from the curvature
    ds = []
    for i, h in enumerate(st[:n0]):
        w = r.x.copy()
        w[i] += h if r.x[i] + h < ub[i] else -h
        q = spec(w)
        ds.append((q["s8"] * math.sqrt(q["om"] / 0.3) - s["s8"] * math.sqrt(s["om"] / 0.3)) / (w[i] - r.x[i]))
    wide = np.r_[(hi - lo) / math.sqrt(12), [0.29] if free_t else [], np.full(sv.n_nuis, np.inf)]
    if name == "des":
        wide[n0 + 11] = 4 / math.sqrt(12)
    cov = np.linalg.inv(r.jac.T @ r.jac + np.diag(1 / wide**2))
    err = math.sqrt(np.array(ds) @ cov[:n0, :n0] @ np.array(ds))
    chi2, n = float(m @ m), len(sv.data)
    return {"chi2": chi2, "n": n, "penalty": float(r.fun @ r.fun - m @ m), "S8": s["s8"] * math.sqrt(s["om"] / 0.3), "S8_err": err, "sigma8": s["s8"], "omega_m": s["om"], "x": r.x.tolist(), "evaluations": r.nfev}


def check_noise():
    """Gaussian covariance of the COSEBIs (signal of cold matter plus shot noise) against the published one: tests the filters and their normalisation."""
    sv = Survey("kids")
    ln, w = sv.raw
    full = np.array([CubicSpline(ln, u)(ELL) for u in w])
    s = spectrum([*START, 0.054], 7.8)
    c = {q: _B @ u for q, u in zip(sv.pairs, sv.cl(s, sv.nz, lambda z: np.zeros((6, 1))))}
    area, out = 967.4 / (180 / math.pi) ** 2, {}
    ns = sv.sig**2 / (sv.ngal / AM**2)
    for k, (i, j) in enumerate(sv.pairs):
        t = (c[(i, i)] + ns[i]) * (c[(j, j)] + ns[j]) + (c[(i, j)] + (ns[i] if i == j else 0)) ** 2
        v = np.sum(ELL * full**2 * t, 1) / (2 * math.pi * area)
        out[f"{i + 1}{j + 1}"] = (v / np.diag(sv.cov)[6 * k : 6 * k + 6]).tolist()
    q = np.array(list(out.values()))
    return {"gaussian_over_published": out, "median": float(np.median(q)), "range": [float(q.min()), float(q.max())], "ok": bool(0.75 < np.median(q) < 1.15)}


def checks():
    r = {"noise": check_noise()}
    print(r["noise"], flush=True)
    r["kids"] = fit_alone("kids")
    k = P["kids"]
    r["kids"]["ok"] = bool(k["chi2_range"][0] < r["kids"]["chi2"] < k["chi2_range"][1] and abs(r["kids"]["S8"] - k["s8"]) < k["s8_tol"])
    print(r["kids"], flush=True)
    r["des"] = fit_alone("des", 7.7)
    k = P["des"]
    red = r["des"]["chi2"] / (r["des"]["n"] - 4)
    r["des"].update(reduced=red, ok=bool(abs(r["des"]["S8"] - k["s8"]) < k["s8_tol"] and k["reduced"][0] < red < k["reduced"][1]))
    print(r["des"], flush=True)
    r["ok"] = r["kids"]["ok"] and r["des"]["ok"]
    return r


# --- joint fit ---------------------------------------------------------------------------------------------------------------------------------------------------

class Ratio:
    """R(k, z) of the three-dimensional simulation: large box below k_join, small box above, constant beyond k_max ; equation 4.31 on the largest scales, 1 at z = 3 and before."""

    def __init__(self, name, beyond="constant", cut=None):
        d = OLD("tour52_rapport_v102.json")
        N = _load("t147", "147_tour51_simulation_v101.py")
        ks, tr = N.linear_transfer(N.functions()[name])
        big, small = d["256.0"][name], d["64.0"][name]
        self.lk = np.log(np.geomspace(1e-3, 30.0, 220))
        k = np.exp(self.lk)
        rows, zs = [], sorted(map(float, big))
        for z in zs:
            b, s = big[str(z)], small[str(z)]
            u = np.array([(q, r) for q, r in zip(b["k"], b["ratio"]) if q > 0 and 0.05 < q < P["k_join"]] + [(q, r) for q, r in zip(s["k"], s["ratio"]) if P["k_join"] <= q < P["k_max"]])
            # largest scales: the linear ratio of today, reduced in proportion where the box says so
            lin = np.interp(np.log(u[0, 0]), np.log(ks), tr**2)
            low = 1 - (1 - np.interp(self.lk, np.log(ks), tr**2)) * (1 - u[0, 1]) / max(1 - lin, 1e-6)
            y = np.where(k < u[0, 0], low, np.interp(self.lk, np.log(u[:, 0]), u[:, 1]))
            if beyond == "slope":
                sl = np.polyfit(np.log(u[-3:, 0]), np.log(u[-3:, 1]), 1)[0]
                y = np.where(k > u[-1, 0], u[-1, 1] * (k / u[-1, 0]) ** min(sl, 0), y)
            if cut:                                                  # control: nothing more happens below this scale
                y = np.where(k > cut, np.interp(math.log(cut), self.lk, y), y)
            rows.append(y)
        self.z = np.r_[zs, 3.0]
        self.t = np.log(np.maximum(np.r_[rows, [np.ones_like(k)]], 1e-3))
        self.f = RectBivariateSpline(self.z, self.lk, self.t, kx=1, ky=1)

    def __call__(self, z, k):
        return np.exp(self.f.ev(np.minimum(z, 3.0), np.clip(np.log(k), self.lk[0], self.lk[-1])))


def cmb_quadratic(name):
    """Planck PR4, its lensing and DESI DR2 around the best fit of one model: chi2 = c + |A (p - p0)|^2, calibrations refitted."""
    G = _load("t146", "146_tour51_fonctions_v101.py")
    L = G.cosmology()
    T, old = L.T, OLD("tour49_cmb_v99.json")["cold"]
    if name == "cold":
        p, m, c = np.array(old["p"]), None, old["chi2"]
    else:
        q = OLD("tour51_fond_v101.json")[name]
        p, m, c = np.array(q["p"]), L.write_table(tuple(q["p_form"]), "wl_" + name), old["chi2"] + q["delta_chi2_background"]
    s0, jac = T.spectra(p, m), T.slopes(old["p"], None)
    f = lambda y: T.chi2({x: s0[x] + sum(y[j] * jac[j][x] for j in range(6)) for x in s0}, 1 + 0.01 * y[6:])  # noqa: E731
    n, h = 9, np.r_[np.full(6, 0.5), np.full(3, 0.1)]
    e = np.eye(n) * h
    f0 = f(np.zeros(n))
    fp, fm = np.array([f(e[i]) for i in range(n)]), np.array([f(-e[i]) for i in range(n)])
    g, H = (fp - fm) / (2 * h), np.diag((fp + fm - 2 * f0) / h**2)
    for i in range(n):
        for j in range(i):
            H[i, j] = H[j, i] = (f(e[i] + e[j]) - fp[i] - fp[j] + f0) / (h[i] * h[j])
    S = H[:6, :6] - H[:6, 6:] @ np.linalg.solve(H[6:, 6:], H[6:, :6])                              # calibrations at their best
    gs = g[:6] - H[:6, 6:] @ np.linalg.solve(H[6:, 6:], g[6:])
    y0 = -np.linalg.solve(S, gs)
    A = np.linalg.cholesky(0.5 * S).T / np.array(T.STEP)
    return {"chi2": c, "p": p + y0 * np.array(T.STEP), "A": A, "shift": y0.tolist(), "err": np.sqrt(np.diag(np.linalg.inv(0.5 * S)) * 1.0) * np.array(T.STEP)}


class Emulator:
    """Non-linear spectrum around the best fit of cold dark matter: exact at the centre for five gas temperatures, linear in the parameters."""

    LT = (7.3, 7.55, 7.8, 8.05, 8.3)

    def __init__(self, p):
        self.p = np.array(p, float)
        self.c = [spectrum(self.p, t) for t in self.LT]
        self.h = np.array([1.5e-4, 1.2e-3, 5e-3, 0.02, 4e-3])
        self.j = []
        for i, h in enumerate(self.h):
            a, b = self.p.copy(), self.p.copy()
            a[i] += h
            b[i] -= h
            u, v = spectrum(a, 7.8), spectrum(b, 7.8)
            self.j.append({k: (u[k] - v[k]) / (2 * h) for k in ("lnp", "growth", "s8")})
        self.tab = CubicSpline(self.LT, np.array([q["lnp"] for q in self.c]), axis=0)

    def __call__(self, p, logt):
        d = np.asarray(p[:5]) - self.p[:5]
        r = {"lnp": self.tab(logt) + sum(x * q["lnp"] for x, q in zip(d, self.j)), "growth": self.c[2]["growth"] + sum(x * q["growth"] for x, q in zip(d, self.j)), "s8": self.c[2]["s8"] + sum(x * q["s8"] for x, q in zip(d, self.j)), "h": p[2]}
        r["om"] = self.c[2]["om"] + (p[0] + p[1]) / p[2] ** 2 - (self.p[0] + self.p[1]) / self.p[2] ** 2 + 6.45e-4 * (1 / p[2] ** 2 - 1 / self.p[2] ** 2)
        return r


def joint(em, quad, surveys, ratio=None, logt=None):
    """All data together. Returns the chi2 of each part at the maximum."""
    nn = [s.n_nuis for s in surveys]
    x0 = np.r_[quad["p"], 7.8 if logt is None else logt, np.zeros(sum(nn))]
    lb, ub = np.r_[quad["p"] - 6 * quad["err"], 7.3, np.full(sum(nn), -5.0)], np.r_[quad["p"] + 6 * quad["err"], 8.3, np.full(sum(nn), 5.0)]
    if logt is not None:
        lb[6], ub[6] = logt - 1e-6, logt + 1e-6
    st = np.r_[quad["err"] * 0.3, 0.05, np.full(sum(nn), 0.05)]
    at = 7
    for s in surveys:
        if s.name == "des":
            lb[at + 11], ub[at + 11], x0[at + 11] = -1, 3, 0.2
            lb[at : at + 11], ub[at : at + 11] = -3, 3
        at += s.n_nuis

    def split(v):
        out, i = [], 7
        for n in nn:
            out.append(v[i : i + n])
            i += n
        return out

    def fun(v):
        s = em(v[:6], v[6])
        return np.concatenate([quad["A"] @ (v[:6] - quad["p"]), *(q.residuals(s, u, ratio) for q, u in zip(surveys, split(v)))])
    best = None
    for t0 in ((7.5, 8.1) if logt is None else (logt,)):
        x1 = x0.copy()
        x1[6] = t0
        r = least_squares(fun, x1, bounds=(lb, ub), x_scale=st * 5, diff_step=None, ftol=1e-8, xtol=1e-9, gtol=1e-8, max_nfev=60)
        if best is None or r.cost < best.cost:
            best = r
    v, s = best.x, em(best.x[:6], best.x[6])
    out = {"cmb_bao": quad["chi2"] + float(np.sum((quad["A"] @ (v[:6] - quad["p"])) ** 2)), "log_t": float(v[6]), "p": v[:6].tolist(), "S8_cold_equivalent": float(s["s8"] * math.sqrt(s["om"] / 0.3))}
    for q, u in zip(surveys, split(v)):
        m = q.w @ (q.model(s, u, ratio) - q.data)
        a = q.residuals(s, u, ratio)
        out[q.name] = {"chi2": float(m @ m), "n": len(q.data), "priors": float(a @ a - m @ m), "nuisance": u.tolist()}
    out["total"] = quad["chi2"] + 2 * float(best.cost)
    return out


def main():
    cold = cmb_quadratic("cold")
    print("cold", cold["p"], cold["err"], cold["shift"], flush=True)
    em = Emulator(cold["p"])
    t = em(cold["p"] + np.r_[cold["err"][:5], 0], 7.9)
    x = spectrum(cold["p"] + np.r_[cold["err"][:5], 0], 7.9)
    out = {"emulator_error": float(np.max(np.abs(t["lnp"] - x["lnp"])[:, KP < 10])), "cmb": {"cold": cold["p"].tolist(), "err": cold["err"].tolist()}, "fits": {}}
    print("emulator", out["emulator_error"], flush=True)
    des, kids, wide = Survey("des"), Survey("kids"), Survey("des", wide=True)
    sets = {"both": [des, kids], "des": [des], "kids": [kids], "des_wide": [wide]}
    quads = {"cold": cold}
    for name in ("cold", "gemini_51"):
        quads.setdefault(name, None if name == "cold" else cmb_quadratic(name))
        ra = None if name == "cold" else Ratio(name)
        for k, sv in sets.items():
            out["fits"].setdefault(k, {})[name] = joint(em, quads[name], sv, ra)
            q = out["fits"][k][name]
            print(k, name, round(q["total"], 2), round(q["total"] - out["fits"][k]["cold"]["total"], 2), {z: round(q[z]["chi2"], 1) for z in ("des", "kids") if z in q}, round(q["cmb_bao"] - cold["chi2"], 2), round(q["log_t"], 2), flush=True)
    for k in sets:
        out["fits"][k]["delta"] = {n: out["fits"][k][n]["total"] - out["fits"][k]["cold"]["total"] for n in ("gemini_51",)}
    d = out["fits"]["both"]["delta"]["gemini_51"]
    out["official"] = {"delta": d, "verdict": "pass" if d < P["pass"] else "fail" if d > P["fail"] else "open"}
    return out


def controls():
    """After the fact: what if the small scales were left alone? And what if the ratio kept falling beyond the box?"""
    cold = cmb_quadratic("cold")
    em, q = Emulator(cold["p"]), cmb_quadratic("gemini_51")
    sv = [Survey("des"), Survey("kids")]
    base, out = OLD("tour52_lentillage_v102.json")["fits"]["both"]["cold"]["total"], {}
    for k, kw in {"cut_0.3": {"cut": 0.3}, "cut_0.1": {"cut": 0.1}, "slope": {"beyond": "slope"}}.items():
        r = joint(em, q, sv, Ratio("gemini_51", **kw))
        out[k] = {"delta": r["total"] - base, **{x: r[x]["chi2"] for x in ("des", "kids")}, "log_t": r["log_t"]}
        print(k, out[k], flush=True)
    return out


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "joint"
    if what == "prepare":
        print(json.dumps(prepare(), indent=1))
        sys.exit()
    r = {"checks": checks, "joint": main, "controles": controls}[what]()
    json.dump(json.loads(json.dumps(r, default=float)), open(RES({"checks": "lentillage_controles", "controles": "lentillage_apres_coup"}.get(what, "lentillage")), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(r, indent=1, default=float)[:3000])
