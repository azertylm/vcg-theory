#!/usr/bin/env python3
"""Note V83, tour 33 : pourquoi les halos paraissent-ils si peu concentrés dans KiDS ? Fuite de l'isolement, gaz expulsé, voisinage.

    python scripts/89_tour33_concentration_v83.py checks    # unité de DESI, fuite, voisinage, données fictives : aucun signal de KiDS n'est lu
    python scripts/89_tour33_concentration_v83.py           # les trois corrections, le duel et les contrôles prévus
Sorties : results/tour33_controles_v83.json et results/tour33_concentration_v83.json

Prolonge le modèle du tour 32 (script 87). La fuite est le rapport des profils « redshifts brouillés / vrais redshifts » de Li et al. 2026.
Le contrôle d'unité demande colossus (pip install colossus).
"""
import importlib.util
import json
import math
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour33_concentration_v83.json")
OUT_C = os.path.join(BASE, "results", "tour33_controles_v83.json")
_s = importlib.util.spec_from_file_location("ga87", os.path.join(BASE, "scripts", "87_tour32_gaz_chaud_v82.py"))
W = importlib.util.module_from_spec(_s)
sys.modules["ga87"] = W
_s.loader.exec_module(W)
P, S, R = W.P, W.S, W.R
Q = S.LIT["round33"]
PIV = Q["leakage"]["pivot_kpc"]
WIDE = Q["wide_concentration_dex"]
NAMES = ("LCDM", "VCG", "MOND")


# --- data of Li et al. 2026 -------------------------------------------------------------------------------------------------------------------

def li(sample, lo=None, hi=None):
    """One stacked profile in the format of round 31 ; the covariance includes the Hartlap factor."""
    d = S.data_b(sample, lo or R["range_kpc"][0], hi or R["range_kpc"][1])
    lms = Q["leakage"]["lms"]
    c = {"R": d["R"], "lms": lms, "lmb": lms + math.log10(1 + float(S.f_cold(lms))), "fsat": 0.0}
    return {"name": "li", "curves": [c], "y": d["y"], "C": np.linalg.inv(d["P"]), "z": 0.2, "env": Q["environment_range"]}


def leakage(form="mult"):
    """Power law for noisy = spec x exp(a + b ln(R/200)), or noisy = spec + a (R/200)^b ; errors of the two samples taken as independent."""
    s, n = li("injection_spec"), li("injection_noisy")
    x = np.log(s["curves"][0]["R"] / PIV)

    def f(p):
        if form == "mult":
            r = np.exp(p[0] + p[1] * x)
            d, V = n["y"] - r * s["y"], n["C"] + r[:, None] * s["C"] * r
        else:
            d, V = n["y"] - s["y"] - p[0] * np.exp(p[1] * x), n["C"] + s["C"]
        return 0.5 * float(d @ np.linalg.solve(V, d)) + 0.5 * float(np.linalg.slogdet(V)[1])

    def g(p):
        r = np.exp(p[0] + p[1] * x) if form == "mult" else np.ones_like(x)
        d = n["y"] - r * s["y"] if form == "mult" else n["y"] - s["y"] - p[0] * np.exp(p[1] * x)
        return float(d @ np.linalg.solve(n["C"] + r[:, None] * s["C"] * r, d))
    m = min((minimize(f, p0, method="Nelder-Mead", options={"xatol": 1e-5, "fatol": 1e-7, "maxiter": 4000}) for p0 in ((0.1, 0.1), (0.5, 0.5), (1.0, -0.5), (2.0, 0.0))), key=lambda r: r.fun).x
    h = 1e-3 * np.array([1.0, 1.0])
    H = np.array([[(f(m + h * (np.eye(2)[i] + np.eye(2)[j])) - f(m + h * (np.eye(2)[i] - np.eye(2)[j])) - f(m - h * (np.eye(2)[i] - np.eye(2)[j])) + f(m - h * (np.eye(2)[i] + np.eye(2)[j]))) / (4 * h[i] * h[j]) for j in range(2)] for i in range(2)])
    V = np.linalg.inv(H)
    return {"form": form, "mean": m.tolist(), "cov": V.tolist(), "chi2": g(m), "chi2_no_leak": g(np.array([0.0, 0.0])), "n": len(x)}


# --- model --------------------------------------------------------------------------------------------------------------------------------------

