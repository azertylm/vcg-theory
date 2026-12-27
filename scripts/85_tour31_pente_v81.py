#!/usr/bin/env python3
"""Note V81, tour 31 : la pente du lentillage avec la masse, sur KiDS (verdict officiel) et sur DESI (à l'aveugle).

    python scripts/85_tour31_pente_v81.py convert datapoints.tar    # copie compacte de Shao et al. 2026, et table d'abondance des halos (colossus)
    python scripts/85_tour31_pente_v81.py checks                    # contrôles, sans aucun signal observé
    python scripts/85_tour31_pente_v81.py kids | desi               # environ 3 min chacun
Sorties : results/tour31_controles_v81.json, results/tour31_kids_v81.json, results/tour31_desi_v81.json

Erreur de masse par tranche marginalisée analytiquement (rang un par tranche) ; autres paramètres par échantillonnage d'importance. ln Z.
"""
import importlib.util
import json
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import brentq, least_squares, minimize
from scipy.special import gammaln
from scipy.stats import chi2 as CHI2
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = {k: os.path.join(BASE, "results", f"tour31_{k}_v81.json") for k in ("controles", "kids", "desi")}
FH = os.path.join(BASE, "data", "literature", "halo_abundance_tinker.npz")


def _load(name, file):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", file))
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


C65 = _load("co65d", "65_tour21_covariance_v44.py")
X66 = _load("ce66d", "66_tour22_champ_externe_v44.py")
S = C65.S
R, SP = S.LIT["round31"], S.LIT["round31"]["shmr_priors"]
M16 = S.LIT["round29"]["mandelbaum2016_blue"]
FD = os.path.join(BASE, R["desi"]["file"])
LN10 = math.log(10)
NAMES = ("LCDM", "VCG", "MOND")


# --- inputs ----------------------------------------------------------------------------------------------------------------------------

def convert(tar):
    """Copies the public numbers without printing any of them."""
    import tarfile
    from colossus.cosmology import cosmology
    from colossus.lss import bias, mass_function
    t, q = tarfile.open(tar), R["desi"]
    rd = lambda n: np.array([x.split() for x in t.extractfile(n).read().decode().splitlines()[1:] if x.strip()], float)  # noqa: E731
    e = q["mass_bins_h2"]
    f = rd("datapoints/Fig7_fsat.txt")
    o = {"profiles": np.array([rd(f"datapoints/Fig8_lgms={a:.1f}-{b:.1f}.txt") for a, b in zip(e[:-1], e[1:])])}
    o["fsat"] = np.array([f[(f[:, 0] >= a) & (f[:, 0] < b)][0] for a, b in zip(e[:-1], e[1:])])
    np.savez_compressed(FD, **o)
    cosmology.setCosmology("planck18")
    h, lm = cosmology.getCurrent().h, S.LMH
    a = {"log10_m200c": lm}
    for z in (0.1, 0.2):
        m = 10**lm * h
        a[f"dndlnm_{z}"] = mass_function.massFunction(m, z, mdef="200c", model="tinker08", q_out="dndlnM")
        a[f"bias_{z}"] = bias.haloBias(m, z, mdef="200c", model="tinker10")
    np.savez_compressed(FH, **a)


HA = dict(np.load(FH)) if os.path.exists(FH) else {}


def red_fraction(lms):
    """Share of red galaxies among the locally brightest galaxies of Mandelbaum et al. 2016, table 1."""
    e = M16["bin_edges"]
    x = np.r_[9.8, 0.5 * (np.array(e[1:]) + np.array(e[:-1])), 11.7]
    n, m = np.array(M16["n_red"], float), np.array(M16["n_blue"], float)
    return np.interp(lms, x, np.r_[R["red_fraction_below_10"], n / (n + m)])


