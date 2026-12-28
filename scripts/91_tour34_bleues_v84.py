#!/usr/bin/env python3
"""Note V84, tour 34 : la forme de la fuite mesurée sur les satellites de DESI, puis les galaxies bleues seules de KiDS.

    python scripts/91_tour34_bleues_v84.py checks    # contrôles du modèle et puissance, sans lire la pente ni les signaux des bleues
    python scripts/91_tour34_bleues_v84.py           # volet A, volet B et contrôles prévus
Sorties : results/tour34_controles_v84.json et results/tour34_bleues_v84.json

Reprend les scripts 87 (gaz mesuré), 89 (trois corrections) et 90 (fuite en M^k). La masse moyenne des bleues est libre : elle fixe aussi les rayons,
car Brouwer et al. donnent leurs profils en g_bar.
"""
import importlib.util
import json
import math
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import least_squares
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour34_bleues_v84.json")
OUT_C = os.path.join(BASE, "results", "tour34_controles_v84.json")
_s = importlib.util.spec_from_file_location("co90", os.path.join(BASE, "scripts", "90_tour33_controles_v83.py"))
D = importlib.util.module_from_spec(_s)
sys.modules["co90"] = D
_s.loader.exec_module(D)
C, W, P, S, R, X66 = D.C, D.C.W, D.C.P, D.C.S, D.C.R, D.C.W.X66
Q = S.LIT["round34"]
B = Q["blue"]
AUX, WIDE, PIV, LN10 = D.AUX, C.WIDE, C.PIV, math.log(10)
NAMES = ("LCDM", "VCG", "MOND")
GLM, GDB, GDG = np.round(np.arange(9.7, 11.501, 0.1), 3), np.round(np.arange(-0.4, 0.401, 0.1), 3), np.round(np.arange(-2.4, 1.61, 0.2), 3)


# --- part A: shape of the leakage --------------------------------------------------------------------------------------------------------

def satellites():
    """Total, central contribution (already weighted by 1 - f_sat) and errors, in physical Msun/pc^2, mean over 300-800 kpc."""
    q, z = R["desi"], np.load(P.FD)
    lo, hi = Q["leak_slope"]["range_kpc"]
    out = []
    for i, p in enumerate(z["profiles"]):
        a = 1 + q["z_eff_over_zmax"] * q["z_max"][i]
        r, u = 1e3 * p[:, 0] / q["h"] / a, q["h"] * a * a
        m = (r >= lo) & (r <= hi)
        lms, fs = float(z["fsat"][i, 0]) - 2 * math.log10(q["h"]), float(z["fsat"][i, 1])
        et, ec = u * p[m, 2], u * 0.5 * (p[m, 4] + p[m, 5])
        out.append({"lms": lms, "lmb": lms + math.log10(1 + float(S.f_cold(lms))), "fsat": fs, "R": r[m].tolist(), "total": float(np.mean(u * p[m, 1])), "central": float(np.mean(u * p[m, 3])),
                    "err_total": float(np.mean(et)), "err_central": float(np.mean(ec)), "err_diff": float(np.mean(np.sqrt(np.maximum(ec**2 - et**2, 0))))})
    return out


def slope(t, kind):
    """Power law A M^k fitted on the signal itself; the error is enlarged if the scatter around the law is larger than the errors."""
    x = np.array([v["lmb"] for v in t]) - 10.6
    f = np.array([v["fsat"] for v in t])
    T, c, et, ec, ed = (np.array([v[k] for v in t]) for k in ("total", "central", "err_total", "err_central", "err_diff"))
    y, e = {"raw": (T - c, ed), "per_satellite": ((T - c) / f, ed / f), "central": (c / (1 - f), ec / (1 - f)), "surplus": (T - c / (1 - f), np.hypot(ed, et * f / (1 - f)))}[kind]
    s = float(np.median(np.abs(y)))
    r = min((least_squares(lambda p: (y - s * p[0] * 10 ** (p[1] * x)) / e, (1.0, k0)) for k0 in (0.0, 0.5, 1.0)), key=lambda v: v.cost)
    V, dof = np.linalg.inv(r.jac.T @ r.jac), len(x) - 2
    return {"k": float(r.x[1]), "err": float(math.sqrt(V[1, 1]) * max(1.0, math.sqrt(2 * r.cost / dof))), "formal_err": float(math.sqrt(V[1, 1])), "chi2": float(2 * r.cost), "n": len(x), "values": y.tolist(), "errors": e.tolist()}