class Fit(W.Fit):
    """Model of round 32, with the leakage, a measured environment, a chosen width for the concentration, and the published convention of DESI."""

    def __init__(self, name, d, leak=None, env_prior=None, conc=None, fixed_conv=False, **k):
        super().__init__(name, d, **k)
        self.leak, self.ep, self.cw, self.fc = leak, env_prior, conc, fixed_conv
        if leak:
            self.L = np.linalg.cholesky(np.array(leak["cov"]))
            self.p += ["leak1", "leak2"]

    def values(self, u):
        o = super().values(u)
        u = np.atleast_2d(u)
        if self.ep:
            o["env"] = self.ep[0] + self.ep[1] * u[:, self.p.index("env")]
        if self.cw and "conc" in o:
            o["conc"] = self.cw * u[:, self.p.index("conc")]
        if self.fc:
            o["conv"] = np.zeros(len(u))
        if self.leak:
            i = self.p.index("leak1")
            v = np.array(self.leak["mean"]) + u[:, i:i + 2] @ self.L.T
            o["leak1"], o["leak2"] = v[:, 0], v[:, 1]
        return o

    def curve(self, i, o, dm=0.0):
        y = super().curve(i, o, dm)
        if self.leak:
            x = np.log(self.d["curves"][i]["R"] / PIV)[None]
            a, b = o["leak1"][:, None], o["leak2"][:, None]
            y = y * np.exp(a + b * x) if self.leak["form"] == "mult" else y + a * np.exp(b * x)
        return y


def nested(f, seed=8, nlive=500):
    import dynesty
    s = dynesty.NestedSampler(lambda u: float(f.loglike(u)[0]), lambda x: norm.ppf(np.clip(x, 1e-12, 1 - 1e-12)), len(f.p), nlive=nlive, sample="rwalk", rstate=np.random.default_rng(seed))
    s.run_nested(dlogz=0.1, print_progress=False)
    r = s.results
    w = np.exp(r.logwt - r.logz[-1])
    w /= w.sum()
    return {"lnZ": float(r.logz[-1]), "err": float(r.logzerr[-1]), "posterior": {q: [float(w @ v), float(np.sqrt(w @ (v - w @ v) ** 2))] for q, v in f.values(r.samples).items()}}


def isolated_environment(a):
    """Environment amplitude of the truly isolated sample, with the same model and the same options."""
    n, expelled, conc = a
    r = Fit(n, li("injection_spec"), expelled=expelled, conc=conc).fit(n=8000, polish=4)
    return a, {"env": r["posterior"]["env"], "chi2_per_n": r["chi2_per_n"], "ess": r["ess"], "conc": r["posterior"].get("conc")}


# --- runs -------------------------------------------------------------------------------------------------------------------------------------------

def common(d):
    lo, hi = Q["common_masses"]
    return W.P86.subset(d, lambda q: lo <= q["lmb"] <= hi)


def build(name, lab, conc, aux):
    """One labelled analysis."""
    lo, hi = R["range_kpc"]
    ex = lab.split("+")[0] in ("gas", "all", "desi_gas") and name == "LCDM"
    if lab.startswith("desi"):
        d = P.desi(lo, hi)
        if lab != "desi_convention_12":
            d = common(d)
        return Fit(name, d, expelled=ex, conc=conc, fixed_conv="convention" in lab)
    hi = R["control_range_kpc"][1] if "inner" in lab else hi
    d = P.kids(lo, hi)
    if "nolight" in lab:
        d = W.P86.subset(d, lambda q: q["lmb"] > 10.3)
    base = lab.split("+")[0]
    leak = aux["leak"]["add" if "additive" in lab else "mult"] if base in ("leak", "all") else None
    ep = aux["env"][f"{name}|{ex}|{conc}"]["env"] if base in ("env", "all") and "freeenv" not in lab else None
    k = {"scatter": 0.30} if "scatter" in lab else {}
    if "freeenv" in lab:
        k["env"] = Q["environment_range"]
    return Fit(name, d, leak=leak, env_prior=ep, conc=conc, expelled=ex, **k)


STEPS = ("raw", "leak", "gas", "env", "all")
CONTROLS = ("all+inner", "all+additive", "all+scatter", "all+nolight", "all+freeenv")
DESI = ("desi_raw", "desi_gas", "desi_convention")
_AUX = {}


def job(a):
    kind, n, lab, conc = a
    f = build(n, lab, conc, _AUX)
    if kind == "nested":
        return a, nested(f)
    r = f.fit(n=8000, polish=5)
    c, l = f.chi2(np.zeros((1, len(f.p))))
    r["chi2_fixed_per_n"] = float(c[0]) / len(f.d["y"])
    return a, r


