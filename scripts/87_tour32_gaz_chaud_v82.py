#!/usr/bin/env python3
"""Note V82, tour 32 : le lentillage de DESI avec le gaz chaud mesuré par eROSITA (Zhang et al. 2024) et son profil étalé.

    python scripts/87_tour32_gaz_chaud_v82.py checks    # contrôles et puissance, sans aucun signal observé
    python scripts/87_tour32_gaz_chaud_v82.py           # le verdict et les contrôles prévus
Sorties : results/tour32_controles_v82.json et results/tour32_gaz_chaud_v82.json

Reprend le modèle du tour 31 (script 85). MOND et phi = 1 : étoiles et gaz froid au centre, gaz chaud étalé, moyenne angulaire exacte de QUMOND
avec champ externe (valable pour toute masse sphérique). LCDM et phi = 0 : aucun gaz ajouté, il est déjà dans le halo.
"""
import importlib.util
import json
import math
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour32_gaz_chaud_v82.json")
OUT_C = os.path.join(BASE, "results", "tour32_controles_v82.json")
_s = importlib.util.spec_from_file_location("co86", os.path.join(BASE, "scripts", "86_tour31_controles_v81.py"))
P86 = importlib.util.module_from_spec(_s)
sys.modules["co86"] = P86
_s.loader.exec_module(P86)
P = P86.P
S, X66, R = P.S, P.X66, P.R
Q = S.LIT["round32"]
Z = Q["zhang2024"]
LG10 = math.log(10)
NAMES = ("LCDM", "VCG", "MOND")
GLE, GDM, GDG = np.round(np.arange(-3.6, 0.01, 0.1), 3), np.round(np.arange(-1.0, 1.01, 0.1), 3), np.round(np.arange(-1.6, 1.61, 0.1), 3)
NOGAS = -30.0


# --- measured gas ----------------------------------------------------------------------------------------------------------------------

def rvir(m, z, h0=67.74, om=0.3089):
    """Bryan and Norman 1998, in kpc."""
    e2 = om * (1 + z) ** 3 + 1 - om
    x = om * (1 + z) ** 3 / e2 - 1
    rho = 3 * (h0 / 1000) ** 2 * e2 / (8 * math.pi * S.G)
    return (3 * m / (4 * math.pi * (18 * math.pi**2 + 82 * x - 39 * x * x) * rho)) ** (1 / 3)


def beta_mass(r, b, rc):
    """Unnormalised gas mass inside r for n = (1 + r^2/rc^2)^(-3 b/2)."""
    r = np.asarray(r, float)
    t = np.geomspace(1e-3, 1.0, 1500)
    x = r[..., None] * t
    f = x**3 * (1 + (x / rc) ** 2) ** (-1.5 * b)
    lt = np.log(t)
    return np.sum(0.5 * (f[..., 1:] + f[..., :-1]) * np.diff(lt), -1) + f[..., 0] / 3


def anchors(source="zhang"):
    ms, mv = np.array(Z["mstar"]), np.array(Z["mvir"])
    rv = np.array([rvir(m, z) for m, z in zip(mv, Z["z"])])
    g = np.array(Z["baryon_fraction"]) * mv - ms
    e = np.array(Z["baryon_fraction_err"]) * mv / g / LG10
    if source == "popesso":
        q = Q["popesso2026"]
        m2 = q["m200_over_mvir"] * mv
        r2 = np.array([(3 * m / (800 * math.pi * 3 * (67.74 / 1000) ** 2 * (0.3089 * (1 + z) ** 3 + 0.6911) / (8 * math.pi * S.G))) ** (1 / 3) for m, z in zip(m2, Z["z"])])
        g = np.array([q["norm"] * m ** (1 + q["slope"]) * beta_mass(R_, b, c) / beta_mass(r, b, c) for m, r, R_, b, c in zip(m2, r2, rv, Z["beta"], Z["rc_kpc"])])
    return {"lms": np.log10(ms), "lmg": np.log10(g), "err": e, "lrv": np.log10(rv), "beta": np.array(Z["beta"]), "lrc": np.log10(Z["rc_kpc"])}