def kids(lo, hi):
    d = C65.bins(lo, hi, (0, 1, 2, 3))
    c = [{"R": np.sqrt(S.G * 10 ** q["lmg"] / (q["g"] / S.ACC)), "lmb": q["lmg"], "lms": float(S.lms_of_mgal(q["lmg"])), "fsat": 0.0} for q in d["curves"]]
    return {"name": "kids", "curves": c, "y": d["y"], "C": d["C"], "z": 0.2, "env": R["kids"]["environment"]}


def desi(lo, hi, rho=0.0, column="central"):
    q, z = R["desi"], np.load(FD)
    c, y, e = [], [], []
    for i, p in enumerate(z["profiles"]):
        a = 1 + q["z_eff_over_zmax"] * q["z_max"][i]
        r, u = 1e3 * p[:, 0] / q["h"] / a, q["h"] * a * a
        m = (r >= lo) & (r <= hi)
        lms = float(z["fsat"][i, 0]) - 2 * math.log10(q["h"])
        c.append({"R": r[m], "lms": lms, "lmb": lms + math.log10(1 + float(S.f_cold(lms))), "fsat": float(z["fsat"][i, 1]) if column == "central" else 0.0})
        v, w = (p[:, 3], 0.5 * (p[:, 4] + p[:, 5])) if column == "central" else (p[:, 1], p[:, 2])
        y.append(u * v[m])
        e.append(u * w[m])
    n = [len(v) for v in y]
    C = np.zeros((sum(n),) * 2)
    for j, w in enumerate(e):
        k = sum(n[:j])
        g = np.arange(len(w))
        C[k:k + len(w), k:k + len(w)] = np.outer(w, w) * rho ** np.abs(g[:, None] - g[None])
    return {"name": "desi", "curves": c, "y": np.concatenate(y), "C": C, "z": 0.1, "env": q["environment"]}


# --- haloes ------------------------------------------------------------------------------------------------------------------------------

_T = {}


def halo_grid():
    if "h" not in _T:
        _T["h"] = S.halo_table(R["halo_truncation_tau"], 1.0)                    # log Delta Sigma on LMH x DCG x RT, concentration of Dutton and Maccio
    return _T["h"]


def mstar(lmh, a=0.0, b=0.0, rel="behroozi"):
    """Median log10 M* at halo mass lmh; a, b: shifts of the two slopes."""
    if rel == "moster":
        q = S.LIT["moster2013"]
        x = 10 ** (lmh - q["log10_M1"])
        return lmh + np.log10(2 * q["N"] / (x ** (-(q["beta"] + a)) + x ** (q["gamma"] - b)))
    q = R["behroozi2019_centrals"]
    x = lmh - q["log10_M1"]
    return q["log10_M1"] + q["eps"] - np.log10(10 ** (-(q["alpha"] + a) * x) + 10 ** (-(q["beta"] + b) * x)) + 10 ** q["log10_gamma"] * np.exp(-0.5 * (x / q["delta"]) ** 2)