def part_a():
    t = satellites()
    lo, hi = Q["leak_slope"]["common_masses"]
    k5 = [v for v in t if lo <= v["lmb"] <= hi]
    o = {"bins": t, "kids_range": {k: slope(k5, k) for k in ("raw", "per_satellite", "central", "surplus")}, "all_bins": {k: slope(t, k) for k in ("raw", "per_satellite", "central")}}
    k = o["kids_range"]["raw"]
    o["k"], o["k_err"] = k["k"], k["err"]
    o["form"] = "additive" if k["k"] < Q["leak_slope"]["additive_below"] else "mult" if k["k"] > Q["leak_slope"]["multiplicative_above"] else "scaled"
    return o


class Known(D.Scaled):
    """Leakage in M^k with a measured k."""

    def __init__(self, *a, k_prior=(0.0, 0.1), **k):
        super().__init__(*a, **k)
        self.kp = k_prior

    def values(self, u):
        o = super().values(u)
        o["k"] = self.kp[0] + self.kp[1] * np.atleast_2d(u)[:, self.p.index("k")]
        return o


def kids_job(a):
    form, k, ke, conc = a
    if form == "scaled":
        f = Known("LCDM", P.kids(*R["range_kpc"]), leak=AUX["leak"]["add"], env_prior=AUX["env"][f"LCDM|True|{conc}"]["env"], conc=conc, expelled=True, k_prior=(k, ke))
    else:
        f = D.make("LCDM", form, conc)
    r = f.fit(n=8000, polish=5)
    return a, {x: r[x] for x in ("lnZ", "ess", "chi2_per_n")} | {"conc": r["posterior"]["conc"]}


# --- part B: blue galaxies alone ----------------------------------------------------------------------------------------------------------------

def profile(split="color", hi=None):
    """Blue (u - r < 2.5) or disc (n < 2) galaxies of Brouwer et al. 2021, figure 8, with the published covariance."""
    z = np.load(D.C.P.C65.FC)
    d, V = z[split][0], z[split + "_cov"][:15, :15]
    lo, top = R["range_kpc"]
    r = np.sqrt(S.G * 10 ** B["log10_mgal"][0] / (d[:, 0] / S.ACC))
    m = (r >= lo) & (r <= (hi or top))
    return {"name": "blue", "g": d[m, 0], "R": r[m], "y": d[m, 1], "C": V[np.ix_(m, m)]}


def interp4(T, grids, cols):
    """Multilinear interpolation of T on its first axes; the remaining axis (radii) is kept."""
    ij = []
    for g, v in zip(grids, cols):
        t = np.clip((v - g[0]) / (g[1] - g[0]), 0, len(g) - 1.000001)
        j = t.astype(int)
        ij.append((j, t - j))
    out = 0.0
    for c in range(2 ** len(grids)):
        w, ix = 1.0, []
        for k, (j, f) in enumerate(ij):
            b = (c >> k) & 1
            w = w * (f if b else 1 - f)
            ix.append(j + b)
        out = out + np.asarray(w)[:, None] * T[tuple(ix)]
    return out