def weights(x, lms):
    """Linear interpolation weights in log M*, extrapolated above the last anchor, constant below the first one."""
    if x <= lms[0]:
        return np.array([1.0, 0.0, 0.0])
    k = 0 if x < lms[1] else 1
    t = (x - lms[k]) / (lms[k + 1] - lms[k])
    w = np.zeros(3)
    w[k], w[k + 1] = 1 - t, t
    return w


class Gas:
    """Measured hot gas around a central galaxy of given stellar mass. mode: official, low, high, point, popesso, flat, none."""

    def __init__(self, mode="official"):
        self.mode, self.a = mode, anchors("popesso" if mode == "popesso" else "zhang")

    def taper(self, lms):
        """Below the first anchor the ratio gas/stars goes linearly to zero at 1e10 (constant in the control 'flat')."""
        a = self.a["lms"][0]
        if lms >= a or self.mode == "flat":
            return 1.0
        return max(0.0, (lms - Q["zero_at"]) / (a - Q["zero_at"]))

    def has(self, lms):
        return self.mode != "none" and self.taper(lms) > 0 and (self.mode != "flat" or lms > 9)

    def shape(self, lms):
        a, w = self.a, weights(lms, self.a["lms"])
        c = np.clip(lms, a["lms"][0], a["lms"][-1])
        return 10 ** float(w @ a["lrv"]), float(np.interp(c, a["lms"], a["beta"])), 10 ** float(np.interp(c, a["lms"], a["lrc"]))

    def mass(self, r, lms):
        """Hot gas mass (Msun) inside r (kpc)."""
        r = np.asarray(r, float)
        if not self.has(lms):
            return np.zeros_like(r)
        rv, b, rc = self.shape(lms)
        lm = float(weights(lms, self.a["lms"]) @ self.a["lmg"]) + min(0.0, lms - self.a["lms"][0])
        m = 10**lm * self.taper(lms) / float(beta_mass(rv, b, rc))
        if self.mode == "point":
            return np.full_like(r, m * float(beta_mass(min(Q["anchor_kpc"], Q["cut_in_rvir"] * rv), b, rc)))
        cut = {"low": Q["low_cut_kpc"], "high": Q["high_cut_kpc"]}.get(self.mode, Q["cut_in_rvir"] * rv)
        return m * beta_mass(np.minimum(r, cut), b, rc)

    def errors(self, lms):
        """Change of log10 M_gas per unit Gaussian parameter: common, then the three published errors."""
        return np.r_[Q["common_error_dex"], weights(lms, self.a["lms"]) * self.a["err"]]


# --- Delta Sigma of MOND and mu_2D with an extended gas ----------------------------------------------------------------------------------------

_LY = np.linspace(-9, 6, 1201)
_QE = {}


def boost(law):
    if law not in _QE:
        _QE[law] = np.array([np.log(X66.g_exact(law, 10**_LY, 10**le) / 10**_LY) for le in GLE])
    return _QE[law]


def law_table(law, c, gas):
    """Raw Delta Sigma on log e x shift of central mass x shift of gas mass x radii of the bin."""
    A, a0 = S.operator(c["R"]), X66.AL[law]
    mg = gas.mass(S.RG, c["lms"])
    dg = GDG if mg.max() > 0 else np.zeros(1)
    m = 10 ** (c["lmb"] + GDM)[:, None, None] + 10 ** dg[None, :, None] * mg[None, None]
    yn = S.G * m / S.RG**2 / a0
    ly = np.log10(yn)
    return np.array([(np.exp(np.interp(ly, _LY, q)) * yn * a0 * S.RG**2 / S.G) @ A.T for q in boost(law)])


def lookup(T, le, dm, dg):
    """Trilinear interpolation of a law table for vectors of parameters."""
    def ax(g, v):
        t = np.clip((v - g[0]) / (g[1] - g[0]), 0, len(g) - 1.000001)
        j = t.astype(int)
        return j, t - j
    i, a = ax(GLE, le)
    j, b = ax(GDM, dm)
    if T.shape[2] == 1:
        g = [(0, 1.0)]
    else:
        k, c = ax(GDG, dg)
        g = [(k, 1 - c), (k + 1, c)]
    out = 0.0
    for p, wp in ((i, 1 - a), (i + 1, a)):
        for q, wq in ((j, 1 - b), (j + 1, b)):
            for r, wr in g:
                out = out + (wp * wq * wr)[:, None] * T[p, q, r]
    return out


# --- model -------------------------------------------------------------------------------------------------------------------------------------