class Fit:
    """Unit parameters: common mass, [log e], [hot gas], [halo norm, alpha, beta, concentration], environment, [calibration, central convention]."""

    def __init__(self, name, d, rel="behroozi", scatter=None, env=None):
        self.name, self.d, self.rel = name, d, rel
        self.s = SP["scatter_mstar_dex"] if scatter is None else scatter
        self.env = d["env"] if env is None else env
        self.p = ["mass"] + (["e"] if name != "LCDM" else []) + (["hot"] if name == "MOND" else []) + (["norm", "alpha", "beta", "conc"] if name != "MOND" else []) + ["env"]
        self.p += ["cal", "conv"] if d["name"] == "desi" else []
        self.P = np.linalg.inv(d["C"])
        self.logdet = float(np.linalg.slogdet(2 * math.pi * d["C"])[1])
        n = [len(c["R"]) for c in d["curves"]]
        self.sl = [slice(sum(n[:i]), sum(n[:i + 1])) for i in range(len(n))]
        self.hf = np.log(HA[f"dndlnm_{d['z']}"])
        self.bias = HA[f"bias_{d['z']}"]
        self.g = []
        for c in d["curves"]:
            lr = np.log(c["R"])
            j = np.clip(np.searchsorted(S.LRT, lr) - 1, 0, len(S.LRT) - 2)
            f = (lr - S.LRT[j]) / (S.LRT[j + 1] - S.LRT[j])
            H = halo_grid()
            self.g.append({"lr": lr, "h": H[:, :, j] * (1 - f) + H[:, :, j + 1] * f, "t2": S.two_halo(lr), "fr": float(red_fraction(c["lms"]))})
        one = {k: np.zeros(1) for k in ("norm", "alpha", "beta", "conc", "mass")}
        self.b0 = [float(self.halo(i, one, 0.0)[1][0]) for i in range(len(d["curves"]))]      # LCDM bias, used as is by MOND

    def values(self, u):
        u = np.atleast_2d(u)
        v = {k: u[:, i] for i, k in enumerate(self.p)}
        uni = lambda k, a, b: a + (b - a) * norm.cdf(v[k])  # noqa: E731
        o = {"mass": R["mass_errors_dex"]["common"] * v["mass"], "env": uni("env", *self.env)}
        if "e" in v:
            o["e"] = np.clip(R["log10_e"][0] + R["log10_e"][1] * v["e"], S.LE[0], S.LE[-1])
        if "hot" in v:
            o["hot"] = uni("hot", 0.0, R["hot_gas"]["max_dex_at_11"])
        if "norm" in v:
            o.update({"norm": SP["norm_dex"] * v["norm"], "alpha": SP["alpha"] * v["alpha"], "beta": SP["beta"] * v["beta"], "conc": SP["concentration_dex"] * v["conc"]})
        if "cal" in v:
            o["cal"], o["conv"] = 1 + R["desi"]["calibration"] * v["cal"], uni("conv", 0.0, 1.0)
        return o

    def halo(self, i, o, dm):
        """Mean Delta Sigma and bias over the haloes that host galaxies of this stellar mass."""
        lms = self.d["curves"][i]["lms"] + o["mass"] + dm
        x = S.LMH[None] - o["norm"][:, None]
        a = np.array([mstar(x[k], o["alpha"][k], o["beta"][k], self.rel) for k in range(len(lms))])
        w = self.hf[None] - 0.5 * ((lms[:, None] - a) / self.s) ** 2
        w = np.exp(w - w.max(1, keepdims=True))
        w /= w.sum(1, keepdims=True)
        t = np.clip((o["conc"] - S.DCG[0]) / (S.DCG[1] - S.DCG[0]), 0, len(S.DCG) - 1.000001)
        j = t.astype(int)
        f = (t - j)[:, None, None]
        H = self.g[i]["h"]
        T = np.exp((1 - f) * H[:, j].transpose(1, 0, 2) + f * H[:, j + 1].transpose(1, 0, 2))
        return np.einsum("nm,nmr->nr", w, T), w @ self.bias

    def law(self, i, t, o, dm):
        c, lr = self.d["curves"][i], self.g[i]["lr"]
        lm = c["lmb"] + o["mass"] + dm
        n = len(lm)
        return np.exp(X66.tables()[t](np.stack([np.repeat(o["e"][:, None], len(lr), 1), np.repeat(lm[:, None], len(lr), 1), np.broadcast_to(lr, (n, len(lr)))], -1)))

    def curve(self, i, o, dm=0.0):
        c, g = self.d["curves"][i], self.g[i]
        n, fr = len(o["mass"]), g["fr"]
        lb = c["lmb"] + o["mass"] + dm
        if self.name == "MOND":
            q = R["hot_gas"]
            up = o["hot"] * max(0.0, c["lms"] - q["zero_at"]) / (11 - q["zero_at"])
            y, b = (1 - fr) * self.law(i, "MOND", o, dm) + fr * self.law(i, "MOND", o, dm + up), np.full(n, self.b0[i])
        else:
            h, b = self.halo(i, o, dm)
            h = h + S.central(lb, np.broadcast_to(g["lr"], (n, len(g["lr"]))))
            y = h if self.name == "LCDM" else (1 - fr) * self.law(i, "mu2D", o, dm) + fr * h
        y = y + (o["env"] * b)[:, None] * g["t2"]
        if "cal" in o:
            y = y * (o["cal"] * (1 - c["fsat"] * (1 - o["conv"])))[:, None]
        return y

    def predict(self, u):
        """Model, and its change for one standard deviation of the mass error of each bin."""
        o = self.values(u)
        y = [self.curve(i, o) for i in range(len(self.sl))]
        s = R["mass_errors_dex"]["per_bin"]
        return np.concatenate(y, 1), [self.curve(i, o, s) - y[i] for i in range(len(self.sl))]

    def chi2(self, u):
        m, D = self.predict(u)
        r = self.d["y"][None] - m
        n, k, N = len(r), len(D), r.shape[1]
        Q = np.zeros((n, N, k))
        for i, s in enumerate(self.sl):
            Q[:, s, i] = D[i]
        PQ = np.einsum("ab,nbk->nak", self.P, Q)
        A = np.eye(k)[None] + np.einsum("nak,nal->nkl", Q, PQ)
        v = np.einsum("nak,na->nk", PQ, r)
        c = np.einsum("na,ab,nb->n", r, self.P, r) - np.einsum("nk,nk->n", v, np.linalg.solve(A, v[..., None])[..., 0])
        return c, np.linalg.slogdet(A)[1]

    def loglike(self, u, block=400):
        u = np.atleast_2d(u)
        out = []
        for i in range(0, len(u), block):
            c, l = self.chi2(u[i:i + block])
            out.append(-0.5 * (c + l + self.logdet))
        return np.concatenate(out)

    def logpost(self, u):
        u = np.atleast_2d(u)
        return self.loglike(u) - 0.5 * np.sum(u * u, 1) - 0.5 * u.shape[1] * math.log(2 * math.pi)

    def fit(self, n=12000, seed=31, starts=1500, polish=6):
        k, rng = len(self.p), np.random.default_rng(seed)
        U = rng.standard_normal((starts, k)) * 1.1
        U[0] = 0
        L = self.logpost(U)

        def fg(x):
            h = 1e-3
            q = self.logpost(np.vstack([x[None], x + h * np.eye(k), x - h * np.eye(k)]))
            return -q[0], -(q[1:k + 1] - q[k + 1:]) / (2 * h)
        best = min((minimize(fg, U[i], jac=True, method="L-BFGS-B", bounds=[(-6, 6)] * k) for i in np.argsort(-L)[:polish]), key=lambda r: r.fun)
        x, h = best.x, 0.05
        E = np.eye(k) * h
        pts = np.array([x + a * E[i] + b * E[j] for i in range(k) for j in range(k) for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1))])
        q = -self.logpost(pts).reshape(k, k, 4)
        H = (q[..., 0] - q[..., 1] - q[..., 2] + q[..., 3]) / (4 * h * h)
        w, V = np.linalg.eigh(0.5 * (H + H.T))
        cov = (V / np.clip(w, 0.5, None)) @ V.T * 1.3
        nu, Lc = 5, np.linalg.cholesky(cov)
        for _ in range(2):                                                  # second pass with the moments of the first one
            z = rng.standard_normal((n, k)) / np.sqrt(rng.chisquare(nu, n) / nu)[:, None]
            u = x + z @ Lc.T
            lq = gammaln((nu + k) / 2) - gammaln(nu / 2) - 0.5 * k * math.log(nu * math.pi) - np.log(np.diag(Lc)).sum() - 0.5 * (nu + k) * np.log1p(np.sum(z * z, 1) / nu)
            lw = self.logpost(u) - lq
            m = lw.max()
            p = np.exp(lw - m)
            ess = p.sum() ** 2 / np.sum(p * p)
            Z = m + math.log(p.mean())
            p /= p.sum()
            x = p @ u
            Lc = np.linalg.cholesky(1.2 * ((u - x).T * p) @ (u - x) + 1e-6 * np.eye(k))
        c = float(self.chi2(best.x)[0][0])
        N = len(self.d["y"])
        o = self.values(u)
        md = self.values(best.x)
        return {"lnZ": float(Z), "lnZ_err": float(math.sqrt(max(1 / ess - 1 / n, 0))), "ess": float(ess), "chi2": c, "n_points": N, "chi2_per_n": c / N, "p_value": float(CHI2.sf(c, N)),
                "mode": {a: float(v[0]) for a, v in md.items()}, "posterior": {a: [float(p @ v), float(math.sqrt(p @ (v - p @ v) ** 2))] for a, v in o.items()}, "u_mode": best.x.tolist()}


