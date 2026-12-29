#!/usr/bin/env python3
"""Note V89, tour 39, volet C : les lois du vide face à SPARC, un seul réglage par loi.

    python scripts/102_tour39_sparc_v89.py checks     # galaxies fictives : la bonne loi est-elle retrouvée ? Vitesses observées non lues
    python scripts/102_tour39_sparc_v89.py            # environ 15 min
Sorties : results/tour39_sparc_checks_v89.json et results/tour39_sparc_v89.json

Par galaxie : log Upsilon (disque, bulbe), distance, inclinaison, chacun avec son erreur. Commun à toutes : le réglage de la loi, une
dispersion s et des résidus corrélés t exp(-dr / 2 R_d). -2 ln L au maximum. Officiel : famille de Gemini, a_Lambda fixé, n libre.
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

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour39_sparc_v89.json")
OUT_C = os.path.join(BASE, "results", "tour39_sparc_checks_v89.json")
_s = importlib.util.spec_from_file_location("t101", os.path.join(BASE, "scripts", "101_tour39_vide_v89.py"))
V = importlib.util.module_from_spec(_s)
_s.loader.exec_module(V)
S = V.Q["sparc"]
AL = V.A_LAMBDA / 1e-10                                                       # 1e-10 m/s^2
CONV = 1e6 / 3.0857e19 / 1e-10
LN10 = math.log(10)
X = np.geomspace(1e-7, 1e7, 40001)
LX = np.log(X)


def mu2d(x):
    s = np.sqrt(2 * x)
    return x * (1 - (1 + s) * np.exp(-s))


_T = {k: np.log(V.gn_law(k, X)) for k in ("family1", "family2", "family4", "mcgaugh")}
_T["mu2d"] = np.log(mu2d(X))
LAWS = {"mcgaugh": ("mcgaugh", 1.2), "mu2d": ("mu2d", 0.8), "milgrom1999": ("family1", 1.0), "standard": ("family2", 1.2), "n4": ("family4", 1.2), "vacuum": (None, 6.0)}


def ln_a(law, par, lg):
    """ln of the true acceleration for ln g_bar (both in 1e-10 m/s^2)."""
    if law == "vacuum":                                                       # a_Lambda from dark energy, n free
        return math.log(AL) + np.interp(lg - math.log(AL), np.log(V.gn_family(X, par)), LX)
    return math.log(par) + np.interp(lg - math.log(par), _T[LAWS[law][0]], LX)


def load():
    meta = {}
    with open(os.path.join(BASE, "data", "sparc", "SPARC_Lelli2016c.mrt"), encoding="utf-8") as fh:
        for ln in fh.read().split("\n")[98:]:
            p = ln.split()
            if len(p) > 17:
                meta[p[0]] = [float(x) for x in p[1:18]]
    out = []
    for n, m in sorted(meta.items()):
        fn = os.path.join(BASE, "data", "sparc", f"{n}_rotmod.dat")
        if m[16] > S["quality_max"] or m[4] < S["inclination_min"] or not os.path.exists(fn):
            continue
        d = np.loadtxt(fn, comments="#", ndmin=2)
        d = d[(d[:, 1] > 0) & (d[:, 2] > 0)]
        gas = d[:, 3] * abs(d[:, 3])
        k = gas + S["upsilon_disk"] * d[:, 4] ** 2 + S["upsilon_bulge"] * d[:, 5] ** 2 > 0
        d, gas = d[k], gas[k]
        if len(d) < 5:
            continue
        r = d[:, 0]
        rd = max(m[10], 0.1)
        out.append({"name": n, "method": int(m[3]), "r": r, "lg": np.log(d[:, 1] ** 2 / r * CONV), "e2": (2 * d[:, 2] / d[:, 1]) ** 2, "gas": gas / r * CONV, "disk": d[:, 4] ** 2 / r * CONV, "bul": d[:, 5] ** 2 / r * CONV,
                    "eD": m[2] / m[1], "inc": math.radians(m[4]), "ei": math.radians(max(m[5], 0.5)), "K": np.exp(-abs(r[:, None] - r[None]) / (S["k_rd"] * rd))})
    return out


def model(g, th, law, par):
    gb = g["gas"] + S["upsilon_disk"] * np.exp(th[0] * S["upsilon_dex"] * LN10) * g["disk"] + S["upsilon_bulge"] * np.exp(th[1] * S["upsilon_dex"] * LN10) * g["bul"]
    i = min(g["inc"] + th[3] * g["ei"], math.pi / 2)
    return ln_a(law, par, np.log(np.maximum(gb, 1e-6))) + th[2] * g["eD"] + 2 * math.log(math.sin(i) / math.sin(g["inc"]))


def one(g, law, par, s, t, y=None, nuis=True):
    """Profile -2 ln L of one galaxy over its four nuisances (Gauss-Newton with step control)."""
    y = g["lg"] if y is None else y
    L = np.linalg.cholesky(np.diag(g["e2"] + s * s) + t * t * g["K"])
    ld = 2 * float(np.sum(np.log(np.diag(L))))
    W = np.linalg.inv(L)
    f = lambda th: np.r_[W @ (y - model(g, th, law, par)), th]                # noqa: E731
    th = np.zeros(4)
    r = f(th)
    c = float(r @ r)
    if nuis:
        for _ in range(12):
            J = np.array([(f(th + h) - r) / 1e-3 for h in np.eye(4) * 1e-3]).T
            d = -np.linalg.lstsq(J, r, rcond=None)[0]
            q = 1.0
            while q > 0.05:
                r2 = f(th + q * d)
                c2 = float(r2 @ r2)
                if c2 < c:
                    break
                q /= 2
            else:
                break
            gain, th, r, c = c - c2, th + q * d, r2, c2
            if gain < 1e-6:
                break
    return c + ld, c, th


GAL = None


def total(law, par, s, t, ys=None):
    return sum(one(g, law, par, s, t, None if ys is None else ys[i])[0] for i, g in enumerate(GAL))


def fit(a):
    law, ys = a
    p0 = LAWS[law][1]
    f = lambda q: total(law, math.exp(np.clip(q[0], -4, 4)), math.exp(np.clip(q[1], -8, 0)), math.exp(np.clip(q[2], -8, 0)), ys)    # noqa: E731
    r = minimize(f, [math.log(p0), math.log(0.05), math.log(0.12)], method="Nelder-Mead", options={"xatol": 2e-3, "fatol": 0.02, "maxiter": 260, "initial_simplex": [[math.log(p0), -3, -2.1], [math.log(p0) + 0.25, -3, -2.1], [math.log(p0), -2.4, -2.1], [math.log(p0), -3, -1.6]]})
    par, s, t = (math.exp(x) for x in r.x)
    return law, {"m2lnL": float(r.fun), "parameter": par, "s": s, "t": t, "evals": int(r.nfev), "per_galaxy": [one(g, law, par, s, t, None if ys is None else ys[i])[0] for i, g in enumerate(GAL)]}


def reduced(law):
    """Independent published errors only, no extra scatter : chi^2 per degree of freedom, parameter free."""
    f = lambda q: sum(one(g, law, math.exp(q[0]), 0.0, 0.0)[1] for g in GAL)      # noqa: E731
    r = minimize(f, [math.log(LAWS[law][1])], method="Nelder-Mead", options={"xatol": 3e-3, "fatol": 0.5, "maxiter": 40})
    n = sum(len(g["r"]) for g in GAL)
    return law, {"parameter": math.exp(r.x[0]), "chi2": float(r.fun), "chi2_reduced": float(r.fun / (n - 1))}


def fixed_own():
    """Milgrom 1999 as written : a0 = 2 a_Lambda, nothing free but the scatter."""
    f = lambda q: total("milgrom1999", 2 * AL, math.exp(q[0]), math.exp(q[1]))    # noqa: E731
    r = minimize(f, [-3, -1.5], method="Nelder-Mead", options={"xatol": 0.01, "fatol": 0.1, "maxiter": 80})
    return {"m2lnL": float(r.fun), "s": math.exp(r.x[0]), "t": math.exp(r.x[1])}


def ursa(par):
    """Outer points (g_bar < 0.1 a0) : mean residual to McGaugh, Ursa Major cluster against the rest. No nuisance fitted."""
    a, b = [], []
    for g in GAL:
        gb = g["gas"] + S["upsilon_disk"] * g["disk"] + S["upsilon_bulge"] * g["bul"]
        k = gb < 0.12
        if k.sum() >= 2:
            (a if g["method"] == 4 else b).append(float(np.mean((g["lg"] - ln_a("mcgaugh", par, np.log(gb)))[k])) / LN10)
    a, b = np.array(a), np.array(b)
    e = math.hypot(a.std(ddof=1) / math.sqrt(len(a)), b.std(ddof=1) / math.sqrt(len(b)))
    return {"n_ursa_major": len(a), "n_others": len(b), "mean_dex": [float(a.mean()), float(b.mean())], "difference_dex": float(a.mean() - b.mean()), "sigma": float((a.mean() - b.mean()) / e)}


def fake(law, par, seed):
    rng = np.random.default_rng(seed)
    out = []
    for g in GAL:
        th = rng.standard_normal(4)
        C = np.diag(g["e2"] + 0.05**2) + 0.12**2 * g["K"]
        out.append(model(g, th, law, par) + np.linalg.cholesky(C) @ rng.standard_normal(len(g["r"])))
    return out


def start():
    global GAL
    GAL = load()


def main(kind):
    start()
    o = {"script": "scripts/102_tour39_sparc_v89.py", "galaxies": len(GAL), "points": int(sum(len(g["r"]) for g in GAL)), "a_lambda": AL}
    with mp.get_context("fork").Pool(2) as p:
        if kind == "checks":
            jobs = []
            for law, par in (("mcgaugh", 1.2), ("vacuum", 6.0)):
                for seed in (1, 2):
                    y = fake(law, par, seed)
                    jobs += [(m, y) for m in ("mcgaugh", "vacuum")]
            r = p.map(fit, jobs, chunksize=1)
            o["fakes"] = [{"truth": t, "seed": s, "delta_vacuum_minus_mcgaugh": r[4 * i + 2 * j + 1][1]["m2lnL"] - r[4 * i + 2 * j][1]["m2lnL"], "parameters": [r[4 * i + 2 * j][1]["parameter"], r[4 * i + 2 * j + 1][1]["parameter"]]} for i, t in enumerate(("mcgaugh", "vacuum")) for j, s in enumerate((1, 2))]
            return o
        f = dict(p.map(fit, [(k, None) for k in LAWS], chunksize=1))
        c = dict(p.map(reduced, list(LAWS), chunksize=1))
    ref = np.array(f["mcgaugh"]["per_galaxy"])
    rng = np.random.default_rng(39)
    w = rng.multinomial(len(ref), np.full(len(ref), 1 / len(ref)), S["bootstrap"])
    o["fits"], o["reduced"] = {}, c
    for k, v in f.items():
        d = np.array(v.pop("per_galaxy")) - ref
        b = w @ d
        o["fits"][k] = {**v, "delta_vs_mcgaugh": v["m2lnL"] - f["mcgaugh"]["m2lnL"], "interval_95": np.percentile(b, (2.5, 97.5)).tolist(), "galaxies_better": int((d < 0).sum())}
        if k == "vacuum":
            n = v["parameter"]
            u = np.geomspace(1e-2, 1e2, 20001)
            m = V.gn_family(u, n) / u
            o["fits"][k].update(a0=2 * AL / n, max_mu=float(m.max()), at_a=float(u[int(np.argmax(m))] * AL))
    o["milgrom1999_as_written"] = fixed_own()
    o["milgrom1999_as_written"]["delta_vs_mcgaugh"] = o["milgrom1999_as_written"]["m2lnL"] - o["fits"]["mcgaugh"]["m2lnL"]
    o["ursa_major"] = ursa(o["fits"]["mcgaugh"]["parameter"])
    d = o["fits"]["vacuum"]
    o["official_failure"] = bool(d["delta_vs_mcgaugh"] > S["fail"] and d["interval_95"][0] > 0)
    return o


if __name__ == "__main__":
    kind = "checks" if sys.argv[1:] == ["checks"] else "run"
    res, fn = main(kind), OUT_C if kind == "checks" else OUT
    with open(fn, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))