class Fit(P.Fit):
    """Model of round 31 with the measured gas. expelled: LCDM halo reduced to its dark matter, plus the measured gas."""

    def __init__(self, name, d, mode="official", expelled=False, **k):
        super().__init__(name, d, **k)
        self.gas, self.expelled = Gas(mode), expelled
        if name == "MOND":
            self.p = [x for x in self.p if x != "hot"]
        self.use = mode != "none" and (name != "LCDM" or expelled)
        if self.use:
            self.p += ["gas", "gas1", "gas2", "gas3"]
        law = {"MOND": "MOND", "VCG": "mu2D"}.get(name)
        self.T = [law_table(law, c, self.gas) for c in d["curves"]] if law else None
        self.E = [self.gas.errors(c["lms"]) for c in d["curves"]]
        self.D = [S.operator(c["R"]) @ self.gas.mass(S.RG, c["lms"]) for c in d["curves"]] if expelled else None

    def values(self, u):
        o = super().values(u)
        u = np.atleast_2d(u)
        if self.use:
            i = self.p.index("gas")
            o.update({"gas": Q["common_error_dex"] * u[:, i], "gas1": u[:, i + 1], "gas2": u[:, i + 2], "gas3": u[:, i + 3]})
        return o

    def shift(self, i, o):
        e = self.E[i]
        return o["gas"] + e[1] * o["gas1"] + e[2] * o["gas2"] + e[3] * o["gas3"] if self.use else np.zeros(len(o["mass"]))

    def curve(self, i, o, dm=0.0):
        c, g = self.d["curves"][i], self.g[i]
        n, fr = len(o["mass"]), g["fr"]
        lb = c["lmb"] + o["mass"] + dm
        if self.name != "LCDM":
            L = lookup(self.T[i], o["e"], o["mass"] + dm, self.shift(i, o))
        if self.name == "MOND":
            y, b = L, np.full(n, self.b0[i])
        else:
            h, b = self.halo(i, o, dm)
            if self.expelled:
                h = h * (1 - Q["cosmic_baryon_fraction"]) + 10 ** self.shift(i, o)[:, None] * self.D[i]
            h = h + S.central(lb, np.broadcast_to(g["lr"], (n, len(g["lr"]))))
            y = h if self.name == "LCDM" else (1 - fr) * L + fr * h
        y = y + (o["env"] * b)[:, None] * g["t2"]
        if "cal" in o:
            y = y * (o["cal"] * (1 - c["fsat"] * (1 - o["conv"])))[:, None]
        return y


# --- runs ----------------------------------------------------------------------------------------------------------------------------------------

def data(key="all", column=None):
    lo, hi = R["range_kpc"]
    if key == "kids":
        return P.kids(lo, hi)
    d = P.desi(lo, hi) if column is None else P86.satellites(column)
    h = Q["heavy_above_lms"]
    return d if key == "all" else P86.subset(d, (lambda q: q["lms"] > h) if key == "heavy" else (lambda q: q["lms"] <= h))


JOBS = {"official": ("all", None, {}), "heavy": ("heavy", None, {}), "light": ("light", None, {}), "light_no_gas": ("light", None, {"mode": "none"}), "low": ("all", None, {"mode": "low"}), "high": ("all", None, {"mode": "high"}),
        "point": ("all", None, {"mode": "point"}), "popesso": ("all", None, {"mode": "popesso"}), "none": ("all", None, {"mode": "none"}), "flat": ("all", None, {"mode": "flat"}), "expelled": ("all", None, {"expelled": True}),
        "satellites_x0.5": ("all", 0.5, {}), "satellites_x1.5": ("all", 1.5, {}), "heavy_satellites_x0.5": ("heavy", 0.5, {}), "heavy_satellites_x1.5": ("heavy", 1.5, {}), "kids": ("kids", None, {}), "kids_no_gas": ("kids", None, {"mode": "none"})}