def nested(name, d, nlive=400, **k):
    import dynesty
    f = Fit(name, d, **k)
    s = dynesty.NestedSampler(lambda u: float(f.loglike(u)[0]), lambda x: norm.ppf(np.clip(x, 1e-12, 1 - 1e-12)), len(f.p), nlive=nlive, sample="rwalk", rstate=np.random.default_rng(6))
    s.run_nested(dlogz=0.1, print_progress=False)
    return {"lnZ": float(s.results.logz[-1]), "err": float(s.results.logzerr[-1])}


# --- verdict, slope and bend --------------------------------------------------------------------------------------------------------------

def compare(d, names=NAMES, **k):
    f = {n: Fit(n, d, **k).fit() for n in names}
    z = {n: x["lnZ"] for n, x in f.items()}
    o = sorted(names, key=lambda n: -z[n])
    r = {"fits": f, "order": o, "lead": z[o[0]] - z[o[1]], "LCDM_minus_MOND": z["LCDM"] - z["MOND"], "LCDM_minus_VCG": z["LCDM"] - z["VCG"], "VCG_minus_MOND": z["VCG"] - z["MOND"]}
    r["case"] = case(r)
    return r


def case(r):
    a, b = r["order"][:2]
    z = {n: x["lnZ"] for n, x in r["fits"].items()}
    if r["fits"][a]["chi2_per_n"] > 3:
        return "1"
    if r["lead"] >= 2:
        return {"LCDM": "3", "VCG": "4", "MOND": "5"}[a] + ("b" if r["lead"] >= 5 else "a")
    third = r["order"][2]
    if third == "MOND" and min(z[a], z[b]) - z["MOND"] >= 5:
        return "2a"
    if third == "LCDM" and min(z[a], z[b]) - z["LCDM"] >= 5:
        return "2b"
    return "2c"


