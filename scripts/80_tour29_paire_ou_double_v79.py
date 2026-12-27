#!/usr/bin/env python3
"""Note V79, tour 29 : une paire de spirales contre une seule spirale deux fois plus lourde, et le test à trois piles.

    python scripts/80_tour29_paire_ou_double_v79.py checks    # contrôles, sans aucune signification
    python scripts/80_tour29_paire_ou_double_v79.py           # environ 1 min 10
Sorties : results/tour29_controles_v79.json et results/tour29_paire_ou_double_v79.json

Trois empilements : P (paires), S (somme de deux galaxies seules, décentrées), D (galaxie seule de masse double). Tests : P/D, P/S, ou les deux.
Prévision, pas une mesure : données sans bruit du modèle vrai, ajustement du modèle faux avec toutes ses nuisances.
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

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour29_paire_ou_double_v79.json")
OUT_C = os.path.join(BASE, "results", "tour29_controles_v79.json")
_s = importlib.util.spec_from_file_location("pa78c", os.path.join(BASE, "scripts", "78_tour28_paires_v78.py"))
C = importlib.util.module_from_spec(_s)
sys.modules["pa78c"] = C
_s.loader.exec_module(C)
S, B, T, LEG = C.S, C.B, C.T, C.LEG
P28, R = T.LIT["round28"], T.LIT["round29"]
MB0, LMS0, LMH0 = B.reference()
D0, E0 = P28["separation_kpc"], P28["external_field"]
M16, NUI = R["mandelbaum2016_blue"], R["nuisances"]
DG, SG = np.round(np.arange(-0.6, 0.601, 0.025), 3), np.round(np.arange(-0.45, 0.451, 0.15), 2)      # grids: mass error, halo error (dex)
D00 = len(DG) // 2
IE = int(np.argmin(np.abs(LEG - math.log10(E0))))


# --- halo mass of the blue galaxies, three relations -----------------------------------------------------------------------------------------

def _line():
    """Straight line through the five blue points of table B1 (weighted), with the M200m -> M200c shift used since round 19."""
    x, y = np.array(M16["log10_mstar_eff_blue"]), np.array(M16["log10_m200m_blue"])
    w = 2 / (np.array(M16["error_up"]) + np.array(M16["error_down"]))
    a, b = np.polyfit(x, y, 1, w=w)
    cov = np.linalg.inv(np.array([[np.sum(w**2 * x * x), np.sum(w**2 * x)], [np.sum(w**2 * x), np.sum(w**2)]]))
    shift = float(np.mean(S.M200["blue"] - np.array(S.MB16["blue"])))
    return a, b + shift, math.sqrt(cov[0, 0]), float(np.sum((w * (y - a * x - b)) ** 2))


def _moster(lms):
    m = T.LIT["moster2013"]
    q = {k: (v[0] if isinstance(v, (list, tuple)) else v) for k, v in m.items() if k != "source"}
    lm = np.linspace(10, 16, 6001)
    x = 10 ** (lm - q["log10_M1"])
    return float(np.interp(lms, lm + np.log10(2 * q["N"] / (x ** -q["beta"] + x ** q["gamma"])), lm))


def halo_mass(lms, rel="table"):
    if rel == "table":
        return float(S.m200("blue", np.array([lms]))[0])
    if rel == "moster":
        return _moster(lms)
    a, b, _, _ = _line()
    return a * lms + b


def state(x=0.0, factor=1.0, s=0.0, rel="table"):
    """Reference galaxy of script 78: baryons 6e10 * factor * 10^x, halo from the relation, shifted by s dex."""
    C.MB = MB0 * factor * 10**x
    C.LMH = halo_mass(float(S.lms_of_mgal(math.log10(C.MB))), rel) + s


# --- the three stacks --------------------------------------------------------------------------------------------------------------------------

def _pair_job(a):
    model, le, x, d, rel = a
    state(x, rel=rel)
    e = 10**le
    s = B.proj(2 * C.off_centre(C.single(model, e), 0.5 * d), S.RT)
    p = s if model == "LCDM" else B.proj(C.pair(model, d, e), S.RT)             # LCDM: two superposed haloes, multiplied by q in the fit
    c = B.proj(C.pair("LCDM", d, e), S.RT) if model == "LCDM" else p            # LCDM control: one common halo
    state()
    return a, (p, s, c)


def heavy(model, le, x, delta, s, rel):
    state(x + delta, 2.0, s, rel)
    y = B.proj(C.single(model, 10**le), S.RT)
    state()
    return y


def _heavy_job(a):
    model, le, xs, ws, rel = a
    return (model, le), np.array([[sum(w * heavy(model, le, x, d, s, rel) for x, w in zip(xs, ws)) for s in (SG if model != "MOND" else (0.0,))] for d in DG])


def build(pool, rel="table", realistic=False, models=("LCDM", "MOND", "VCG")):
    """Tables P, S (log e, R) and D (log e, mass error, halo error, R)."""
    xs, wx = (B.R["mass_width_dex"] * B.X5, B.W5) if realistic else (np.array([0.0]), np.array([1.0]))
    ds = (100.0, 150.0, 200.0, 250.0, 300.0) if realistic else (D0,)
    wd = np.array(ds) ** 0.3 / np.sum(np.array(ds) ** 0.3)
    grid = lambda m: LEG if m != "LCDM" else LEG[IE:IE + 1]  # noqa: E731
    jobs = [(m, float(le), float(x), d, rel) for m in models for le in grid(m) for x in xs for d in ds]
    q = dict(pool.imap_unordered(_pair_job, jobs, chunksize=4))
    h = dict(pool.imap_unordered(_heavy_job, [(m, float(le), xs, wx, rel) for m in models for le in grid(m)], chunksize=1))
    out = {}
    for m in models:
        a = [[sum(u * v * q[(m, float(le), float(x), d, rel)][i] for x, u in zip(xs, wx) for d, v in zip(ds, wd)) for le in grid(m)] for i in range(3)]
        out[m] = {"P": np.array(a[0]), "S": np.array(a[1]), "common": np.array(a[2]), "D": np.array([h[(m, float(le))] for le in grid(m)])}
    return out


# --- numbers of lenses, Eddington bias -----------------------------------------------------------------------------------------------------------

def _counts():
    e, n = np.array(M16["bin_edges"]), np.array(M16["n_blue"][:-1], float)
    return 0.5 * (e[1:] + e[:-1]), np.log(n / np.diff(e))


def lenses():
    """Blue isolated galaxies in a bin of 0.2 dex: share of the counts of Mandelbaum et al., applied to the isolated sample of Li et al."""
    x, y = _counts()
    tot, half = sum(M16["n_blue"]) + sum(M16["n_red"]), 0.5 * R["mass_bin_dex"]
    o = {}
    for k, m in (("single", MB0), ("heavy", 2 * MB0)):
        c = float(S.lms_of_mgal(math.log10(m)))
        g = np.linspace(c - half, c + half, 401)
        n = np.exp(np.interp(g, x, y))
        share = float(np.trapezoid(n, g)) / tot
        slope = float((np.interp(c + half, x, y) - np.interp(c - half, x, y)) / (2 * half))
        o[k] = {"log10_mstar": c, "share": share, "now": share * P28["pairs"]["isolated_singles_now"], "eddington_shift_dex": R["stellar_mass_error_dex"] ** 2 * slope}   # Tweedie: sigma^2 dln n / dx
    b, r = M16["n_blue"], M16["n_red"]
    o["blue_fraction_11.0_11.2"] = b[3] / (b[3] + r[3])
    o["differential_eddington_dex"] = o["heavy"]["eddington_shift_dex"] - o["single"]["eddington_shift_dex"]
    return o


# --- significance ----------------------------------------------------------------------------------------------------------------------------------

class Stacks:
    """Parameters (unit Gaussians): external field, share of false pairs, mass error of the heavy galaxy, its halo error, LCDM pair halo."""

    def __init__(self, tab, n, f0, use="PD", gain=1.0, mass=None, halo=None, q=None, e_sigma=None, floor=None, common=False):
        d = S.data_b("clean1", *P28["power"]["range_kpc"])
        self.lr = np.log(d["R"])
        self.C = d["C"] * T.LE["base"]["n_lenses"] / gain
        self.n, self.f0, self.use = n, f0, use
        self.mass = NUI["mass_dex"] if mass is None else mass
        self.halo = NUI["halo_dex"] if halo is None else halo
        self.q = NUI["lcdm_pair"] if q is None else q
        self.es = NUI["log10_e_sigma"] if e_sigma is None else e_sigma
        self.floor = NUI["floor"] if floor is None else floor
        self.c = np.exp(-np.abs(np.subtract.outer(self.lr, self.lr)) / T.LE["floor"]["correlation_ln_r"])
        i = np.clip(np.searchsorted(S.LRT, self.lr) - 1, 0, len(S.LRT) - 2)
        u = (self.lr - S.LRT[i]) / (S.LRT[i + 1] - S.LRT[i])
        at = lambda a: a[..., i] * (1 - u) + a[..., i + 1] * u  # noqa: E731
        self.t = {m: {k: at(v[k]) for k in ("P", "S", "D", "common")} for m, v in tab.items()}
        self.common = common

    def stacks(self, name, x):
        t = self.t[name]
        if name == "LCDM":
            P, S_, D = t["common" if self.common else "P"][0] * (self.q[0] + self.q[1] * x[4]), t["S"][0], t["D"][0]
        else:
            j, v = _cell(LEG, math.log10(E0) + self.es * x[0])
            P, S_, D = ((1 - v) * t[k][j] + v * t[k][j + 1] for k in ("P", "S", "D"))
        a, u = _cell(DG, self.mass * x[2])
        D = (1 - u) * D[a] + u * D[a + 1]
        if len(D) > 1:
            b, w = _cell(SG, self.halo * x[3])
            D = (1 - w) * D[b] + w * D[b + 1]
        else:
            D = D[0]
        f = np.clip(self.f0 + NUI["false_sigma"] * x[1], 0, 1)
        return (1 - f) * P + f * S_, S_, D

    def vector(self, st):
        P, S_, D = st
        return np.concatenate([P / {"D": D, "S": S_}[k] for k in {"PD": "D", "PS": "S", "both": "DS"}[self.use]])

    def cov(self, st):
        P, S_, D = st
        den = [{"D": (D, 1 / self.n["heavy"]), "S": (S_, 4 / self.n["single"])}[k] for k in {"PD": "D", "PS": "S", "both": "DS"}[self.use]]
        k = len(P)
        V = np.zeros((k * len(den),) * 2)
        for i, (a, na) in enumerate(den):
            for j, (b, _) in enumerate(den):
                x = self.C / self.n["pairs"] / np.outer(a, b)
                if i == j:
                    r = np.outer(P / a, P / a)
                    x = x + r * self.C * na / np.outer(a, a) + self.floor**2 * r * self.c
                V[i * k:(i + 1) * k, j * k:(j + 1) * k] = x
        return V

    def z(self, truth, wrong, detail=False):
        st = self.stacks(truth, np.zeros(5))
        y, w = self.vector(st), np.linalg.inv(np.linalg.cholesky(self.cov(st)))
        f = lambda x: np.r_[w @ (y - self.vector(self.stacks(wrong, x))), x]  # noqa: E731
        best = min((least_squares(f, (a, 0, b, 0, 0), diff_step=1e-3, x_scale=0.5, bounds=(-5.9, 5.9)) for a in ((-2, -0.5, 0.5, 1.5, 3) if wrong != "LCDM" else (0,)) for b in (-1.5, 0.1, 1.5)), key=lambda q: q.cost)
        z = math.sqrt(2 * best.cost)
        return {"Z": z, "pulls": dict(zip(("field", "false_pairs", "mass", "halo", "pair_halo"), best.x.tolist()))} if detail else z

    def both(self, a, b):
        x = {f"{a}_true": self.z(a, b), f"{b}_true": self.z(b, a)}
        return {**x, "min": min(x.values())}


def _cell(g, x):
    x = min(max(x, g[0]), g[-1])
    i = min(int((x - g[0]) / (g[1] - g[0])), len(g) - 2)
    return i, (x - g[i]) / (g[1] - g[0])


PAIRS = (("MOND", "LCDM"), ("VCG", "LCDM"), ("VCG", "MOND"))


def powers(tab, n, f0, pairs=PAIRS, uses=("PD", "PS", "both"), **k):
    return {u: {f"{a}_vs_{b}": Stacks(tab, n, f0, u, **k).both(a, b) for a, b in pairs} for u in uses}


# --- runs ----------------------------------------------------------------------------------------------------------------------------------------------

def ratios(tab, f0, r=(200, 300, 400, 500, 600, 700)):
    at = lambda y: {str(x): float(np.interp(math.log(x), S.LRT, y)) for x in r}  # noqa: E731
    o = {}
    for m, t in tab.items():
        i, d, s = (0 if m == "LCDM" else IE), D00, len(SG) // 2
        D = t["D"][i][d][s if t["D"].shape[2] > 1 else 0]
        o[m] = {"true": at(t["P"][i] / D), "observed": at(((1 - f0) * t["P"][i] + f0 * t["S"][i]) / D), "false_pairs_alone": at(t["S"][i] / D)}
        if m == "LCDM":
            o[m]["common_halo"] = at(t["common"][i] / D)
    return o


def checks():
    with open(os.path.join(BASE, "results", "tour28_controles_apres_coup_v78.json"), encoding="utf-8") as fh:
        a = json.load(fh)["against_one_galaxy_twice_as_heavy"]
    with mp.get_context("fork").Pool(2) as pool:
        t = build(pool)
    q = ratios(t, 0.0, (200, 300, 500, 700))
    o = {"ratio_over_script_79": {m: [q[m]["common_halo" if m == "LCDM" else "true"][k] / a[m][k] for k in ("200", "300", "500", "700")] for m in q}}
    n = {"pairs": 1e7, "single": 2e7, "heavy": 1.5e7}
    x = Stacks(t, n, 0.17, "both", floor=0.0)
    st = x.stacks("MOND", np.zeros(5))
    rng, L = np.random.default_rng(79), np.linalg.cholesky(x.C)
    k, N = len(x.lr), 40000
    e = [rng.standard_normal((N, k)) @ L.T * math.sqrt(v) for v in (1 / n["pairs"], 4 / n["single"], 1 / n["heavy"])]
    p, s, d = (a_ + b_ for a_, b_ in zip(st, e))
    V = np.cov(np.hstack([p / d, p / s]).T)
    W = np.linalg.inv(np.linalg.cholesky(x.cov(st)))
    ev = np.linalg.eigvalsh(W @ V @ W.T)
    o["covariance_monte_carlo_eigenvalues"] = [float(ev[0]), float(ev[-1])]
    o["same_model_gives_zero"] = {m: Stacks(t, n, 0.17, "both").z(m, m) for m in t}
    # closed form: point masses, Newton: a mass error shifts P / D by exactly that factor
    y = np.array([1.0]) * 10**-0.1
    o["newton_mass_shift"] = float(y[0] * B.proj(MB0 * 2 * 10**0.1 + 0 * S.RG, np.array([300.0]))[0] / B.proj(MB0 * 2 + 0 * S.RG, np.array([300.0]))[0])
    o["table_interpolation_heavy_over_exact"] = {m: float(np.max(np.abs((0.5 * (t[m]["D"][0][D00 + 1][0 if m == "MOND" else 3] + t[m]["D"][0][D00][0 if m == "MOND" else 3])) / heavy(m, LEG[0] if m != "LCDM" else LEG[IE], 0.0, 0.5 * DG[D00 + 1], 0.0, "table") - 1)[(S.RT > 150) & (S.RT < 800)])) for m in t}
    a_, b_, sa, c2 = _line()
    o["line"] = {"slope": a_, "slope_error": sa, "chi2_3_dof": c2}
    o["grid_reference"] = [float(LEG[IE]), float(DG[D00]), float(SG[3])]
    return o


def main():
    if "checks" in sys.argv:
        o = checks()
        with open(OUT_C, "w", encoding="utf-8") as fh:
            json.dump(o, fh, indent=1)
        print(json.dumps(o, indent=1))
        return
    L, f0 = lenses(), C.projection(300.0)["false"]
    n = {"pairs": C.counts()["now"], "single": L["single"]["now"], "heavy": L["heavy"]["now"]}
    g = T.source_gain() * P28["power"]["pairs_gain_rubin"]
    inf = {k: 1e13 for k in n}
    ML = PAIRS[:1]
    with mp.get_context("fork").Pool(2) as pool:
        t = build(pool)
        rel = {k: build(pool, k, models=("LCDM",)) for k in ("line", "moster")}
        real = build(pool, realistic=True)
    o = {"script": "scripts/80_tour29_paire_ou_double_v79.py", "lenses": {**n, **L}, "false_pairs": f0, "ratios": ratios(t, f0), "ratios_realistic": ratios(real, f0)}
    o["relations"] = {k: {"halo_ratio": 10 ** (halo_mass(L["heavy"]["log10_mstar"], k) - halo_mass(LMS0, k)), "log10_m200": [halo_mass(LMS0, k), halo_mass(L["heavy"]["log10_mstar"], k)],
                          "ratios": ratios({**({"LCDM": t["LCDM"]} if k == "table" else rel[k])}, f0)["LCDM"]} for k in ("table", "line", "moster")}
    p = {"now": powers(t, n, f0), "rubin": powers(t, n, f0, gain=g), "infinite": powers(t, inf, f0, gain=g)}
    p["now_6500_pairs"], p["rubin_6500_pairs"] = powers(t, {**n, "pairs": R["pairs_control"]}, f0), powers(t, {**n, "pairs": R["pairs_control"]}, f0, gain=g)
    for m in NUI["mass_dex_controls"]:
        p[f"rubin_mass_{m}"] = powers(t, n, f0, ML, gain=g, mass=m or 1e-6)
    p["rubin_field_known"] = powers(t, n, f0, ML, gain=g, e_sigma=1e-6)
    p["rubin_common_halo"] = powers(t, n, f0, ML, gain=g, common=True)
    for k in rel:
        u = {"MOND": t["MOND"], **rel[k]}
        p[f"now_{k}"], p[f"rubin_{k}"] = powers(u, n, f0, ML), powers(u, n, f0, ML, gain=g)
    p["now_realistic"], p["rubin_realistic"] = powers(real, n, f0), powers(real, n, f0, gain=g)
    o["power"] = p
    o["pulls_rubin"] = {f"{u}/{a}_true": Stacks(t, n, f0, u, gain=g).z(a, b, True) for u in ("PD", "PS", "both") for a, b in (("LCDM", "MOND"), ("MOND", "LCDM"))}
    r = S.RT
    o["curves"] = {"r_kpc": r.tolist(), **{m: (t[m]["P"][0 if m == "LCDM" else IE] / t[m]["D"][0 if m == "LCDM" else IE][D00][0 if m == "MOND" else 3]).tolist() for m in t}}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    print(json.dumps({k: v for k, v in o.items() if k != "curves"}, indent=1))


if __name__ == "__main__":
    main()