def job(a):
    lab, n = a
    key, col, k = JOBS[lab]
    d = data(key, col)
    f = Fit(n, d, **{x: v for x, v in k.items() if x != "expelled" or n == "LCDM"})
    r = f.fit(n=8000, polish=5)
    s, o = [], 0
    m = f.predict(np.array([r["u_mode"]]))[0][0]
    for c in d["curves"]:                                                    # residuals of the best fit, bin by bin (mass errors not removed)
        q = slice(o, o + len(c["R"]))
        s.append([round(c["lms"], 3), np.round(c["R"], 0).tolist(), np.round(d["y"][q], 2).tolist(), np.round(np.sqrt(np.diag(d["C"])[q]), 2).tolist(), np.round(m[q], 2).tolist()])
        o += len(c["R"])
    r["bins"] = s
    return a, r


def need(lab, n):
    """LCDM does not depend on the gas: it is fitted once per data set."""
    if n != "LCDM":
        return lab != "expelled"
    return lab in ("official", "heavy", "light", "expelled", "satellites_x0.5", "satellites_x1.5", "heavy_satellites_x0.5", "heavy_satellites_x1.5", "kids")


LCDM_OF = {"light_no_gas": "light", "low": "official", "high": "official", "point": "official", "popesso": "official", "none": "official", "flat": "official", "kids_no_gas": "kids"}


def summary(f):
    z = {n: x["lnZ"] for n, x in f.items()}
    return {"d_LM": z["LCDM"] - z["MOND"], "d_LV": z["LCDM"] - z["VCG"], "d_VM": z["VCG"] - z["MOND"], "chi2_per_n": {n: x["chi2_per_n"] for n, x in f.items()}, "best": max(z, key=z.get)}


def verdict(o):
    a, hv, hi = o["official"], o["heavy"], o["high"]
    fail = a["d_LM"] >= 5 and hi["d_LM"] >= 3 and (a["chi2_per_n"]["MOND"] > 1.5 or hv["chi2_per_n"]["MOND"] > 2.0)
    m, v, w = a["d_LM"], a["d_LV"], a["d_VM"]
    if a["chi2_per_n"][a["best"]] > 3:
        c = "1"
    elif fail:
        c = "2a" if v > -2 else "2b"
    elif m >= 2:
        c = "3a" if v > -2 else "3b"
    elif m > -2:
        c = "4b" if v <= -2 and w >= 2 else "4a"
    elif w >= 2:
        c = "5c"
    else:
        c = "5a" if m > -5 else "5b"
    gas = {k: o[k]["d_LM"] for k in ("official", "low", "high", "point", "popesso", "flat")}
    return {"failure": bool(fail), "case": c, "robust": bool(fail and min(gas.values()) >= 3), "best_gas_case_for_MOND": min(gas, key=gas.get), "d_LM_by_gas": gas}


def nested(a):
    import dynesty
    from scipy.stats import norm
    n, mode = a
    f = Fit(n, data(), mode=mode)
    s = dynesty.NestedSampler(lambda u: float(f.loglike(u)[0]), lambda x: norm.ppf(np.clip(x, 1e-12, 1 - 1e-12)), len(f.p), nlive=400, sample="rwalk", rstate=np.random.default_rng(8))
    s.run_nested(dlogz=0.1, print_progress=False)
    return n, {"lnZ": float(s.results.logz[-1]), "err": float(s.results.logzerr[-1])}


def gas_numbers():
    o = {}
    for mode in ("official", "popesso", "flat"):
        g, o[mode] = Gas(mode), []
        for x in (10.41, 10.61, 10.74, 10.81, 11.0, 11.11, 11.2, 11.34, 11.4, 11.58):
            m, c = g.mass(np.array([92.0, 150.0, 300.0, 456.0, 500.0, 800.0]), x), 10**x * (1 + float(S.f_cold(x)))
            o[mode].append({"lms": x, "rvir": g.shape(x)[0], "gas_within_500": float(m[4]), "excess_dex": {str(r): float(np.log10(1 + v / c)) for r, v in zip((92, 150, 300, 456, 500, 800), m)}, "share_150_over_500": float(m[1] / m[4])})
    return o


def draw(a):
    truth, seed = a
    d = data()
    G = Fit(truth, d)
    rng = np.random.default_rng(100 + seed)
    y = G.predict(np.zeros((1, len(G.p))))[0][0] + np.linalg.cholesky(d["C"]) @ rng.standard_normal(len(d["y"]))
    z = {n: Fit(n, {**d, "y": y}).fit(n=3000, polish=2, starts=600)["lnZ"] for n in ("LCDM", "MOND")}
    return a, z["LCDM"] - z["MOND"]