class Blue(P.Fit):
    """Mean mass of the sample, calibration of the baryons, [log e] or [halo mass, concentration], environment, leakage (3), hot gas (2)."""

    def __init__(self, name, d, form="additive", amp=None, gas=None, conc=None):
        self.name, self.d, self.form = name, d, form
        self.amp = B["leak_amplitude"] if amp is None else amp                       # [mean, sigma] ; sigma = 0: fixed
        self.gp = B["gas_factor_dex"] if gas is None else gas                        # [mean, sigma] in dex, or "none"
        self.cw = conc or P.SP["concentration_dex"]
        self.hot = self.gp != "none"
        self.p = ["lmg", "db"] + (["norm", "conc"] if name == "LCDM" else ["e"]) + ["env"]
        self.p += (["leakA"] if self.amp[1] > 0 else []) + (["leak1", "leak2"] if self.amp[0] > 0 else []) + (["gasf", "gasm"] if self.hot else [])
        self.P = np.linalg.inv(d["C"])
        self.logdet = float(np.linalg.slogdet(2 * math.pi * d["C"])[1])
        self.ep = AUX["env"][f"{name}|{name == 'LCDM' and self.hot}|None"]["env"]
        self.leak = AUX["leak"]["mult" if form == "mult" else "add"]
        self.L = np.linalg.cholesky(np.array(self.leak["cov"]))
        g, n = W.Gas("official" if self.hot else "none"), len(d["g"])
        self.lr = 0.5 * np.log(S.G * 10 ** GLM[:, None] / (d["g"][None] / S.ACC))
        A = S.operator(np.exp(self.lr).ravel()).reshape(len(GLM), n, -1)
        lms = np.array([float(S.lms_of_mgal(x)) for x in GLM])
        M = np.array([g.mass(S.RG, x) for x in lms])
        self.ge = np.array([math.sqrt(float(np.sum(g.errors(x) ** 2))) for x in lms])
        self.t2 = np.array([S.two_halo(x) for x in self.lr])
        self.wh = [self.weights(np.full(1, x), np.zeros(1))[0] for x in GLM]
        self.b0 = float(self.wh[int(np.argmin(np.abs(GLM - B["log10_mgal"][0])))] @ P.HA["bias_0.2"])
        if name == "LCDM":
            H = P.halo_grid()
            j = np.clip(np.searchsorted(S.LRT, self.lr) - 1, 0, len(S.LRT) - 2)
            f = (self.lr - S.LRT[j]) / (S.LRT[j + 1] - S.LRT[j])
            self.H = np.array([H[:, :, j[i]] * (1 - f[i]) + H[:, :, j[i] + 1] * f[i] for i in range(len(GLM))])      # lmg x halo mass x concentration x radii
            self.G = np.einsum("lig,lg->li", A, M)
        else:
            law = {"MOND": "MOND", "VCG": "mu2D"}[name]
            a0, ly = X66.AL[law], None
            self.T = np.empty((len(GLM), len(W.GLE), len(GDB), len(GDG) if self.hot else 1, n))
            for i, x in enumerate(GLM):
                m = 10 ** (x + GDB)[:, None, None] + (10 ** GDG if self.hot else np.zeros(1))[None, :, None] * M[i][None, None]
                yn = S.G * m / S.RG**2 / a0
                ly = np.log10(yn)
                for k, q in enumerate(W.boost(law)):
                    self.T[i, k] = np.log((np.exp(np.interp(ly, W._LY, q)) * yn * a0 * S.RG**2 / S.G) @ A[i].T)

    def weights(self, lmg, dn):
        """Blue central haloes at fixed stellar mass (Mandelbaum et al. 2016), log-normal."""
        c = S.m200("blue", S.lms_of_mgal(lmg)) + dn
        w = np.exp(-0.5 * ((S.LMH[None] - c[:, None]) / B["halo_scatter_dex"]) ** 2)
        return w / w.sum(1, keepdims=True)

    def values(self, u):
        u = np.atleast_2d(u)
        v = {k: u[:, i] for i, k in enumerate(self.p)}
        o = {"lmg": np.clip(B["log10_mgal"][0] + B["log10_mgal"][1] * v["lmg"], GLM[0], GLM[-1]), "db": B["baryon_dex"] * v["db"], "env": self.ep[0] + self.ep[1] * v["env"]}
        if "e" in v:
            o["e"] = np.clip(R["log10_e"][0] + R["log10_e"][1] * v["e"], W.GLE[0], W.GLE[-1])
        else:
            o["norm"], o["conc"] = B["halo_norm_dex"] * v["norm"], self.cw * v["conc"]
        m, s = self.amp
        if s > 0:                                                                       # Gaussian truncated at zero
            a = norm.cdf(-m / s)
            o["leakA"] = m + s * norm.ppf(np.clip(a + (1 - a) * norm.cdf(v["leakA"]), 1e-12, 1 - 1e-12))
        else:
            o["leakA"] = np.full(len(u), float(m))
        if "leak1" in v:
            i = self.p.index("leak1")
            q = np.array(self.leak["mean"]) + u[:, i:i + 2] @ self.L.T
            o["leak1"], o["leak2"] = q[:, 0], q[:, 1]
        if self.hot:
            o["gasf"], o["gasm"] = self.gp[0] + self.gp[1] * v["gasf"], v["gasm"]
        return o

    def model(self, o):
        lm = o["lmg"]
        n = len(lm)
        lr = interp4(self.lr, [GLM], [lm])
        dg = o["gasf"] + o["gasm"] * np.interp(lm, GLM, self.ge) if self.hot else np.zeros(n)
        if self.name == "LCDM":
            w = self.weights(lm, o["norm"])
            t = np.clip((o["conc"] - S.DCG[0]) / (S.DCG[1] - S.DCG[0]), 0, len(S.DCG) - 1.000001)
            j = t.astype(int)
            f = (t - j)[:, None, None]
            q = np.clip((lm - GLM[0]) / (GLM[1] - GLM[0]), 0, len(GLM) - 1.000001)
            i = q.astype(int)
            h = (q - i)[:, None, None]
            K = (1 - h) * ((1 - f) * self.H[i, :, j] + f * self.H[i, :, j + 1]) + h * ((1 - f) * self.H[i + 1, :, j] + f * self.H[i + 1, :, j + 1])
            y = np.einsum("nm,nmr->nr", w, np.exp(K))
            if self.hot:
                y = y * (1 - W.Q["cosmic_baryon_fraction"]) + 10 ** dg[:, None] * interp4(self.G, [GLM], [lm])
            y, b = y + S.central(lm + o["db"], lr), w @ P.HA["bias_0.2"]
        else:
            g, c = [GLM, W.GLE, GDB], [lm, o["e"], o["db"]]
            y = np.exp(interp4(self.T, g + [GDG], c + [dg]) if self.hot else interp4(self.T[:, :, :, 0], g, c))
            b = np.full(n, self.b0)
        y = y + (o["env"] * b)[:, None] * interp4(self.t2, [GLM], [lm])
        if "leak1" in o:
            x, A = lr - math.log(PIV), o["leakA"][:, None]
            z = o["leak1"][:, None], o["leak2"][:, None]
            y = y * (1 + A * (np.exp(z[0] + z[1] * x) - 1)) if self.form == "mult" else y + A * z[0] * np.exp(z[1] * x)
        return y

    def chi2(self, u):
        r = self.d["y"][None] - self.model(self.values(u))
        return np.einsum("na,ab,nb->n", r, self.P, r), np.zeros(len(r))


