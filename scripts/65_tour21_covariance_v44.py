#!/usr/bin/env python3
"""Note V71, tour 21, complément (sections 44 et 45) : covariance publiée de Brouwer et al. 2021, et origine de l'avance de MOND au tour 19.

    python scripts/65_tour21_covariance_v44.py convert KIDS_RAR_DIR    # copie compacte dans data/literature/brouwer2021_cov.npz
    python scripts/65_tour21_covariance_v44.py                         # environ 5 min
Sortie : results/tour21_covariance_v44.json

Mêmes modèles et a priori que le script 63. Les amplitudes du terme à deux halos (une par type, ou une commune aux tranches de masse) sont
intégrées sur [0 ; 1] : la première analytiquement, la seconde par quadrature de Gauss-Legendre, car la covariance les couple.
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np
from scipy.special import log_ndtr
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour21_covariance_v44.json")
FC = os.path.join(BASE, "data", "literature", "brouwer2021_cov.npz")


def _load(name):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", "63_tour21_profils_bruts_v44.py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


S = _load("pb63ds")                       # Delta Sigma
V = _load("pb63v2")                       # same models read as V^2 (km/s)^2, for the deprojected velocities of Mistele et al.
V.OP = np.array([np.interp(math.log(x), V.LG, e) for x in V.RT for e in np.eye(len(V.LG))]).reshape(len(V.RT), -1) * (V.G / V.RT)[:, None]
V.T2H = V.K.v2_2halo(V.RT)
V.central = lambda lmb, lr: V.G * 10 ** lmb[:, None] / np.exp(lr)
R21B = S.LIT["round21b"]
RED = tuple(S.R21["baryon_red_range_dex"])
GLX, GLW = np.polynomial.legendre.leggauss(48)
GLX, GLW = 0.5 * (GLX + 1), 0.5 * GLW


def convert(d):
    o = {}
    for key, name, bins in (("color", "Colorbin", "_"), ("sersic", "Sersicbin", "_"), ("mass", "Massbin", "-")):
        nb, fig = (4, "Fig-9") if key == "mass" else (2, "Fig-8")
        p = [np.loadtxt(os.path.join(d, f"{fig}_RAR-KiDS-isolated_{name}{bins}{i}.txt"), comments="#") for i in range(1, nb + 1)]
        o[key] = np.array([np.column_stack([q[:, 0], q[:, 1] / q[:, 4], q[:, 3] / q[:, 4]]) for q in p])
        c = np.loadtxt(os.path.join(d, f"{fig}_RAR-KiDS-isolated_{name}s_covmatrix.txt"), comments="#")
        n = p[0].shape[0]
        assert np.all(np.diff(c[::nb * n * n, 0]) > 0) and np.allclose(c[:n, 3], p[0][:, 0], rtol=2e-3)
        C = (c[:, 4] / c[:, 6]).reshape(nb, nb, n, n).transpose(0, 2, 1, 3).reshape(nb * n, nb * n)
        assert np.allclose(C, C.T, rtol=1e-6) and np.allclose(np.sqrt(np.diag(C)), o[key][:, :, 2].ravel(), rtol=0.02)
        o[key + "_cov"] = 0.5 * (C + C.T)
    np.savez_compressed(FC, **o)


# --- joint model ----------------------------------------------------------------------------------------------------------------

class Joint(S.Model):
    """One data vector with a full covariance. mode 'types': blue and red curves apart, one environment amplitude each;
    mode 'bins': mass bins of all types, common red fraction and environment amplitude."""

    def __init__(self, name, data, halo="BMO", red=None):
        self.name, self.d, self.halo, self.env = name, data, halo, (0.0, 0.0)
        self.red = RED if red is None else red
        self.k0 = 3 if data["mode"] == "types" else 4
        self.dim = self.k0 + {"LCDM": 3, "VCG": 3, "MOND+EFE": 1}.get(name, 0)
        self.m = data["space"]

    def predict(self, u):
        u, d, m = np.atleast_2d(u), self.d, self.m
        n, s = len(u), m.R21["brouwer2021_types"]["log10_mgal"][1]
        db, dr = m.R21["baryon_blue_dex"] * u[:, 1], m.uni(u[:, 2], *self.red)
        out, tmp = [], []
        for c in d["curves"]:
            lm = np.full(n, c["lmg"]) + (s * u[:, 0] if c["free_mass"] else 0.0)
            lr = 0.5 * np.log(m.G * 10 ** lm[:, None] / (c["g"][None] / m.ACC)) if "g" in c else np.broadcast_to(np.log(c["R"]), (n, len(c["R"])))

            def curve(kind):
                shift = c.get("red_offset", 0.0) if kind == "red" else 0.0
                lg = lm + shift
                lms = m.lms_of_mgal(lg) + (0.0 if c["free_mass"] else s * u[:, 0])          # same freedom on the halo mass scale everywhere
                return m.Model.typed(self, kind, u, lms, lg, db, dr, lr)
            if d["mode"] == "types":
                out.append(curve(c["type"]))
            else:
                f = m.uni(u[:, 3], *R21B["red_fraction_range"])[:, None]
                out.append((1 - f) * curve("blue") + f * curve("red"))
            tmp.append(m.two_halo(lr))
        T = []
        for e in sorted({c["env"] for c in d["curves"]}):
            T.append(np.concatenate([t if c["env"] == e else np.zeros_like(t) for t, c in zip(tmp, d["curves"])], 1))
        return np.concatenate(out, 1), T

    def forms(self, u):
        y, P = self.d["y"], self.d["P"]
        mo, T = self.predict(u)
        r = y - mo
        rP = r @ P
        A = [[np.sum((a @ P) * b, 1) for b in T] for a in T]
        return A, [np.sum(rP * t, 1) for t in T], np.sum(rP * r, 1)

    @staticmethod
    def _one(A, B):
        """log of the integral over b in [0, 1] of exp(b B - b^2 A / 2)."""
        q, b0 = np.sqrt(A), B / A
        a, b = -b0 * q, (1 - b0) * q
        f = a > 0
        x, z = np.where(f, -a, b), np.where(f, -b, a)
        lh, ll = log_ndtr(x), log_ndtr(z)
        return 0.5 * B * b0 + 0.5 * np.log(2 * math.pi / A) + lh + np.log1p(-np.exp(np.minimum(ll - lh, -1e-300)))

    def loglike(self, u):
        A, B, C = self.forms(u)
        if len(B) == 1:
            return -0.5 * C + self._one(A[0][0], B[0])
        x = GLX[:, None]
        w = -0.5 * (C - 2 * x * B[1] + x * x * A[1][1]) + self._one(np.broadcast_to(A[0][0], (len(GLX), len(C))), B[0] - x * A[0][1]) + np.log(GLW)[:, None]
        m = w.max(0)
        return m + np.log(np.sum(np.exp(w - m), 0))

    def best_env(self, u):
        A, B, C = self.forms(u)
        b = np.full(len(B), 0.5)
        for _ in range(200):
            for i in range(len(b)):
                b[i] = np.clip((B[i][0] - sum(A[i][j][0] * b[j] for j in range(len(b)) if j != i)) / A[i][i][0], 0, 1)
        return b, float(C[0] - 2 * sum(b[i] * B[i][0] for i in range(len(b))) + sum(b[i] * b[j] * A[i][j][0] for i in range(len(b)) for j in range(len(b))))

    def parts(self, u):
        return [(np.ones(1), np.zeros(1), np.array([self.best_env(u)[1]]))]

    def blocks(self, u):
        return [(self.d["y"],)]

    def fit(self, n=20000, seed=0):
        o = super().fit(n, seed)
        o["environment"] = self.best_env(np.array(o["mode"]))[0].tolist()
        if self.d["mode"] == "bins":
            o["posterior"].pop("log10_mstar", None)
            o["posterior"].pop("red_fraction", None)
            o["posterior"].pop("baryon_red_dex", None)
        return o


# --- data sets --------------------------------------------------------------------------------------------------------------------

def types(split="color", lo=50.0, hi=800.0):
    z = np.load(FC)
    d, C = z[split], z[split + "_cov"]
    keep, curves = [], []
    for i, kind in enumerate(("blue", "red")):
        g = d[i, :, 0]
        m = (g <= S.g_of_r(lo) * 1.0001) & (g >= S.g_of_r(hi) * 0.9999)
        keep += list(np.flatnonzero(m) + i * d.shape[1])
        curves.append({"type": kind, "g": g[m], "lmg": S.R21["brouwer2021_types"]["log10_mgal"][0], "free_mass": True, "env": i})
    y = d[:, :, 1].ravel()[keep]
    C = C[np.ix_(keep, keep)]
    return {"mode": "types", "volet": "A", "space": S, "curves": curves, "y": y, "C": C, "P": np.linalg.inv(C)}


def bins(lo=50.0, hi=800.0, use=(1, 2, 3)):
    z = np.load(FC)
    d, C = z["mass"], z["mass_cov"]
    keep, curves = [], []
    for i in use:
        lm = R21B["log10_mgal_massbins"][i]
        g = d[i, :, 0]
        R = np.sqrt(S.G * 10**lm / (g / S.ACC))
        m = (R >= lo) & (R <= hi)
        keep += list(np.flatnonzero(m) + i * d.shape[1])
        curves.append({"g": g[m], "lmg": lm, "free_mass": False, "env": 0})
    y = d[:, :, 1].ravel()[keep]
    C = C[np.ix_(keep, keep)]
    return {"mode": "bins", "volet": "B", "space": S, "curves": curves, "y": y, "C": C, "P": np.linalg.inv(C)}


def mistele(split, lo=50.0, hi=800.0):
    """V^2 of Mistele et al., bins 2 to 4, covariance of round 13. Their red masses are 0.35 dex above the calibration of Brouwer et al."""
    curves, y, P = [], [], []
    for i, s in enumerate(("LTG", "ETG") if split == "types" else ("All",)):
        for b in S.K.load(s):
            if b["bin"] == 1:
                continue
            R, v, p = S.K.cut(b, hi, rmin=lo)
            off = 0.0 if s == "LTG" else -RED[1]
            if split == "types":
                curves.append({"type": "blue" if s == "LTG" else "red", "R": R, "lmg": b["lmb"] + off, "free_mass": False, "env": i})
            else:
                curves.append({"R": R, "lmg": b["lmb"], "red_offset": off, "free_mass": False, "env": 0})
            y.append(v)
            P.append(p)
    n = [len(v) for v in y]
    Q = np.zeros((sum(n),) * 2)
    for j, p in enumerate(P):
        a = sum(n[:j])
        Q[a:a + n[j], a:a + n[j]] = p
    return {"mode": "types" if split == "types" else "bins", "volet": "A" if split == "types" else "B", "space": V, "curves": curves, "y": np.concatenate(y), "P": Q}


def deprojected(split, lo=50.0, hi=800.0):
    """Added after the results were seen: the raw profiles of Brouwer et al. deprojected as Mistele et al. do (V^2 at R uses every point
    beyond R, up to 2.6 Mpc), with the published covariance propagated exactly."""
    z = np.load(FC)
    key, use, mass = ("mass", (1, 2, 3), R21B["log10_mgal_massbins"]) if split == "all" else ("color", (0, 1), [S.R21["brouwer2021_types"]["log10_mgal"][0]] * 2)
    d, C = z[key], z[key + "_cov"]
    n = d.shape[1]
    J, y, curves, keep = np.zeros((len(use) * n, len(d) * n)), [], [], []
    for k, i in enumerate(use):
        R = np.sqrt(S.G * 10 ** mass[i] / (d[i, :, 0] / S.ACC))
        o = np.argsort(R)
        D = np.zeros((n, n))
        D[:, o] = 4e6 * S.G * R[o][:, None] * S.K.deprojection(R[o])
        J[k * n:(k + 1) * n, i * n:(i + 1) * n] = D
        v = D @ d[i, :, 1]
        m = np.flatnonzero((R[o] >= lo) & (R[o] <= hi))
        keep += list(m + k * n)
        y.append(v[m])
        c = {"R": R[o][m], "lmg": mass[i], "free_mass": False, "env": 0 if split == "all" else k}
        curves.append(c if split == "all" else dict(c, type=("blue", "red")[k]))
    W = (J @ C @ J.T)[np.ix_(keep, keep)]
    return {"mode": "bins" if split == "all" else "types", "volet": "B" if split == "all" else "A", "space": V, "curves": curves, "y": np.concatenate(y), "P": np.linalg.inv(W)}


def moster_below(f):
    """Halo masses below the first row of Mandelbaum et al. (log M* = 10.28) follow the slope of Moster et al. 2013 instead of a flat extrapolation."""
    x = np.linspace(8.5, 10.28, 60)
    y = np.array([S.K.log_m200(q) for q in x])
    return lambda kind, lms: np.where(lms < 10.28, f(kind, np.full_like(lms, 10.28)) + np.interp(lms, x, y) - y[-1], f(kind, lms))


def compare(d, names=S.NAMES, **k):
    f = {n: Joint(n, d, **k).fit() for n in names}
    z = {n: x["lnZ"] for n, x in f.items()}
    o = sorted((n for n in S.NAMES), key=lambda n: -z[n])
    r = {"fits": f, "order": o, "lead": z[o[0]] - z[o[1]], "LCDM-MOND": z["LCDM"] - z["MOND"], "VCG-LCDM": z["VCG"] - z["LCDM"], "VCG-MOND": z["VCG"] - z["MOND"]}
    if "MOND+EFE" in z:
        r["EFE-MOND"] = z["MOND+EFE"] - z["MOND"]
    return r


def type_difference(split):
    z = np.load(FC)
    d, C = z[split], z[split + "_cov"]
    n = d.shape[1]
    q = d[1, :, 1] - d[0, :, 1]
    W = C[:n, :n] + C[n:, n:] - C[:n, n:] - C[n:, :n]
    c = C / np.sqrt(np.outer(np.diag(C), np.diag(C)))
    return {"chi2": float(q @ np.linalg.solve(W, q)), "chi2_diagonal": float(np.sum(q**2 / np.diag(W))), "published": R21B["published_chi2_types"][split], "n": n,
            "largest_correlation_within_type": float(np.max(np.abs(c[:n, :n] - np.eye(n)))), "largest_correlation_between_types": float(np.max(np.abs(c[:n, n:])))}


def nested(name, d):
    import dynesty
    m = Joint(name, d)
    s = dynesty.NestedSampler(lambda u: float(m.loglike(u)[0]), lambda x: norm.ppf(np.clip(x, 1e-12, 1 - 1e-12)), m.dim, nlive=300, sample="rwalk", rstate=np.random.default_rng(6))
    s.run_nested(dlogz=0.1, print_progress=False)
    return {"lnZ": float(s.results.logz[-1]), "err": float(s.results.logzerr[-1])}


def case_gemini(r):
    a, b = r["order"][:2]
    x = r["fits"][a]["chi2_per_n"]
    if x > 3:
        return "1"
    if r["lead"] < 2:
        return "2a" if {a, b} == {"LCDM", "VCG"} and min(-r["fits"]["MOND"]["lnZ"] + r["fits"][q]["lnZ"] for q in (a, b)) >= 5 else "2b"
    return {"LCDM": "3", "VCG": "4", "MOND": "5"}[a] + ("b" if r["lead"] >= 5 else "a")


def main():
    out = {"script": "scripts/65_tour21_covariance_v44.py", "type_difference": {s: type_difference(s) for s in ("color", "sersic")}}
    a = types()
    A = out["A"] = {"official": compare(a, names=S.NAMES + ("MOND+EFE",))}
    A["case_gemini"] = case_gemini(A["official"])
    A["sersic"] = compare(types("sersic"))
    A["50-300"] = compare(types(hi=300))
    A["with_inner_points"] = compare(types(lo=1))
    A["masses_brouwer"] = compare(a, red=(0.0, 1e-4))
    A["masses_mistele"] = compare(a, red=(0.3499, 0.35))
    A["simple_NFW_gain"] = A["official"]["fits"]["LCDM"]["lnZ"] - Joint("LCDM", a, halo="NFW").fit()["lnZ"]
    A["all_phi1_minus_VCG"] = Joint("mu2D", a).fit()["lnZ"] - A["official"]["fits"]["VCG"]["lnZ"]
    A["vs_red_mass"] = {}
    for q in (0.0, 0.10, 0.20, 0.25, 0.30, 0.35, 0.45, 0.55):
        r = compare(a, red=(q, q + 1e-4))
        A["vs_red_mass"][str(q)] = {k: r[k] for k in ("LCDM-MOND", "VCG-LCDM")} | {"p_MOND": r["fits"]["MOND"]["p_value"]}
    A["nested"] = {n: nested(n, a) for n in S.NAMES}
    out["origin"] = {"mistele_types": compare(mistele("types")), "mistele_all": compare(mistele("all")), "brouwer_all": compare(bins()), "brouwer_types": A["official"],
                     "brouwer_all_4_bins": compare(bins(use=(0, 1, 2, 3))), "mistele_types_high_red": compare(mistele("types"), red=(0.3499, 0.35)),
                     "brouwer_all_deprojected": compare(deprojected("all")), "brouwer_types_deprojected": compare(deprojected("types"))}
    keep = S.m200
    S.m200 = moster_below(keep)
    out["origin"]["brouwer_all_4_bins_moster"] = compare(bins(use=(0, 1, 2, 3)))
    S.m200 = keep
    return out


if __name__ == "__main__":
    if sys.argv[1:2] == ["convert"]:
        convert(sys.argv[2])
        sys.exit()
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(o["type_difference"])
    for g in ("A", "origin"):
        for k, r in o[g].items():
            if isinstance(r, dict) and "order" in r:
                print(g, k, r["order"], {q: round(x, 2) for q, x in r.items() if isinstance(x, float)}, {n: (round(x["lnZ"], 1), round(x["chi2"], 1), x["n_points"], round(x["p_value"], 5), round(x["ess"]), [round(e, 2) for e in x["environment"]], {q: round(v[0], 2) for q, v in x["posterior"].items()}) for n, x in r["fits"].items()})
    print({k: v for k, v in o["A"].items() if k in ("case_gemini", "simple_NFW_gain", "all_phi1_minus_VCG", "vs_red_mass", "nested")})
