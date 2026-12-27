#!/usr/bin/env python3
"""Note V72, tour 22 : champ externe de MOND, ajustement commun de trois environnements (Li et al. 2026) (section 46).

    python scripts/66_tour22_champ_externe_v44.py convert LI_ZIP    # corrélations entre échantillons, depuis les rééchantillonnages publiés
    python scripts/66_tour22_champ_externe_v44.py mocks             # contrôles de la formule et témoins, avant la comparaison aux données
    python scripts/66_tour22_champ_externe_v44.py                   # ajustement commun et contrôles prévus
Sorties : results/tour22_temoins_v44.json et results/tour22_champ_externe_v44.json

Champ externe : moyenne angulaire exacte de QUMOND, <g_r> = 1/2 int nu(|y|) (y_N + y_e u) a0 du. Le terme d'environnement (deux halos) est
intégré analytiquement, avec l'ordre pauvre <= moyen <= dense. e est g_ext / 1,2e-10 m/s^2 pour tous les modèles (champ physique commun).
"""
import importlib.util
import json
import math
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.optimize import minimize
from scipy.special import log_ndtr, logsumexp, ndtr
from scipy.stats import chi2 as CHI2

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour22_champ_externe_v44.json")
OUT_M = os.path.join(BASE, "results", "tour22_temoins_v44.json")
FX = os.path.join(BASE, "data", "literature", "li2026_cross_correlation.npz")
_s = importlib.util.spec_from_file_location("pb63t22", os.path.join(BASE, "scripts", "63_tour21_profils_bruts_v44.py"))
S = importlib.util.module_from_spec(_s)
_s.loader.exec_module(S)
R22, R21, R19 = S.LIT["round22"], S.R21, S.R19
SAMPLES = tuple(R22["samples"])
NAMES = ("LCDM", "VCG", "MOND")
A0V = S.K.A0                              # a0 of mu_2D in (km/s)^2/kpc
ENV = tuple(R21["li2026"]["environment_range"])


def convert(lizip):
    """Cross-correlation of the three samples: the published combined profile is the inverse-covariance mean of three regions (checked here)."""
    import io
    import zipfile
    z, G = zipfile.ZipFile(lizip), ("ngc", "sgc", "desy3")
    J = {s: [np.load(io.BytesIO(z.read(f"wlrotation-data/lensing/regions/{g}/{s}.npz")), allow_pickle=False)["tangential_jk"] for g in G] for s in SAMPLES}
    cov = lambda a, b: (len(a) - 1) / len(a) * (a - a.mean(0)).T @ (b - b.mean(0))  # noqa: E731
    P = {s: [np.linalg.inv(cov(x, x)) for x in J[s]] for s in SAMPLES}
    T = {s: np.linalg.inv(sum(P[s])) for s in SAMPLES}
    ref = np.load(S.FB)
    for s in SAMPLES:
        assert np.allclose(T[s], ref[s + "_cov"], rtol=1e-6)
    m = (ref["low30"][:, 0] >= 0.05) & (ref["low30"][:, 0] <= 0.8)
    L = {s: np.linalg.cholesky(T[s][np.ix_(m, m)]) for s in SAMPLES}
    r, d = np.eye(3), np.zeros((3, 3, int(m.sum())))
    for i, a in enumerate(SAMPLES):
        for j, b in enumerate(SAMPLES):
            X = (T[a] @ sum(P[a][k] @ cov(J[a][k], J[b][k]) @ P[b][k] for k in range(3)) @ T[b])[np.ix_(m, m)]
            d[i, j] = np.diag(X) / np.sqrt(np.diag(T[a])[m] * np.diag(T[b])[m])
            if i != j:
                r[i, j] = np.trace(np.linalg.solve(L[a], X) @ np.linalg.inv(L[b]).T) / m.sum()
    np.savez_compressed(FX, whitened=0.5 * (r + r.T), same_bin=d)


# --- external field ---------------------------------------------------------------------------------------------------------

_T, _W = np.polynomial.legendre.leggauss(240)
_T, _W = 0.5 * (_T + 1), 0.5 * _W
_U, _WU = -1 + 2 * _T**2, 4 * _T * _W     # nodes clustered near u = -1, where |y| can vanish
_X = np.logspace(-6, 7, 6001)
_S = np.sqrt(2 * _X)
_YX = np.log10(-_X * (np.expm1(-_S) + _S * np.exp(-_S)))