VARIANTS = {"official": {}, "no_gas": {"gas": "none"}, "full_gas": {"gas": [0.0, 0.30]}, "other_form": {}, "no_leak": {"amp": [0.0, 0.0]}, "full_leak": {"amp": [1.0, 0.0]}, "discs": {}, "inner": {}, "wide": {"conc": WIDE}}


def make_blue(n, lab, form, y=None):
    f = ({"additive": "mult", "scaled": "mult", "mult": "additive"}[form] if lab == "other_form" else form)
    d = profile("sersic" if lab == "discs" else "color", R["control_range_kpc"][1] if lab == "inner" else None)
    if y is not None:
        d["y"] = y
    return Blue(n, d, form="mult" if f == "mult" else "additive", **VARIANTS[lab])


def blue_job(a):
    kind, n, lab, form = a
    f = make_blue(n, lab, form)
    if kind == "nested":
        return a, C.nested(f)
    r = f.fit(n=8000, polish=6)
    r["chi2_fixed_per_n"] = float(f.chi2(np.zeros((1, len(f.p))))[0][0]) / len(f.d["y"])
    r["profile"] = [np.round(f.d["R"], 0).tolist(), np.round(f.d["y"], 2).tolist(), np.round(np.sqrt(np.diag(f.d["C"])), 2).tolist(), np.round(f.model(f.values(np.array(r["u_mode"])))[0], 2).tolist()]
    return a, r