def anomaly(p):
    m, s = p
    return {"dex": m, "err": s, "sigma": abs(m) / s, "is_anomaly": bool(abs(m) > Q["anomaly"]["dex"] and abs(m) / s >= Q["anomaly"]["sigma"])}


def verdict(o):
    m, v, w, x = o["duel"]["d_LM"], o["duel"]["d_LV"], o["duel"]["d_VM"], o["residual"]["narrow"]["is_anomaly"]
    if not x:
        c = "4" if m <= -2 else "3" if m < 2 else "1" if v > -2 else "2"
    else:
        c = "5" if m <= -2 and w < 2 else "6" if v <= -2 and w >= 2 else "7"
    y = x and o["residual"]["wide"]["is_anomaly"]
    z = not x and not o["residual"]["wide"]["is_anomaly"]
    mine = "resolved" if z and m >= 2 else "VCG" if y and v <= -2 and w >= 2 else "MOND" if y and m <= -2 else "unchanged"
    return {"case": c, "mine": mine}


def auxiliaries(pool):
    env = [("LCDM", x, c) for x in (False, True) for c in (None, WIDE)] + [("VCG", False, None), ("MOND", False, None)]
    e = dict(pool.map(isolated_environment, env, chunksize=1))
    return {"leak": {k: leakage(k) for k in ("mult", "add")}, "env": {"|".join(map(str, k)): v for k, v in e.items()}}


def unit_check():
    """Published central signal of DESI against NFW haloes of the published mean mass, in h Msun/pc^2 (comoving), weighted by the share of centrals."""
    from colossus.cosmology import cosmology
    from colossus.halo import concentration
    import warnings
    warnings.simplefilter("ignore")
    cosmology.setCosmology("shao", {"flat": True, "H0": 70, "Om0": 0.3, "Ob0": 0.045, "sigma8": 0.8, "ns": 0.96})
    t, q = Q["shao2026_table3"], R["desi"]
    z = np.load(P.FD)
    a = b = 0.0
    for i, p in enumerate(z["profiles"]):
        m = 10 ** t["log10_mh"][i]
        r2 = 1e3 * (3 * m / (800 * math.pi * 0.3 * 2.775e11)) ** (1 / 3)
        c = float(concentration.concentration(m, "200m", q["z_eff_over_zmax"] * q["z_max"][i], model="diemer19"))
        x = S.RG / r2 * c
        r = 1e3 * p[:, 0]
        k = (r > 30) & (r < 500)
        y = (1 - t["fsat"][i]) * (S.operator(r[k]) @ (m * (np.log1p(x) - x / (1 + x)) / (math.log1p(c) - c / (1 + c))))
        w = 1 / (0.5 * (p[k, 4] + p[k, 5])) ** 2
        a, b = a + float(np.sum(w * p[k, 3] * y)), b + float(np.sum(w * y * y))
    return {"ratio": a / b, "err": b**-0.5, "expected_if_h_units": 1.0, "expected_if_no_h": 0.7}


def fake(a):
    """Noise-free LCDM signals with a normal concentration, read by the uncorrected model on the KiDS grid (the observed KiDS signals are replaced)."""
    lab, conc = a
    e = _AUX["env"]["LCDM|False|None"]["env"][0]
    d = P.kids(*R["range_kpc"])
    G = Fit("LCDM", d, leak=_AUX["leak"]["mult"] if "leak" in lab else None, env_prior=(e if "isolated" in lab else 0.5, 1e-6))
    y = G.predict(np.zeros((1, len(G.p))))[0][0]
    return a, Fit("LCDM", {**d, "y": y}, conc=conc).fit(n=6000, polish=4)["posterior"]["conc"]