def nu_mu2d(y):
    return 10 ** np.interp(np.log10(y), _YX, np.log10(_X)) / y


def y_ext(law, e):
    """Newtonian external field y_e (in a0 of the law) for a total field e, in units of 1.2e-10 m/s^2."""
    if law == "MOND":
        return 10 ** np.interp(np.log10(e), S._LGL, S._LY)
    x = e * S.GD / A0V
    s = np.sqrt(2 * x)
    return -x * (np.expm1(-s) + s * np.exp(-s))


NU = {"MOND": S.nu_rar, "mu2D": nu_mu2d}
AL = {"MOND": S.GD, "mu2D": A0V}


def g_exact(law, yn, e):
    """Angle-averaged radial field, in a0 of the law."""
    yn, ye = np.asarray(yn, float), y_ext(law, e)
    t = np.sqrt(yn[..., None] ** 2 + ye**2 + 2 * yn[..., None] * ye * _U)
    return 0.5 * np.sum(_WU * NU[law](t) * (yn[..., None] + ye * _U), -1)


def checks():
    o = {}
    for law in NU:
        e = 0.03
        ye = float(y_ext(law, e))
        nu, d = NU[law], 1e-4
        slope = float((np.log(nu(np.array([ye * (1 + d)]))) - np.log(nu(np.array([ye * (1 - d)]))))[0] / (2 * d))
        weak = float(g_exact(law, np.array([ye * 1e-3]), e)[0] / (ye * 1e-3 * nu(np.array([ye]))[0]))
        yy = np.array([1e-3, 1e-2, 1e-1])
        o[law] = {"weak_field_ratio": weak, "expected_1_plus_slope_over_3": 1 + slope / 3, "deep_limit_5_6": float(g_exact(law, np.array([1e-10]), 1e-4)[0] / (1e-10 * nu(np.array([float(y_ext(law, 1e-4))]))[0])),
                  "no_field_max_error": float(np.max(np.abs(g_exact(law, yy, 1e-7) / (yy * nu(yy)) - 1))),
                  "newton_ratio_y100": float(g_exact(law, np.array([100.0]), e)[0] / 100)}
    return o


_TB = {}


def tables():
    if _TB:
        return _TB
    ly = np.linspace(-9, 6, 1201)
    m = 10 ** S.LMB[:, None]
    for law in NU:
        yN = np.log10(S.G * m / S.RG**2 / AL[law])
        iso = 10**yN * NU[law](10**yN) * AL[law]
        T, D = [], []
        for le in S.LE:
            q = np.log(g_exact(law, 10**ly, 10**le) / 10**ly)
            g = np.exp(np.interp(yN, ly, q)) * 10**yN * AL[law]
            T.append(np.log((g * S.RG**2 / S.G) @ S.OP.T))
            if law == "mu2D":                                        # 18 % decline, frozen where the internal field falls below the external one
                r = np.array([S.RG[max(np.searchsorted(-row, -(10**le * S.GD)) - 1, 0)] for row in iso])
                f = np.array([S.K.fade(np.minimum(S.RG, x), 1.0) for x in r])
                D.append(np.log((g * f * S.RG**2 / S.G) @ S.OP.T))
        for k, A in ((law, T), (law + "_decline", D)):
            if A:
                _TB[k] = RegularGridInterpolator((S.LE, S.LMB, S.LRT), np.array(A), bounds_error=False, fill_value=None)
    return _TB


# --- joint model ------------------------------------------------------------------------------------------------------------------

def log_diff(a, b):
    """log(Phi(b) - Phi(a)) for a <= b, stable in both tails."""
    f = a > 0
    x, z = np.where(f, -a, b), np.where(f, -b, a)
    lh, ll = log_ndtr(x), log_ndtr(z)
    with np.errstate(divide="ignore"):
        return lh + np.log(-np.expm1(np.minimum(ll - lh, 0.0)))