def gaps(z):
    return {"d_VL": z["VCG"] - z["LCDM"], "d_ML": z["MOND"] - z["LCDM"], "d_VM": z["VCG"] - z["MOND"]}


def state(g):
    t, s = Q["thresholds"]["preference"], Q["thresholds"]["separation"]
    v, m, w = g["d_VL"], g["d_ML"], g["d_VM"]
    if v <= -t and m <= -t:
        return "LCDM"
    if v >= t and w >= s:
        return "VCG"
    if m >= t and w <= -s:
        return "MOND"
    if min(v, m) >= t and abs(w) < s:
        return "VCG_MOND"
    return "undecided"


def draw(a):
    """Synthetic blue galaxies: one model is true, with its settings drawn from the priors."""
    truth, seed, form = a
    G = make_blue(truth, "official", form, y=np.zeros(1))
    rng = np.random.default_rng(700 + seed)
    y = G.model(G.values(0.5 * rng.standard_normal((1, len(G.p)))))[0] + np.linalg.cholesky(G.d["C"]) @ rng.standard_normal(len(G.d["C"]))
    return a, gaps({n: make_blue(n, "official", form, y=y).fit(n=3000, polish=2, starts=600)["lnZ"] for n in NAMES})


def prepare():
    P.halo_grid(), X66.tables(), W.boost("MOND"), W.boost("mu2D")


def checks():
    prepare()
    o, d = {}, profile()
    o["n_points"], o["R_kpc"] = len(d["y"]), np.round(d["R"], 0).tolist()
    d["y"] = np.zeros_like(d["y"])                                                  # observed signals removed
    rng, e = np.random.default_rng(4), []
    for n, law in (("MOND", "MOND"), ("VCG", "mu2D")):
        f = Blue(n, d)
        for _ in range(4):
            lm, le, db, dg = rng.uniform(10.3, 10.9), rng.uniform(-2.6, -1.4), rng.uniform(-0.15, 0.15), rng.uniform(-0.9, 0.3)
            r = np.sqrt(S.G * 10**lm / (d["g"] / S.ACC))
            m = 10 ** (lm + db) + 10**dg * W.Gas().mass(S.RG, float(S.lms_of_mgal(lm)))
            yn = S.G * m / S.RG**2 / X66.AL[law]
            y = S.operator(r) @ (X66.g_exact(law, yn, 10**le) * X66.AL[law] * S.RG**2 / S.G)
            q = np.exp(interp4(f.T, [GLM, W.GLE, GDB, GDG], [np.array([v]) for v in (lm, le, db, dg)]))[0]
            e.append(float(np.abs(q / y - 1).max()))
    o["table_against_direct_max"] = max(e)
    f = Blue("LCDM", d)
    o["blue_halo_log10_m200_at_10.6"] = float(S.m200("blue", S.lms_of_mgal(10.6)))
    o["bias"] = f.b0
    js = [(t, s, fm) for fm in ("additive", "mult") for t in NAMES for s in range(6)]
    with mp.get_context("fork").Pool(2) as pool:
        q = dict(pool.imap_unordered(draw, js, chunksize=1))
    o["power"] = {fm: {t: {k: float(np.mean([q[(t, s, fm)][k] for s in range(6)])) for k in ("d_VL", "d_ML", "d_VM")} | {"states": [state(q[(t, s, fm)]) for s in range(6)], "d_VL_all": [round(q[(t, s, fm)]["d_VL"], 2) for s in range(6)]} for t in NAMES} for fm in ("additive", "mult")}
    return o