def amplitude(d):
    """Signal at 150 kpc in each mass bin: power law (free index) between 50 and 300 kpc."""
    q, out, k = R["slope"], [], 0
    for c in d["curves"]:
        n = len(c["R"])
        m = np.flatnonzero((c["R"] >= q["fit_range_kpc"][0]) & (c["R"] <= q["fit_range_kpc"][1])) + k
        x = np.log(c["R"][m - k] / q["radius_kpc"])
        W = np.linalg.cholesky(np.linalg.inv(d["C"][np.ix_(m, m)])).T
        s = float(np.median(np.abs(d["y"][m])))
        r = min((least_squares(lambda p: W @ (d["y"][m] - s * p[0] * np.exp(p[1] * x)), (1.0, g), bounds=([-20, -2.5], [20, 0.5])) for g in (-0.5, -1.0, -1.5)), key=lambda v: v.cost)
        e = np.linalg.pinv(r.jac.T @ r.jac)
        out.append((c["lmb"], s * r.x[0], s * math.sqrt(e[0, 0])))
        k += n
    return np.array(out)


def slope_and_bend(a):
    """Single slope, then two slopes joined at 3e10 Msun, fitted on the signal itself (not on its logarithm). Mass errors are not included."""
    xk = math.log10(R["slope"]["knee"])
    x, y, e = a.T
    s = float(np.max(np.abs(y)))

    def go(f, p0):
        r = least_squares(lambda p: (y - s * 10 ** f(p)) / e, p0, bounds=([-4] * len(p0), [4] * len(p0)))
        return r.x, np.sqrt(np.diag(np.linalg.pinv(r.jac.T @ r.jac))), np.linalg.pinv(r.jac.T @ r.jac), 2 * r.cost
    p1, e1, _, c1 = go(lambda p: p[0] + p[1] * (x - xk), (-0.5, 0.6))
    p2, e2, V, c2 = go(lambda p: p[0] + np.where(x < xk, p[1], p[2]) * (x - xk), (-0.5, 0.5, 0.8))
    return {"slope": [float(p1[1]), float(e1[1])], "low": [float(p2[1]), float(e2[1])], "high": [float(p2[2]), float(e2[2])], "bend": [float(p2[2] - p2[1]), float(math.sqrt(V[1, 1] + V[2, 2] - 2 * V[1, 2]))], "chi2_one_slope": float(c1), "chi2_two_slopes": float(c2), "n": len(x)}


