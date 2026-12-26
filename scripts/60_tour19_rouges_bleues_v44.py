#!/usr/bin/env python3
"""Note V44, tour 19 : lentillage faible, galaxies rouges contre bleues à masse baryonique égale (section 38).

    python scripts/60_tour19_rouges_bleues_v44.py mocks     # témoins seulement (données non comparées aux modèles), environ 10 min
    python scripts/60_tour19_rouges_bleues_v44.py           # données et contrôles, environ 3 min
Sorties : results/tour19_temoins_v44.json et results/tour19_rouges_bleues_v44.json

Données : vitesses de Mistele et al. 2024, tranches 2 à 4, chargées et mises en covariance par le script 42 (tour 13).
L'amplitude b du terme à deux halos est intégrée analytiquement (uniforme entre 0 et 1,5, une par type). Les autres paramètres ont des
a priori gaussiens ; l'évidence est calculée par échantillonnage d'importance autour du maximum, recoupée par dynesty.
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
from scipy.optimize import brentq, minimize
from scipy.special import log_ndtr
from scipy.stats import chi2 as CHI2

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour19_rouges_bleues_v44.json")
OUT_M = os.path.join(BASE, "results", "tour19_temoins_v44.json")
_s = importlib.util.spec_from_file_location("kids42c", os.path.join(BASE, "scripts", "42_tour13_kids_v44.py"))
K = importlib.util.module_from_spec(_s)
_s.loader.exec_module(K)
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    LIT = yaml.safe_load(fh)
R19, MB16 = LIT["round19"], LIT["round19"]["mandelbaum2016"]
GD = LIT["mcgaugh_a0"] * K.KPC / 1e6 if "mcgaugh_a0" in LIT else LIT["round14"]["mcgaugh_a0"] * K.KPC / 1e6
TYPES, BINS = ("LTG", "ETG"), (2, 3, 4)
SM = R19["mass_mixing_dex"]
X9, W9 = hermegauss(9)
W9 = W9 / W9.sum()
H = K.H0 / 100
MU = lambda x: np.log1p(x) - x / (1 + x)  # noqa: E731


def r200c(m):
    return (3 * m / (800 * math.pi * K.RHOC)) ** (1 / 3)


def m200c_from_m200m(lm):
    """NFW conversion at z = 0 from 200 times the mean matter density to 200 times the critical one."""
    m = 10**lm
    r = (3 * m / (800 * math.pi * K.RHOC * MB16["omega_m"])) ** (1 / 3)
    return brentq(lambda x: float(K.m_nfw(r, x)) - m, lm - 1, lm)


def halo_centre(kind, lms):
    """log10 M200c (Msun), centre of the log-normal mix whose mean is the tabulated mean mass."""
    lm = float(np.interp(lms, MB16["log10_mstar"], MB16["red" if kind == "ETG" else "blue"])) - math.log10(H)
    return m200c_from_m200m(lm) - 0.5 * math.log(10) * SM**2


def halo_mass(r, lm, dc):
    """Enclosed mass of the mixed NFW stack; lm and dc have shape (n,), r (k,)."""
    out = 0.0
    for x, w in zip(SM * X9, W9):
        l1 = (lm + x)[:, None]
        m = 10**l1
        c = 10 ** (dc[:, None] + K.DM["a"] + K.DM["b"] * (l1 + math.log10(H) - 12))
        out = out + w * m * MU(r / r200c(m) * c) / MU(c)
    return out


def v2_rar(r, mb):
    gn = K.G * mb / r**2
    return gn / (-np.expm1(-np.sqrt(gn / GD))) * r


class Data:
    def __init__(self, lo=50.0, hi=800.0):
        self.c = []
        for t in TYPES:
            for b in K.load(t):
                if b["bin"] not in BINS:
                    continue
                R, y, P = K.cut(b, hi, rmin=lo)
                lms = K.mstar_from_mb(10 ** b["lmb"], "cold" if t == "LTG" else "hot")
                self.c.append({"type": t, "bin": b["bin"], "lmb": b["lmb"], "lms": lms, "R": R, "y": y, "P": P, "C": np.linalg.inv(P), "t2": K.v2_2halo(R)})
        self.n = sum(len(c["R"]) for c in self.c)

    def with_y(self, ys):
        d = object.__new__(Data)
        d.n, d.c = self.n, [dict(c, y=y) for c, y in zip(self.c, ys)]
        return d


class Model:
    """theta is in units of the prior widths: baryons blue, baryons red, common halo mass, 3 red-blue shifts, concentration."""

    def __init__(self, name, data, bmax=None, ratios=None, decline=1.0, bubble=False, conc=None, baryon=None):
        self.name, self.d, self.bmax = name, data, R19["two_halo_max"] if bmax is None else bmax
        self.decline, self.bubble = decline, bubble
        self.sb = R19["baryon_prior_dex"] if baryon is None else baryon
        self.sc = R19["concentration_prior_dex"] if conc is None else conc
        self.dim = 2 if name in ("MOND", "mu2D") else 7
        self.h = {(c["type"], c["bin"]): halo_centre(c["type"], c["lms"]) for c in data.c}
        if ratios is not None:
            for b, q in zip(BINS, ratios):
                m = 0.5 * (self.h["LTG", b] + self.h["ETG", b])
                self.h["LTG", b], self.h["ETG", b] = m - q / 2, m + q / 2

    def curves(self, u):
        u = np.atleast_2d(u)
        out = []
        for c in self.d.c:
            t, b, R = c["type"], c["bin"], c["R"]
            mb = 10 ** (c["lmb"] + self.sb * u[:, [0 if t == "LTG" else 1]])
            if self.name == "MOND":
                out.append(v2_rar(R, mb))
                continue
            if self.name == "mu2D":
                out.append(K.v2_mu2d(R, mb))
                continue
            blue_phase = self.name == "VCG" and t == "LTG"
            if not blue_phase or self.bubble:
                i = BINS.index(b)
                lm = self.h[t, b] + R19["common_mass_prior_dex"] * u[:, 2] + (0.5 if t == "ETG" else -0.5) * R19["red_blue_prior_dex"][i] * u[:, 3 + i]
                v = K.G * (mb + halo_mass(R, lm, self.sc * u[:, 6])) / R
            if blue_phase:
                w = K.v2_mu2d(R, mb)
                v = np.minimum(v, w) if self.bubble else w * K.fade(R, self.decline)
            out.append(v)
        return out

    def parts(self, u):
        """Per type: chi2(b) = C - 2 b B + b^2 A."""
        o = {t: [0.0, 0.0, 0.0] for t in TYPES}
        for c, v in zip(self.d.c, self.curves(u)):
            r = c["y"] - v
            Pr = r @ c["P"]
            p = o[c["type"]]
            p[0] += float(c["t2"] @ c["P"] @ c["t2"])
            p[1] = p[1] + Pr @ c["t2"]
            p[2] = p[2] + np.sum(Pr * r, 1)
        return o

    def loglike(self, u):
        s = 0.0
        for A, B, C in self.parts(u).values():
            if self.bmax == 0:
                s = s - 0.5 * C
                continue
            q, b0 = math.sqrt(A), B / A
            a, b = -b0 * q, (self.bmax - b0) * q
            f = a > 0
            hi, lo = np.where(f, -a, b), np.where(f, -b, a)
            lh, ll = log_ndtr(hi), log_ndtr(lo)
            s = s - 0.5 * (C - B * b0) + 0.5 * math.log(2 * math.pi / A) - math.log(self.bmax) + lh + np.log1p(-np.exp(np.minimum(ll - lh, -1e-300)))
        return s

    def logpost(self, u):
        u = np.atleast_2d(u)
        return self.loglike(u) - 0.5 * np.sum(u**2, 1) - 0.5 * self.dim * math.log(2 * math.pi)

    def fit(self, n=20000, seed=0):
        f = lambda u: -float(self.logpost(u)[0])  # noqa: E731
        best = min((minimize(f, x0, method="BFGS") for x0 in (np.zeros(self.dim), np.r_[0.5, 0.5, np.full(self.dim - 2, -0.5)])), key=lambda r: r.fun)
        u, e, k = best.x, 0.05, self.dim
        E = np.eye(k) * e
        Hs = np.array([[f(u + E[i] + E[j]) - f(u + E[i] - E[j]) - f(u - E[i] + E[j]) + f(u - E[i] - E[j]) for j in range(k)] for i in range(k)]) / (4 * e * e)
        w, Q = np.linalg.eigh(0.5 * (Hs + Hs.T))
        S = (Q / np.sqrt(np.clip(w, 0.5, None))) * 1.2
        rng, nu = np.random.default_rng(seed), 6
        z = rng.standard_normal((n, k)) / np.sqrt(rng.chisquare(nu, n) / nu)[:, None]
        x = u + z @ S.T
        lq = (math.lgamma((nu + k) / 2) - math.lgamma(nu / 2) - 0.5 * k * math.log(nu * math.pi) - 0.5 * (nu + k) * np.log1p(np.sum(z * z, 1) / nu)
              - math.log(abs(np.linalg.det(S))))
        lw = self.logpost(x) - lq
        m = lw.max()
        p = np.exp(lw - m)
        ess = p.sum() ** 2 / np.sum(p * p)
        p /= p.sum()
        mean = p @ x
        out = {"lnZ": float(m + np.log(np.mean(np.exp(lw - m)))), "lnZ_err": float(1 / math.sqrt(ess)), "ess": float(ess),
               "mean": mean.tolist(), "std": np.sqrt(p @ (x - mean) ** 2).tolist(), "mode": u.tolist()}
        chi, bb = 0.0, {}
        for t, (A, B, C) in self.parts(u).items():
            b = float(np.clip(B[0] / A, 0, self.bmax)) if self.bmax else 0.0
            bb[t] = b
            chi += float(C[0] - 2 * b * B[0] + b * b * A)
            out["chi2_" + t] = float(C[0] - 2 * b * B[0] + b * b * A)
        out.update(chi2=chi, n_points=self.d.n, chi2_per_n=chi / self.d.n, p_value=float(CHI2.sf(chi, self.d.n)), b_two_halo=bb)
        if self.dim == 7:
            out["c_ratio"] = [10 ** (self.sc * mean[6]), self.sc * out["std"][6]]
            out["log10_m200c"] = {f"{t}{b}": self.h[t, b] + R19["common_mass_prior_dex"] * mean[2]
                                  + (0.5 if t == "ETG" else -0.5) * R19["red_blue_prior_dex"][i] * mean[3 + i] for t in TYPES for i, b in enumerate(BINS)}
        out["baryon_shift_dex"] = [self.sb * mean[0], self.sb * mean[1]]
        return out


# --- model-free ratio -----------------------------------------------------------------------------------------------------

def ratio(curves, C, d, mass_corrected=False):
    """Weighted mean of ln(V_red / V_blue) over pairs and radii, and its change between R < 200 and R > 250 kpc."""
    R = d.c[0]["R"]
    q, cov = [], np.zeros((3 * len(R),) * 2)
    for i in range(3):
        lb, lr = curves[i], curves[3 + i]
        q.append(0.5 * np.log(lr / lb) - (0.25 * math.log(10) * (d.c[3 + i]["lmb"] - d.c[i]["lmb"]) if mass_corrected else 0))
        s = slice(i * len(R), (i + 1) * len(R))
        yb, yr = d.c[i]["y"], d.c[3 + i]["y"]
        cov[s, s] = C[i] / 4 / np.outer(yb, yb) + C[3 + i] / 4 / np.outer(yr, yr)
    q, w, rr = np.concatenate(q), 1 / np.diag(cov), np.tile(R, 3)

    def avg(m):
        a = np.where(m, w, 0)
        return a / a.sum()
    a0, a1 = avg(rr > 0), avg(rr > 250) - avg(rr < 200)
    pairs = [float(q[i * len(R):(i + 1) * len(R)] @ (w[i * len(R):(i + 1) * len(R)] / w[i * len(R):(i + 1) * len(R)].sum())) for i in range(3)]
    return {"mean_ratio": float(np.exp(a0 @ q)), "mean_ln_err": float(np.sqrt(a0 @ cov @ a0)), "radial_change_ln": float(a1 @ q),
            "radial_change_err": float(np.sqrt(a1 @ cov @ a1)), "ratio_by_pair": [float(np.exp(x)) for x in pairs]}


def predicted(d):
    """Predictions at the centre of the priors, one-halo and with b = 1 for both types."""
    C = [c["C"] for c in d.c]
    out = {}
    for n in ("LCDM", "VCG", "MOND"):
        v = [x[0] for x in Model(n, d).curves(np.zeros((1, 2 if n == "MOND" else 7)))]
        out[n] = {f"b={b}": {k: ratio([x + b * c["t2"] for x, c in zip(v, d.c)], C, d)[k] for k in ("mean_ratio", "radial_change_ln", "ratio_by_pair")} for b in (0, 1)}
    drop = {}
    for t in TYPES:
        for b in BINS:
            lm = np.array([halo_centre(t, next(c["lms"] for c in d.c if (c["type"], c["bin"]) == (t, b)))])
            v = np.sqrt(halo_mass(np.array([100.0, 800.0]), lm, np.zeros(1))[0] / np.array([100.0, 800.0]))
            drop[f"{t}{b}"] = float(v[1] / v[0] - 1)
    out["nfw_change_V_100_to_800"] = drop
    out["blue_V_mu2D_over_MOND"] = [float(np.sqrt(K.v2_mu2d(np.array([200.0]), 10 ** c["lmb"]) / v2_rar(np.array([200.0]), 10 ** c["lmb"]))[0]) for c in d.c[:3]]
    return out


# --- mocks ----------------------------------------------------------------------------------------------------------------

NAMES = ("LCDM", "VCG", "MOND")


def one_mock(a):
    truth, k = a
    d, rng = Data(), np.random.default_rng(1000 * NAMES.index(truth) + k)
    m = Model(truth, d)
    v = m.curves(rng.standard_normal((1, m.dim)))
    b = dict(zip(TYPES, rng.uniform(0, m.bmax, 2)))
    ys = [x[0] + b[c["type"]] * c["t2"] + rng.multivariate_normal(np.zeros(len(x[0])), c["C"]) for x, c in zip(v, d.c)]
    e = d.with_y(ys)
    f = {n: Model(n, e).fit(4000, seed=k) for n in NAMES}
    return truth, {n: f[n]["lnZ"] for n in NAMES}, {n: f[n]["chi2_per_n"] for n in NAMES}


def mocks(n=40):
    with mp.Pool(2) as p:
        r = p.map(one_mock, [(t, k) for t in NAMES for k in range(n)], chunksize=2)
    out = {"script": "scripts/60_tour19_rouges_bleues_v44.py mocks", "n_mocks_per_model": n, "predictions": predicted(Data()), "truth": {}}
    for t in NAMES:
        z = [x for x in r if x[0] == t]
        o = {"chi2_per_n_of_truth": [float(q) for q in np.percentile([x[2][t] for x in z], (5, 50, 95))]}
        for a in NAMES:
            if a != t:
                g = np.array([x[1][t] - x[1][a] for x in z])
                o["lead_over_" + a] = {"median": float(np.median(g)), "p16_p84": np.percentile(g, (16, 84)).tolist(), "fraction_above_3": float(np.mean(g > 3)), "fraction_below_-3": float(np.mean(g < -3))}
        o["fraction_first"] = float(np.mean([max(x[1], key=x[1].get) == t for x in z]))
        out["truth"][t] = o
        out["truth"][t]["lnZ_VCG_minus_LCDM"] = [x[1]["VCG"] - x[1]["LCDM"] for x in z]
        out["truth"][t]["lnZ_LCDM_minus_MOND"] = [x[1]["LCDM"] - x[1]["MOND"] for x in z]
    return out


# --- data -----------------------------------------------------------------------------------------------------------------

def compare(d, extra=(), **k):
    f = {n: Model(n, d, **k).fit() for n in NAMES}
    z = {n: f[n]["lnZ"] for n in NAMES}
    o = sorted(z, key=z.get, reverse=True)
    return {"fits": f, "order": o, "lead": z[o[0]] - z[o[1]], "VCG-LCDM": z["VCG"] - z["LCDM"], "VCG-MOND": z["VCG"] - z["MOND"], "LCDM-MOND": z["LCDM"] - z["MOND"]}


def nested(d):
    import dynesty
    from scipy.stats import norm
    out = {}
    for n in NAMES:
        m = Model(n, d)
        s = dynesty.NestedSampler(lambda u: float(m.loglike(u)[0]), lambda x: norm.ppf(np.clip(x, 1e-12, 1 - 1e-12)), m.dim, nlive=400, rstate=np.random.default_rng(3))
        s.run_nested(dlogz=0.05, print_progress=False)
        out[n] = {"lnZ": float(s.results.logz[-1]), "err": float(s.results.logzerr[-1])}
    return out


def main():
    d = Data()
    C = [c["C"] for c in d.c]
    y = [c["y"] for c in d.c]
    out = {"script": "scripts/60_tour19_rouges_bleues_v44.py", "n_points": d.n,
           "curves": [{"type": c["type"], "bin": c["bin"], "log10_mb": c["lmb"], "log10_mstar": c["lms"], "log10_m200c_prior": halo_centre(c["type"], c["lms"])} for c in d.c],
           "ratio": ratio(y, C, d), "ratio_mass_corrected": ratio(y, C, d, True)}
    out["official"] = compare(d)
    out["nested_check"] = nested(d)
    out["one_halo"] = compare(d, bmax=0)
    out["50-300"] = compare(Data(50, 300))
    out["50-1000"] = compare(Data(50, 1000))
    out["50-300_one_halo"] = compare(Data(50, 300), bmax=0)
    out["gemini_ratios"] = compare(d, ratios=R19["gemini_red_blue_dex"])
    out["fixed_concentration"] = compare(d, conc=1e-4)
    out["baryons_0.20_dex"] = compare(d, baryon=0.20)
    z = {n: out["official"]["fits"][n]["lnZ"] for n in NAMES}
    v = {"VCG_no_decline": Model("VCG", d, decline=0.0), "VCG_bubble_D3": Model("VCG", d, bubble=True), "mu2D_both_types": Model("mu2D", d)}
    out["variants"] = {n: dict(m.fit(), **{}) for n, m in v.items()}
    for n in v:
        out["variants"][n]["minus_VCG_LCDM_MOND"] = [out["variants"][n]["lnZ"] - z[a] for a in ("VCG", "LCDM", "MOND")]
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["mocks"]:
        o, f = mocks(), OUT_M
        print(json.dumps(o["predictions"], indent=1))
        for t, x in o["truth"].items():
            print(t, {k: v for k, v in x.items() if not k.startswith("lnZ")})
    else:
        o, f = main(), OUT
        print("ratio", o["ratio"], "\ncorr", o["ratio_mass_corrected"])
        for c in o["curves"]:
            print(c)
        for k in ("official", "one_halo", "50-300", "50-1000", "50-300_one_halo", "gemini_ratios", "fixed_concentration", "baryons_0.20_dex"):
            r = o[k]
            print(k, r["order"], "lead %.2f" % r["lead"], *("%s %+.2f" % (a, r[a]) for a in ("VCG-LCDM", "VCG-MOND", "LCDM-MOND")),
                  {n: (round(x["chi2"], 1), round(x["chi2_per_n"], 2), round(x["p_value"], 4), round(x["ess"])) for n, x in r["fits"].items()})
        print({n: x for n, x in o["official"]["fits"].items()})
        print(o["nested_check"])
        for n, x in o["variants"].items():
            print(n, "chi2 %.1f" % x["chi2"], x["minus_VCG_LCDM_MOND"])
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