def main():
    prepare()
    A = part_a()
    form, k, ke = A["form"], A["k"], A["k_err"]
    js = [("is", n, l, form) for l in VARIANTS for n in NAMES if l != "wide" or n == "LCDM"] + [("nested", n, l, form) for l in ("official", "no_gas") for n in NAMES]
    with mp.get_context("fork").Pool(2) as pool:
        kd = dict(pool.imap_unordered(kids_job, [(form, k, ke, c) for c in (None, WIDE)] + [("scaled", k, ke, c) for c in (None, WIDE) if form != "scaled"], chunksize=1))
        f = dict(pool.imap_unordered(blue_job, js, chunksize=1))
    o = {"script": "scripts/91_tour34_bleues_v84.py", "part_a": A, "kids": {}}
    for fm in sorted({x[0] for x in kd}):
        o["kids"][fm] = {w: kd[(fm, k, ke, c)] | {"anomaly": C.anomaly(kd[(fm, k, ke, c)]["conc"])} for w, c in (("narrow", None), ("wide", WIDE))}
    b = {l: gaps({n: f[("is", n, l, form)]["lnZ"] for n in NAMES}) for l in VARIANTS if l != "wide"}
    for l in ("official", "no_gas"):
        b[l + "_nested"] = gaps({n: f[("nested", n, l, form)]["lnZ"] for n in NAMES})
    b["official_state"] = state(b["official_nested"])
    b["states"] = {l: state(b[l]) for l in VARIANTS if l != "wide"}
    b["gas_effect_on_d_VL"] = b["official_nested"]["d_VL"] - b["no_gas_nested"]["d_VL"]
    b["chi2_fixed_per_n"] = {l: {n: f[("is", n, l, form)]["chi2_fixed_per_n"] for n in NAMES} for l in VARIANTS if l != "wide"}
    b["concentration"] = {l: f[("is", "LCDM", l, form)]["posterior"]["conc"] for l in VARIANTS}
    o["blue"] = b
    x = o["kids"][form]["narrow"]["anomaly"]["is_anomaly"]
    o["verdict"] = {"anomaly": x, "anomaly_wide": o["kids"][form]["wide"]["anomaly"]["is_anomaly"], "case": ("2" if x else "1") + {"LCDM": "a", "undecided": "b", "VCG": "c", "MOND": "d", "VCG_MOND": "e"}[b["official_state"]]}
    o["fits"] = {"|".join(q): v for q, v in f.items()}
    return o


def show(o):
    A = o["part_a"]
    for v in A["bins"]:
        print({q: (round(x, 2) if isinstance(x, float) else np.round(x, 0).tolist()) for q, x in v.items()})
    for g in ("kids_range", "all_bins"):
        print(g, {q: (round(v["k"], 3), round(v["err"], 3), round(v["formal_err"], 3), round(v["chi2"], 1)) for q, v in A[g].items()})
    print("form", A["form"], "k", A["k"], A["k_err"])
    print(json.dumps(o["kids"]))
    for q, v in o["blue"].items():
        print(q, json.dumps(v))
    print(o["verdict"])
    for q, v in o["fits"].items():
        print(q, round(v["lnZ"], 2), "ess", round(v.get("ess", 0)), "chi2/N", round(v.get("chi2_per_n", 0), 2), {a: (round(b[0], 2), round(b[1], 2)) for a, b in v["posterior"].items()})
    for n in NAMES:
        print(n, o["fits"][f"is|{n}|official|{A['form']}"]["profile"])


if __name__ == "__main__":
    if sys.argv[1:] == ["checks"]:
        res, f = checks(), OUT_C
        print(json.dumps(res, indent=1))
    else:
        res, f = main(), OUT
        show(res)
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