def theory():
    """Slope and bend at 150 kpc of MOND (e = 0.01) and of LCDM with the median relation (halo and baryons, no neighbours)."""
    q = R["slope"]
    lr = math.log(q["radius_kpc"])
    f = lambda t, m, e=-2.0: float(X66.tables()[t]([[e, math.log10(m), lr]])[0]) / LN10  # noqa: E731
    sl = lambda t, a, b, e=-2.0: (f(t, b, e) - f(t, a, e)) / math.log10(b / a)  # noqa: E731
    k = q["knee"]
    o = {n: {"slope": sl(t, *q["mond_slope_range"]), "bend": sl(t, k, q["high"]) - sl(t, q["low"], k)} for n, t in (("MOND", "MOND"), ("mu2D", "mu2D"))}
    o["MOND_by_field"] = {str(e): {"slope": sl("MOND", *q["mond_slope_range"], e), "bend": sl("MOND", k, q["high"], e) - sl("MOND", q["low"], k, e)} for e in (-3.0, -2.5, -2.0, -1.5, -1.0)}
    d = {"name": "theory", "z": 0.1, "env": [0.0, 1.0], "y": np.zeros(5), "C": np.eye(5), "curves": []}
    ms = (q["low"], q["mond_slope_range"][0], k, q["mond_slope_range"][1], q["high"])
    for m in ms:
        lms = float(S.lms_of_mgal(math.log10(m)))
        d["curves"].append({"R": np.array([q["radius_kpc"]]), "lms": lms, "lmb": math.log10(m), "fsat": 0.0})
    F = Fit("LCDM", d)
    u = np.zeros((1, len(F.p)))
    v = F.values(u)
    v["env"] = np.zeros(1)
    y = [math.log10(float(F.curve(i, v)[0, 0])) for i in range(5)]
    g = lambda i, j: (y[j] - y[i]) / math.log10(ms[j] / ms[i])  # noqa: E731
    o["LCDM"] = {"slope": g(1, 3), "bend": g(2, 4) - g(0, 2)}
    return o


# --- runs -----------------------------------------------------------------------------------------------------------------------------------------