def checks():
    a = anchors()
    o = {"anchors": {k: v.tolist() for k, v in a.items()}, "gas": gas_numbers()}
    d = data()
    d["y"] = np.zeros_like(d["y"])                                               # observed signals removed
    # 1. without gas, the law of round 31 ; 2. table against a direct calculation ; 3. power-law limit of the beta model
    e, rng = [], np.random.default_rng(2)
    F, F0 = Fit("MOND", d, mode="none"), P.Fit("MOND", d)
    v = {"e": np.array([-2.0, -1.4, -2.7]), "mass": np.array([0.03, -0.17, 0.22])}
    for i in range(12):
        e.append(float(np.abs(lookup(F.T[i], v["e"], v["mass"], np.zeros(3)) / F0.law(i, "MOND", v, 0.0) - 1).max()))
    o["no_gas_against_round31_max"] = max(e)
    e = []
    for i in (5, 8, 10, 11):
        c, g = d["curves"][i], Gas()
        T = {l: law_table(l, c, g) for l in ("MOND", "mu2D")}
        for law in T:
            le, dm, dg = rng.uniform(-2.6, -1.2), rng.uniform(-0.3, 0.3), rng.uniform(-0.5, 0.5)
            yn = S.G * (10 ** (c["lmb"] + dm) + 10**dg * g.mass(S.RG, c["lms"])) / S.RG**2 / X66.AL[law]
            y = S.operator(c["R"]) @ (X66.g_exact(law, yn, 10**le) * X66.AL[law] * S.RG**2 / S.G)
            e.append(float(np.abs(lookup(T[law], *(np.array([x]) for x in (le, dm, dg)))[0] / y - 1).max()))
    o["table_against_direct_max"] = max(e)
    b, rc, r = 0.4, 5.0, 300.0                                                      # power law limit of the beta model
    o["beta_mass_power_law_ratio"] = float(beta_mass(np.array([2 * r]), b, rc)[0] / beta_mass(np.array([r]), b, rc)[0] / 2 ** (3 - 3 * b))
    with mp.get_context("fork").Pool(2) as pool:
        q = dict(pool.imap_unordered(draw, [(t, s) for t in ("LCDM", "MOND") for s in range(8)], chunksize=1))
    o["power"] = {f"{t}_true": {"d_LM": [q[(t, s)] for s in range(8)], "mean": float(np.mean([q[(t, s)] for s in range(8)]))} for t in ("LCDM", "MOND")}
    return o


def main():
    P.halo_grid(), X66.tables(), boost("MOND"), boost("mu2D")
    js = [(l, n) for l in JOBS for n in NAMES if need(l, n)]
    with mp.get_context("fork").Pool(2) as pool:
        f = dict(pool.imap_unordered(job, js, chunksize=1))
        ns = dict(pool.imap_unordered(nested, [(n, "official") for n in NAMES], chunksize=1))
    o = {"script": "scripts/87_tour32_gaz_chaud_v82.py", "fits": {}}
    for l in JOBS:
        if l == "expelled":
            q = {"LCDM": f[(l, "LCDM")], "VCG": f[("official", "VCG")], "MOND": f[("official", "MOND")]}
        else:
            q = {n: f[(LCDM_OF.get(l, l) if n == "LCDM" else l, n)] for n in NAMES}
        o["fits"][l] = {n: x for n, x in q.items() if (l, n) in f}
        o[l] = summary(q)
    o["verdict"], o["nested"], o["gas"] = verdict(o), ns, gas_numbers()
    return o


def show(o):
    for l in JOBS:
        q = o[l]
        print(f"{l:24s}", {k: round(q[k], 2) for k in ("d_LM", "d_LV", "d_VM")}, {k: round(v, 2) for k, v in q["chi2_per_n"].items()}, q["best"])
        for n, x in o["fits"][l].items():
            print("      ", n, round(x["lnZ"], 2), "ess", round(x["ess"]), {a: (round(b[0], 2), round(b[1], 2)) for a, b in x["posterior"].items()})
    print(json.dumps(o["verdict"], indent=1), o["nested"])


if __name__ == "__main__":
    if sys.argv[1:] == ["checks"]:
        res, f = checks(), OUT_C
        print(json.dumps(res, indent=1))
    else:
        res, f = main(), OUT
        show(res)
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