def order_probability(c, s):
    x = np.linspace(min(c) - 8 * s, max(c) + 8 * s, 4001)
    w = np.exp(-0.5 * ((x - c[1]) / s) ** 2) / s / math.sqrt(2 * math.pi)
    return float(np.sum(w * ndtr((x - c[0]) / s) * ndtr(-(x - c[2]) / s)) * (x[1] - x[0]))


def data(lo=50.0, hi=800.0):
    return [S.data_b(s, lo, hi) for s in SAMPLES]


BG = np.linspace(0, 1, 201)


class Joint:
    """Unit-Gaussian parameters: M*, red fraction, blue baryons, red baryons, [halo mass, red-blue, concentration], [log e of the three samples],
    [assembly bias: mass, concentration]. Names: LCDM, LCDM_AB, VCG, MOND, MOND1D (1D form), MOND0 (no external field)."""

    def __init__(self, name, d, efe="efe_gemini", order_e=True, env=ENV, order_env=True, rho=None):
        self.name, self.d, self.env, self.order_env, self.rho = name, d, env, order_env, rho
        self.halo = name in ("LCDM", "LCDM_AB", "VCG")
        self.has_e = name in ("VCG", "MOND", "MOND1D")
        q = R22[efe]
        self.c, self.s, self.order_e = np.log10(q["centre"]), q["sigma_dex"], order_e
        self.ke = 4 + 3 * self.halo
        self.ka = self.ke + 3 * self.has_e
        self.kb = self.ka + 2 * (name == "LCDM_AB")
        self.dim = self.kb + (3 if rho is not None else 0)           # explicit environment amplitudes only with correlated samples
        self.lp = -math.log(order_probability(self.c, self.s)) if self.has_e and order_e else 0.0
        if rho is not None:
            L = [np.linalg.cholesky(np.linalg.inv(x["P"])) for x in d]
            k = len(d[0]["lr"])
            C = np.block([[(rho[i, j] if i != j else 1.0) * L[i] @ L[j].T for j in range(3)] for i in range(3)])
            self.P = np.linalg.inv(C)
            self.k = k

    def log_e(self, u):
        return self.c + self.s * u[:, self.ke:self.ke + 3]

    def curves(self, u):
        u = np.atleast_2d(u)
        n, d = len(u), self.d
        lms, f = S.uni(u[:, 0], *R21["li2026"]["log10_mstar_range"]), S.uni(u[:, 1], *R21["li2026"]["red_fraction_range"])[:, None]
        db, dr = R21["baryon_blue_dex"] * u[:, 2], S.uni(u[:, 3], *R21["baryon_red_range_dex"])
        lr = np.broadcast_to(d[0]["lr"], (n, len(d[0]["lr"])))
        mb, mr = lms + np.log10(1 + S.f_cold(lms)) + db, lms + dr
        le = self.log_e(u) if self.has_e else None

        def halo(kind, i):
            sg = 0.5 if kind == "red" else -0.5
            lm = S.m200(kind, lms) + R19["common_mass_prior_dex"] * u[:, 4] + sg * R19["red_blue_prior_dex"][0] * u[:, 5]
            dc = R19["concentration_prior_dex"] * u[:, 6]
            if self.name == "LCDM_AB":
                q = R22["assembly_bias_dense_minus_poor"]
                lm = lm + (i - 1) / 2 * (q["log10_m200"][0] + q["log10_m200"][1] * u[:, self.ka])
                dc = dc + (i - 1) / 2 * (q["log10_c200"][0] + q["log10_c200"][1] * u[:, self.ka + 1])
            star = lms + dr * 0.15 / 0.35 if kind == "red" else mb
            return S.ev(f"BMO_{kind}", lm, np.clip(dc, S.DCG[0], S.DCG[-1]), lr) + S.central(star, lr)

        def law(t, i, m):
            c = np.stack([np.broadcast_to(np.clip(le[:, i], S.LE[0], S.LE[-1])[:, None], lr.shape), np.broadcast_to(m[:, None], lr.shape), lr], -1)
            return np.exp((S.tab("MOND+EFE") if t == "1D" else tables()[t])(c))

        if self.name == "LCDM":
            m = (1 - f) * halo("blue", 1) + f * halo("red", 1)
            return [m] * 3
        if self.name == "LCDM_AB":
            return [(1 - f) * halo("blue", i) + f * halo("red", i) for i in range(3)]
        if self.name == "VCG":
            r = f * halo("red", 1)
            return [(1 - f) * law("mu2D_decline", i, mb) + r for i in range(3)]
        if self.name == "MOND0":
            return [(1 - f) * S.ev("MOND", mb, lr) + f * S.ev("MOND", mr, lr)] * 3
        t = "MOND" if self.name == "MOND" else "1D"
        return [(1 - f) * law(t, i, mb) + f * law(t, i, mr) for i in range(3)]

    def parts(self, u):
        o = []
        for x, m in zip(self.d, self.curves(u)):
            r, t = x["y"] - m, S.two_halo(x["lr"])
            tP = t @ x["P"]
            o.append((np.full(len(r), tP @ t), r @ tP, np.sum((r @ x["P"]) * r, 1)))
        return o

    def amplitudes(self, u):
        """Uniform density on -1 <= b_poor <= b_mid <= b_dense <= 3, from three unit Gaussians."""
        v, (lo, hi) = ndtr(u[:, self.kb:self.kb + 3]), self.env
        a = np.cbrt(v[:, 0])
        b = a * np.sqrt(v[:, 1])
        return lo + (hi - lo) * np.stack([b * v[:, 2], b, a], 1)

    def loglike(self, u):
        u = np.atleast_2d(u)
        lo, hi = self.env
        if self.rho is not None:
            b = self.amplitudes(u)
            r = np.concatenate([x["y"] - m - b[:, i:i + 1] * S.two_halo(x["lr"]) for i, (x, m) in enumerate(zip(self.d, self.curves(u)))], 1)
            return -0.5 * np.sum((r @ self.P) * r, 1)
        p = self.parts(u)
        if lo == hi:
            return sum(-0.5 * (C - 2 * lo * B + lo * lo * A) for A, B, C in p)
        q = [(np.sqrt(A), B / A, -0.5 * (C - B * B / A)) for A, B, C in p]
        base = sum(x[2] for x in q)
        h = [0.5 * math.log(2 * math.pi) - np.log(x[0]) for x in q]
        if not self.order_env:
            return base + sum(h[i] + log_diff((lo - q[i][1]) * q[i][0], (hi - q[i][1]) * q[i][0]) for i in range(3)) - 3 * math.log(hi - lo)
        s, m = q[1][0][:, None], q[1][1][:, None]                    # middle amplitude on a grid that follows its own Gaussian, clipped to the range
        a, z = np.clip(m - 7 / s, lo, hi - 1e-3), np.clip(m + 7 / s, lo + 1e-3, hi)
        g = a + (z - a) * BG
        w = np.full(len(BG), BG[1])
        w[[0, -1]] *= 0.5
        F = log_diff((lo - q[0][1][:, None]) * q[0][0][:, None], (g - q[0][1][:, None]) * q[0][0][:, None])
        H = log_diff((g - q[2][1][:, None]) * q[2][0][:, None], (hi - q[2][1][:, None]) * q[2][0][:, None])
        t = -0.5 * ((g - m) * s) ** 2 + F + H + np.log(w) + np.log(z - a)
        return base + h[0] + h[2] + logsumexp(t, 1) + math.log(6) - 3 * math.log(hi - lo)

    def ok(self, u):
        if not (self.has_e and self.order_e):
            return np.ones(len(u), bool)
        return np.all(np.diff(self.log_e(u), axis=1) >= 0, 1)

    def logpost(self, u, soft=False):
        u = np.atleast_2d(u)
        v = self.loglike(u) - 0.5 * np.sum(u**2, 1) - 0.5 * self.dim * math.log(2 * math.pi) + self.lp
        if soft:
            if self.has_e and self.order_e:
                v = v - 200 * np.sum(np.minimum(np.diff(self.log_e(u), axis=1), 0) ** 2, 1)
            return v - 1e3 * np.sum(np.maximum(np.abs(u) - 6, 0) ** 2, 1)
        return np.where(self.ok(u), v, -np.inf)

    def fit(self, n=20000, seed=0):
        k, h = self.dim, 1e-3
        E = np.eye(k)

        def fg(u):
            v = -self.logpost(np.vstack([u, u + h * E, u - h * E]), soft=True)
            return v[0], (v[1:k + 1] - v[k + 1:]) / (2 * h)
        starts = [np.zeros(k), np.r_[1.0, np.zeros(k - 1)], np.r_[-1.0, np.zeros(k - 1)], np.r_[0.5, 0.5, np.full(k - 2, -0.3)]]
        u = min((minimize(fg, x0, jac=True, method="L-BFGS-B", options={"maxiter": 400}) for x0 in starts), key=lambda r: r.fun).x
        e = 0.05
        Q = np.vstack([fg(u + e * E[i])[1] - fg(u - e * E[i])[1] for i in range(k)]) / (2 * e)
        w, V = np.linalg.eigh(0.5 * (Q + Q.T))
        L = (V / np.sqrt(np.clip(w, 0.6, None))) * 1.15
        rng, nu, mu = np.random.default_rng(seed), 6, u[None]
        for it in range(5):                                          # population Monte Carlo: mixture of t kernels on the previous sample, 20 % from the prior
            m0 = 6000 if it < 4 else n
            z = rng.standard_normal((m0, k)) / np.sqrt(rng.chisquare(nu, m0) / nu)[:, None]
            x = mu[rng.integers(len(mu), size=m0)] + z @ L.T
            q = rng.random(m0) < 0.2
            x[q] = rng.standard_normal((int(q.sum()), k))
            Li = np.linalg.inv(L).T
            X, Y = x @ Li, mu @ Li
            r2 = np.sum(X * X, 1)[:, None] + np.sum(Y * Y, 1)[None] - 2 * X @ Y.T
            lt = (logsumexp(-0.5 * (nu + k) * np.log1p(np.maximum(r2, 0) / nu), 1) - math.log(len(mu)) + math.lgamma((nu + k) / 2) - math.lgamma(nu / 2)
                  - 0.5 * k * math.log(nu * math.pi) - math.log(abs(np.linalg.det(L))))
            lq = np.logaddexp(math.log(0.8) + lt, math.log(0.2) - 0.5 * np.sum(x * x, 1) - 0.5 * k * math.log(2 * math.pi))
            lw = np.concatenate([self.logpost(c) for c in np.array_split(x, max(1, m0 // 4000))]) - lq
            m = lw.max()
            p = np.exp(lw - m)
            ess, mean_w = p.sum() ** 2 / np.sum(p * p), np.mean(p)
            p = p / p.sum()
            if it < 4:
                t = np.minimum(p, 20 / m0)                           # truncated weights, only to build the next proposal
                t = t / t.sum()
                mean = t @ x
                L = np.linalg.cholesky((x - mean).T @ ((x - mean) * t[:, None]) + 1e-6 * np.eye(k)) * 0.5
                mu = x[rng.choice(m0, 400, p=t)]
        chi, npt, env = self.chi2(u)
        o = {"lnZ": float(m + math.log(mean_w)), "lnZ_err": float(1 / math.sqrt(ess)), "ess": float(ess), "chi2": chi, "n_points": npt, "chi2_per_n": chi / npt,
             "p_value": float(CHI2.sf(chi, npt)), "chi2_samples": self.last, "environment": env, "mode": u.tolist()}
        c = {"log10_mstar": S.uni(x[:, 0], *R21["li2026"]["log10_mstar_range"]), "red_fraction": S.uni(x[:, 1], *R21["li2026"]["red_fraction_range"]),
             "baryon_red_dex": S.uni(x[:, 3], *R21["baryon_red_range_dex"])}
        if self.halo:
            c["halo_mass_shift_dex"], c["log10_c_ratio"] = R19["common_mass_prior_dex"] * x[:, 4], R19["concentration_prior_dex"] * x[:, 6]
        if self.has_e:
            le = self.log_e(x)
            c.update({f"log10_e_{s}": le[:, i] for i, s in enumerate(SAMPLES)})
            r, i = le[:, 2] - le[:, 0], np.argsort(le[:, 2] - le[:, 0])
            cw = np.cumsum(p[i])
            o["ratio_e_dense_poor"] = {a: float(10 ** r[i][min(np.searchsorted(cw, b), len(i) - 1)]) for a, b in (("median", 0.5), ("p10", 0.1), ("p90", 0.9))}
            o["probability_largest_e"] = {s: float(p @ (np.argmax(le, 1) == j)) for j, s in enumerate(SAMPLES)}
        o["posterior"] = {a: [float(p @ v), float(math.sqrt(max(p @ (v - p @ v) ** 2, 0)))] for a, v in c.items()}
        return o

    def chi2(self, u):
        """chi2 at u, environment amplitudes at their best value inside the allowed (ordered) range."""
        u = np.atleast_2d(u)
        lo, hi = self.env
        if self.rho is not None:
            b = self.amplitudes(u)[0]
            v = -2 * float(self.loglike(u)[0])
            self.last = None
            return v, 3 * self.k, b.tolist()
        p = [(float(A[0]), float(B[0]), float(C[0])) for A, B, C in self.parts(u)]
        b, w = [B / A for A, B, _ in p], [A for A, _, _ in p]
        if self.order_env:                                           # pooled adjacent violators
            g = [[b[i], w[i], 1] for i in range(3)]
            i = 0
            while i < len(g) - 1:
                if g[i][0] > g[i + 1][0]:
                    s = g[i][1] + g[i + 1][1]
                    g[i:i + 2] = [[(g[i][0] * g[i][1] + g[i + 1][0] * g[i + 1][1]) / s, s, g[i][2] + g[i + 1][2]]]
                    i = 0
                else:
                    i += 1
            b = [x for x, _, k in g for _ in range(k)]
        b = [min(max(x, lo), hi) for x in b]
        self.last = [C - 2 * x * B + x * x * A for x, (A, B, C) in zip(b, p)]
        return float(sum(self.last)), sum(len(x["lr"]) for x in self.d), b


def nested(name, d, **k):
    """Check of the evidence by nested sampling."""
    import dynesty
    from scipy.stats import norm
    m = Joint(name, d, **k)
    f = lambda u: float(m.loglike(u)[0]) + m.lp if m.ok(np.atleast_2d(u))[0] else -1e30  # noqa: E731
    s = dynesty.NestedSampler(f, lambda x: norm.ppf(np.clip(x, 1e-12, 1 - 1e-12)), m.dim, nlive=400, sample="rwalk", rstate=np.random.default_rng(6))
    s.run_nested(dlogz=0.1, print_progress=False)
    return {"lnZ": float(s.results.logz[-1]), "err": float(s.results.logzerr[-1])}


def compare(d, names=NAMES, n=20000, seed=0, **k):
    f = {x: Joint(x, d, **k).fit(n, seed) for x in names}
    z = {x: f[x]["lnZ"] for x in f}
    o = {"fits": f, "order": sorted((x for x in NAMES if x in z), key=lambda x: -z[x])}
    if set(NAMES) <= set(z):
        o.update({"lead": z[o["order"][0]] - z[o["order"][1]], "LCDM-MOND": z["LCDM"] - z["MOND"], "VCG-LCDM": z["VCG"] - z["LCDM"], "VCG-MOND": z["VCG"] - z["MOND"]})
    return o


def case_gemini(r):
    a, b = r["order"][:2]
    z = {k: v["lnZ"] for k, v in r["fits"].items()}
    if r["fits"][a]["chi2_per_n"] > 3:
        return "1"
    if r["lead"] < 2:
        return "2a" if {a, b} == {"LCDM", "VCG"} and min(z[a], z[b]) - z["MOND"] >= 5 else "2b"
    return {"LCDM": "3", "VCG": "4", "MOND": "5"}[a] + ("b" if r["lead"] >= 5 else "a")


def case_mine(o):
    r = o["official"]
    D = r["LCDM-MOND"]
    if r["fits"][r["order"][0]]["p_value"] < 1e-3 or any(o[k]["LCDM-MOND"] * D < 0 for k in ("efe_chae2021", "env_unordered")):
        return "A"
    c = "B" if D >= 5 else "D" if D <= -3 else "C"
    return c + ("+VCG" if min(r["VCG-LCDM"], r["VCG-MOND"]) >= 3 else "")


def one_mock(a):
    truth, k = a
    d = data()
    rng = np.random.default_rng(2200 + 100 * NAMES.index(truth) + k)
    m = Joint(truth, d)
    while True:
        u = rng.standard_normal((1, m.dim))
        if m.ok(u)[0]:
            break
    b = np.sort(rng.uniform(*ENV, 3))
    for i, c in enumerate(m.curves(u)):
        d[i]["y"] = c[0] + b[i] * S.two_halo(d[i]["lr"]) + rng.multivariate_normal(np.zeros(len(d[i]["lr"])), d[i]["C"])
    return truth, {n: Joint(n, d).fit(6000, seed=k)["lnZ"] for n in NAMES}


def mocks(n=40):
    out = {"script": "scripts/66_tour22_champ_externe_v44.py mocks", "n_mocks_per_model": n, "formula_checks": checks(),
           "order_probability": {k: order_probability(np.log10(R22[k]["centre"]), R22[k]["sigma_dex"]) for k in ("efe_gemini", "efe_chae2021")}, "truth": {}}
    tables()
    for t in ("BMO_red", "MOND"):
        S.tab(t)
    with mp.get_context("fork").Pool(2) as p:
        r = p.map(one_mock, [(t, k) for t in NAMES for k in range(n)], chunksize=2)
    for t in NAMES:
        z = [x[1] for x in r if x[0] == t]
        q = {}
        for a, b in (("LCDM", "MOND"), ("VCG", "LCDM"), ("VCG", "MOND")):
            g = np.array([x[a] - x[b] for x in z])
            q[f"{a}-{b}"] = {"median": float(np.median(g)), "p16_p84": np.percentile(g, (16, 84)).tolist(), "fraction_above_3": float(np.mean(g > 3)), "fraction_below_-3": float(np.mean(g < -3))}
        out["truth"][t] = q
    return out


def main():
    d = data()
    x = np.load(FX)
    out = {"script": "scripts/66_tour22_champ_externe_v44.py", "cross_correlation": {"whitened": x["whitened"].tolist(), "same_bin_mean": x["same_bin"].mean(2).tolist()}}
    out["official"] = compare(d, NAMES + ("LCDM_AB", "MOND1D", "MOND0"))
    r = out["official"]
    z = {k: v["lnZ"] for k, v in r["fits"].items()}
    r.update({"assembly_gain": z["LCDM_AB"] - z["LCDM"], "exact_minus_1D": z["MOND"] - z["MOND1D"], "LCDM-MOND0": z["LCDM"] - z["MOND0"]})
    out["efe_chae2021"] = compare(d, efe="efe_chae2021")
    out["env_unordered"] = compare(d, order_env=False)
    out["mond_wide_unordered"] = Joint("MOND", d, efe="efe_wide", order_e=False).fit()
    out["correlated_samples"] = compare(d, rho=x["whitened"], n=40000)
    out["50-300"] = compare(data(hi=300))
    out["case_gemini"], out["case_mine"] = case_gemini(r), case_mine(out)
    out["nested"] = {n: nested(n, d) for n in NAMES}
    return out


def show(o):
    for k, r in o.items():
        if isinstance(r, dict) and "fits" in r:
            print(k, r["order"], {a: round(b, 2) for a, b in r.items() if isinstance(b, float)})
            for n, f in r["fits"].items():
                print("   ", n, round(f["lnZ"], 2), "+-", round(f["lnZ_err"], 3), "chi2", round(f["chi2"], 1), f["n_points"], "p", round(f["p_value"], 4), [round(c, 1) for c in f["chi2_samples"] or []], "env", [round(b, 2) for b in f["environment"]],
                      {a: [round(q, 2) for q in b] for a, b in f["posterior"].items() if "log10_e" in a}, {a: round(b, 2) for a, b in f.get("ratio_e_dense_poor", {}).items()})
    w = o["mond_wide_unordered"]
    print("wide", w["lnZ"], w["chi2"], w["ratio_e_dense_poor"], w["probability_largest_e"], w["posterior"])
    print(o["case_gemini"], o["case_mine"], o["nested"], o["cross_correlation"])


if __name__ == "__main__":
    if sys.argv[1:2] == ["convert"]:
        convert(sys.argv[2])
        sys.exit()
    o, f = (mocks(), OUT_M) if sys.argv[1:] == ["mocks"] else (main(), OUT)
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(json.dumps(o, indent=1)) if f == OUT_M else show(o)