def checks():
    o = {"theory": theory()}
    lo, hi = R["range_kpc"]
    K, D = kids(lo, hi), desi(lo, hi)
    o["n_points"] = {"kids": len(K["y"]), "desi": len(D["y"])}
    o["desi_bins"] = [{"lms": round(c["lms"], 3), "lmb": round(c["lmb"], 3), "red": round(float(red_fraction(c["lms"])), 3), "R": np.round(c["R"], 1).tolist()} for c in D["curves"]]
    D["y"] = np.zeros_like(D["y"])                                                  # observed DESI signals removed: the checks use synthetic ones only
    f = Fit("LCDM", D, scatter=0.01)
    v = {k: np.zeros(1) for k in ("norm", "alpha", "beta", "conc", "mass")}
    i = 6
    lh = brentq(lambda x: float(mstar(np.array([x]))[0]) - D["curves"][i]["lms"], 9, 16)
    one = np.array([np.interp(lh, S.LMH, f.g[i]["h"][:, int(np.argmin(np.abs(S.DCG)))][:, k]) for k in range(len(D["curves"][i]["R"]))])
    o["no_scatter_limit"] = (np.log(f.halo(i, v, 0.0)[0][0]) - one).tolist()
    o["mean_halo_mass_with_scatter"] = {}
    for j in (0, 6, 11):
        g = Fit("LCDM", D)
        lms = D["curves"][j]["lms"]
        w = np.exp(g.hf - 0.5 * ((lms - mstar(S.LMH)) / g.s) ** 2)
        o["mean_halo_mass_with_scatter"][str(round(lms, 2))] = [float(w @ S.LMH / w.sum()), brentq(lambda x: float(mstar(np.array([x]))[0]) - lms, 9, 16)]
    # the analytic marginalisation of the mass errors against the direct covariance
    F = Fit("MOND", K)
    u = np.random.default_rng(1).standard_normal((3, len(F.p)))
    m, Q = F.predict(u)
    c, l = F.chi2(u)
    e = []
    for k in range(3):
        V = K["C"].copy()
        for i_, s in enumerate(F.sl):
            V[s, s] += np.outer(Q[i_][k], Q[i_][k])
        r = K["y"] - m[k]
        e += [float(c[k] / (r @ np.linalg.solve(V, r)) - 1), float(l[k] + np.linalg.slogdet(K["C"])[1] - np.linalg.slogdet(V)[1])]
    o["marginalisation_error"] = e
    # synthetic data drawn from each model: which one wins?
    o["recovery"] = {}
    for lab, d in (("kids", K), ("desi", D)):
        for t in NAMES:
            G = Fit(t, d)
            rng = np.random.default_rng(5)
            y = G.predict(np.zeros((1, len(G.p))))[0][0]
            q = {**d, "y": y + np.linalg.cholesky(d["C"]) @ rng.standard_normal(len(y))}
            r = {n: Fit(n, q).fit(n=4000, polish=3)["lnZ"] for n in NAMES}
            o["recovery"][f"{lab}_{t}_true"] = {n: r[n] - r[t] for n in NAMES}
    return o


def run(lab):
    lo, hi = R["range_kpc"]
    get = {"kids": kids, "desi": desi}[lab]
    d = get(lo, hi)
    o = {"script": f"scripts/85_tour31_pente_v81.py {lab}", "official": compare(d)}
    a = amplitude(d)
    o["amplitude_at_150_kpc"] = a.tolist()
    o["slope"] = slope_and_bend(a)
    o["controls"] = {"50-300 kpc": compare(get(*R["control_range_kpc"])), "moster": compare(d, rel="moster")}
    if lab == "desi":
        o["controls"]["radial_correlation_0.3"] = compare(desi(lo, hi, rho=R["desi"]["radial_correlation_control"]))
    o["nested"] = {n: nested(n, d) for n in NAMES}
    return o


def show(o):
    def line(k, r):
        print(k, r["case"], r["order"], {q: round(r[q], 2) for q in ("lead", "LCDM_minus_MOND", "LCDM_minus_VCG")})
        for n, f in r["fits"].items():
            print("   ", n, round(f["lnZ"], 2), "ess", round(f["ess"]), "chi2/N", round(f["chi2_per_n"], 2), {a: (round(b[0], 3), round(b[1], 3)) for a, b in f["posterior"].items()})
    line("official", o["official"])
    for k, r in o["controls"].items():
        line(k, r)
    print({k: o[k] for k in ("slope", "nested")})
    print([[round(q, 3) for q in x] for x in o["amplitude_at_150_kpc"]])


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else ""
    if a == "convert":
        convert(sys.argv[2])
        sys.exit()
    if a == "checks":
        res, f = checks(), OUT["controles"]
        print(json.dumps(res, indent=1))
    elif a in ("kids", "desi"):
        res, f = run(a), OUT[a]
        show(res)
    else:
        sys.exit(__doc__)
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