def checks():
    P.halo_grid(), P.X66.tables(), W.boost("MOND"), W.boost("mu2D")
    o = {"unit_of_desi": unit_check()}
    with mp.get_context("fork").Pool(2) as pool:
        _AUX.update(auxiliaries(pool))
    o.update(_AUX)
    m = _AUX["leak"]["mult"]["mean"]
    o["leak_factor"] = {str(r): math.exp(m[0] + m[1] * math.log(r / PIV)) for r in (50, 100, 200, 400, 800)}
    with mp.get_context("fork").Pool(2) as pool:
        q = dict(pool.map(fake, [(l, c) for l in ("average", "isolated", "average+leak", "isolated+leak") for c in (None, WIDE)], chunksize=1))
    o["apparent_concentration_of_a_normal_halo"] = {f"{l}|{'wide' if c else 'narrow'}": v for (l, c), v in q.items()}
    # the corrected model reads a normal concentration in its own synthetic data
    d = P.kids(*R["range_kpc"])
    G = Fit("LCDM", d, leak=_AUX["leak"]["mult"], env_prior=_AUX["env"]["LCDM|True|None"]["env"], expelled=True)
    y = G.predict(np.zeros((1, len(G.p))))[0][0]
    o["recovery"] = Fit("LCDM", {**d, "y": y}, leak=_AUX["leak"]["mult"], env_prior=_AUX["env"]["LCDM|True|None"]["env"], expelled=True, conc=WIDE).fit(n=6000, polish=4)["posterior"]["conc"]
    return o


def main():
    with open(OUT_C, encoding="utf-8") as fh:
        c = json.load(fh)
    _AUX.update({k: c[k] for k in ("leak", "env")})
    P.halo_grid(), P.X66.tables(), W.boost("MOND"), W.boost("mu2D")
    js = [("is", "LCDM", l, w) for l in STEPS + CONTROLS + DESI for w in (None, WIDE)]
    js += [("is", n, "all", None) for n in ("VCG", "MOND")] + [("is", n, "desi_convention_12", None) for n in NAMES] + [("nested", n, "all", None) for n in NAMES]
    with mp.get_context("fork").Pool(2) as pool:
        f = dict(pool.imap_unordered(job, js, chunksize=1))
    o = {"script": "scripts/89_tour33_concentration_v83.py"}
    g = lambda l, w=None: f[("is", "LCDM", l, w)]["posterior"]["conc"]  # noqa: E731
    o["concentration"] = {l: {"narrow": g(l), "wide": g(l, WIDE)} for l in STEPS + CONTROLS + DESI}
    o["shift"] = {k: {l: g(l, w)[0] - g("raw", w)[0] for l in STEPS[1:]} for k, w in (("narrow", None), ("wide", WIDE))}
    o["shift_desi_gas"] = {k: g("desi_gas", w)[0] - g("desi_raw", w)[0] for k, w in (("narrow", None), ("wide", WIDE))}
    o["residual"] = {k: anomaly(g("all", w)) for k, w in (("narrow", None), ("wide", WIDE))}
    z = {n: f[("nested", n, "all", None)]["lnZ"] for n in NAMES}
    o["duel"] = {"d_LM": z["LCDM"] - z["MOND"], "d_LV": z["LCDM"] - z["VCG"], "d_VM": z["VCG"] - z["MOND"]}
    o["chi2_fixed_per_n"] = {n: f[("is", n, "all", None)]["chi2_fixed_per_n"] for n in NAMES} | {"LCDM_raw": f[("is", "LCDM", "raw", None)]["chi2_fixed_per_n"]}
    y = {n: f[("is", n, "desi_convention_12", None)] for n in NAMES}
    o["desi_published_convention"] = {"d_LM": y["LCDM"]["lnZ"] - y["MOND"]["lnZ"], "d_LV": y["LCDM"]["lnZ"] - y["VCG"]["lnZ"], "chi2_per_n": {n: v["chi2_per_n"] for n, v in y.items()}}
    o["verdict"] = verdict(o)
    o["fits"] = {"|".join(map(str, k)): v for k, v in f.items()}
    return o


def show(o):
    for l, v in o["concentration"].items():
        print(f"{l:18s}", *(f"{k} {a[0]:+.3f} +- {a[1]:.3f}" for k, a in v.items()))
    for k in ("shift", "shift_desi_gas", "residual", "duel", "chi2_fixed_per_n", "desi_published_convention", "verdict"):
        print(k, json.dumps(o[k]))
    for k, v in o["fits"].items():
        print(k, round(v["lnZ"], 2), "ess", round(v.get("ess", 0)), "chi2/N", round(v.get("chi2_per_n", 0), 2), {a: (round(b[0], 2), round(b[1], 2)) for a, b in v["posterior"].items()})


if __name__ == "__main__":
    if sys.argv[1:] == ["checks"]:
        res, f = checks(), OUT_C
        print(json.dumps(res, indent=1))
    else:
        res, f = main(), OUT
        show(res)
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
