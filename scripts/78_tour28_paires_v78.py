#!/usr/bin/env python3
"""Note V78, tour 28 : un et un font-ils deux ? Lentillage de deux spirales voisines contre la somme de deux spirales seules.

    python scripts/78_tour28_paires_v78.py checks    # contrôles, sans les rapports Q du protocole
    python scripts/78_tour28_paires_v78.py           # environ 5 min
Sorties : results/tour28_controles_v78.json et results/tour28_paires_v78.json

Q(R) = Delta Sigma autour du milieu de la paire / somme des Delta Sigma des deux galaxies seules, décentrées de d/2. Moyenne sur les orientations :
une masse sphérique moyenne suffit, M(<r) autour du milieu, tirée du flux de g à travers la sphère.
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
from scipy.special import ellipe, ellipk
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour28_paires_v78.json")
OUT_C = os.path.join(BASE, "results", "tour28_controles_v78.json")
_s = importlib.util.spec_from_file_location("en76b", os.path.join(BASE, "scripts", "76_tour27_energie_bulle_v44.py"))
E = importlib.util.module_from_spec(_s)
_s.loader.exec_module(E)
B, S, T, M = E.B, E.S, E.B.T, E.B.M
G, RG, LG, GD = S.G, S.RG, S.LG, S.GD
P = T.LIT["round28"]
MB, LMS, LMH = B.reference()                                          # 6e10 Msun of baryons, stellar mass, log10 M200
A0 = {"MOND": GD, "mu2D": E.A0}
NU = {"MOND": S.nu_rar, "mu2D": lambda y: E.nu(y)[0], "Newton": lambda y: np.ones_like(y)}
LEG = np.round(np.arange(-4.0, -0.49, 0.25), 2)                       # grid in log10 e


# --- two galaxies --------------------------------------------------------------------------------------------------------------------------

def phantom(law, d, md, e, nt=240, nphi=8, na=4):
    """Phantom mass M(<r) on RG around the middle of two equal masses, plus centred dust md, averaged over the angle of the external field."""
    t, w = E._gauss(nt)
    f = (np.arange(nphi) + 0.5) / nphi * math.pi
    st = np.sqrt(1 - t**2)
    u = np.stack([np.outer(st, np.cos(f)), np.outer(st, np.sin(f)), np.repeat(t[:, None], nphi, 1)], -1)
    a0 = A0.get(law, GD)
    ye = M.y_ext(law, e) * a0 if e and law != "Newton" else 0.0
    ca, wa = E._gauss(2 * na)
    ca, wa = (ca[ca > 0], wa[ca > 0]) if e else (np.array([1.0]), np.array([1.0]))
    rs = np.unique(np.r_[np.geomspace(2, 3e4, 200), 0.5 * d * np.geomspace(0.8, 1.25, 25)])
    dust = np.interp(np.log(rs), LG, md)
    out = np.zeros(len(rs))
    for i, r in enumerate(rs):
        p = r * u
        g = -G * dust[i] / r**2 * u
        for z in (-0.5 * d, 0.5 * d):
            q = p - np.array([0, 0, z])
            g = g - G * MB * q / np.maximum(np.sum(q * q, -1), 1e-12)[..., None] ** 1.5
        for c, v in zip(ca, wa):
            h = g + ye * np.array([math.sqrt(1 - c * c), 0, c])
            n = NU[law](np.sqrt(np.sum(h * h, -1)) / a0)
            out[i] -= v * np.sum(w * np.mean((n - 1) * np.sum(h * u, -1), 1)) * r * r / (2 * G)
    return np.interp(LG, np.log(rs), out, left=0.0)


def baryons(d):
    return np.where(RG > 0.5 * d, 2 * MB, 0.0)


def off_centre(m, a):
    """Mass around a point at distance a from the centre of a spherical mass m(<r) on RG."""
    x = np.linspace(LG[0], LG[-1], 8 * (len(LG) - 1) + 1)
    y = np.interp(x, LG, m)
    s, dm = np.r_[RG[0], np.exp(0.5 * (x[1:] + x[:-1]))], np.r_[y[0], np.diff(y)]
    return np.array([np.sum(dm * np.clip(0.5 * (1 + (r * r - s * s - a * a) / (2 * s * a)), 0, 1)) for r in RG])


def single(model, e):
    if model == "LCDM":
        return MB + B.halo(LMH, 0.0)[0]
    if model == "MOND":
        return MB * M.g_exact("MOND", G * MB / RG**2 / GD, e or 1e-8) / (G * MB / RG**2 / GD)
    return B.bubble(MB, LMH, 0.0, e or 1e-5)


def pair(model, d, e, expo=None, common_halo=False, full=False, **k):
    """Apparent mass of the pair around its middle."""
    if model == "LCDM":
        return baryons(d) + B.halo(LMH + math.log10(2), 0.0)[0]
    if model == "MOND":
        return baryons(d) + phantom("MOND", d, 0 * RG, e, **k)
    expo = P["merged_bubble_exponent"]["official"] if expo is None else expo
    rb = 2**expo * B.edge(MB, None, e, "density", B.R["threshold_rho_crit"]["official"])
    h, r2 = B.halo(LMH, 0.0)
    mh = B.halo(LMH + math.log10(2), 0.0)[0] if common_halo else 2 * off_centre(h, 0.5 * d)
    md = B.dust(mh, 2 ** (1 / 3) * r2, rb)
    phi = 0.5 * (1 - np.tanh((RG - rb) / (B.R["wall_over_rb"]["official"] * rb)))
    m = baryons(d) + md + phi * phantom("mu2D", d, md, e, **k)
    return (m, {"rb": rb, "dust": md, "halo": mh}) if full else m


def q_curve(model, d, e, R_, **k):
    return B.proj(pair(model, d, e, **k), R_) / B.proj(2 * off_centre(single(model, e), 0.5 * d), R_)


# --- false pairs ------------------------------------------------------------------------------------------------------------------------------

F = P["false_pairs"]


def projection(cut, rp=(100.0, 300.0), n=1_000_000, seed=None):
    """Share of pairs whose true separation is above 1 Mpc; quadrature, or Monte Carlo if a seed is given."""
    H0 = 100 * S.H
    pass_ = lambda s, r: np.where(r < F["turnaround_mpc"], 2 * norm.cdf(cut / F["sigma_bound_kms"]) - 1,  # noqa: E731
                                  norm.cdf((cut - H0 * s) / F["sigma_field_kms"]) - norm.cdf((-cut - H0 * s) / F["sigma_field_kms"]))
    s = np.r_[0, np.geomspace(1e-3, 30, 6000)]
    x = np.linspace(rp[0], rp[1], 81) / 1e3
    if seed is not None:
        g = np.random.default_rng(seed)
        x, s = np.sqrt(g.uniform(x[0] ** 2, x[-1] ** 2, n)), g.uniform(0, 30, n)
        r = np.hypot(x, s)
        v = np.where(r < F["turnaround_mpc"], F["sigma_bound_kms"] * g.standard_normal(n), H0 * s + F["sigma_field_kms"] * g.standard_normal(n))
        w = (1 + (r / F["r0_mpc"]) ** -F["gamma"]) * (np.abs(v) < cut)
        return float(np.sum(w[r > F["limit_mpc"]]) / np.sum(w))
    r = np.hypot(x[:, None], s[None])
    w = (1 + (r / F["r0_mpc"]) ** -F["gamma"]) * pass_(s[None], r) * x[:, None]
    I = lambda q: float(np.trapezoid(np.trapezoid(q, s, axis=1), x))  # noqa: E731
    fine = np.where(r > F["limit_mpc"], w, 0)
    tot = I(w)
    return {"false": I(fine) / tot, "pairs": tot, "median_true_separation_kpc": 1e3 * _median(r, np.where(r > F["limit_mpc"], 0, w), s, x)}


def _median(r, w, s, x):
    ds, dx = np.gradient(s), np.gradient(x)
    a = (w * ds[None] * dx[:, None]).ravel()
    i = np.argsort(r.ravel())
    c = np.cumsum(a[i])
    return float(r.ravel()[i][np.searchsorted(c, 0.5 * c[-1])])


def counts():
    q = P["pairs"]
    lo, hi = P["separations_kpc"][0], P["separations_kpc"][-1]
    sep = (hi ** (3 - F["gamma"]) - lo ** (3 - F["gamma"])) / q["max_separation_kpc"] ** (3 - F["gamma"])
    base = q["isolated_singles_now"] * q["pairs_per_isolated_single"][0] / q["pairs_per_isolated_single"][1] * sep
    a, b = q["mass_ratio_below_3"], q["both_spirals"]
    return {"all_isolated_pairs_100_300": base, "separation_share": sep, "now": base * a[0] * b[0], "low": base * a[1] * b[1], "high": base * a[2] * b[2]}


# --- power --------------------------------------------------------------------------------------------------------------------------------------

W = P["power"]


class Test:
    """Observed ratio 1 - (1 - f)(1 - Q); Gaussian parameters: external field or LCDM amplitude, then f."""

    def __init__(self, tables, n, f0, floor=None, lcdm=None, e_sigma=None, singles=0.0, gain=1.0):
        d = S.data_b("clean1", *W["range_kpc"])
        self.R, self.lr = d["R"], np.log(d["R"])
        self.C = d["C"] * T.LE["base"]["n_lenses"] / gain * (1 / n + (4 / singles if singles else 0.0))
        self.t, self.f0 = tables, f0
        self.floor = W["floor"] if floor is None else floor
        self.lc = W["lcdm_q"] if lcdm is None else lcdm
        self.es = W["log10_e_sigma"] if e_sigma is None else e_sigma
        self.c = np.exp(-np.abs(np.subtract.outer(self.lr, self.lr)) / T.LE["floor"]["correlation_ln_r"])

    def signal(self, name, p):
        if name == "LCDM":
            q = np.asarray(self.lc[0]) + self.lc[1] * p[0]
        else:
            le = np.clip(math.log10(P["external_field"]) + self.es * p[0], LEG[0], LEG[-1])
            i = min(int((le - LEG[0]) / 0.25), len(LEG) - 2)
            u = (le - LEG[i]) / 0.25
            q = np.interp(self.lr, S.LRT, (1 - u) * self.t[name]["q"][i] + u * self.t[name]["q"][i + 1])
        return 1 - (1 - np.clip(self.f0 + F["prior_sigma"] * p[1], 0, 1)) * (1 - q)

    def z(self, truth, wrong):
        y = self.signal(truth, (0, 0)) * np.ones(len(self.lr))
        s = np.interp(self.lr, S.LRT, self.t[truth]["single"])
        C = self.C / np.outer(s, s) + self.floor**2 * np.outer(y, y) * self.c
        w = np.linalg.inv(np.linalg.cholesky(C))
        f = lambda p: np.r_[w @ (y - self.signal(wrong, p)), p]  # noqa: E731
        c = min(least_squares(f, (a, b), diff_step=1e-3, x_scale=0.5).cost for a in np.linspace(-3, 3, 9) for b in (-1, 0, 1))
        return math.sqrt(2 * c)

    def both(self, a, b):
        x = {f"{a}_true": self.z(a, b), f"{b}_true": self.z(b, a)}
        return {**x, "min": min(x.values())}


def _table(a):
    key, model, d, expo = a
    if model == "LCDM":
        s = B.proj(2 * off_centre(single("LCDM", 0), 0.5 * d), S.RT)
        return key, {"q": [B.proj(pair("LCDM", d, 0), S.RT) / s], "single": s}
    k = {"expo": expo} if model == "VCG" else {}
    s = [B.proj(2 * off_centre(single(model, 10**x), 0.5 * d), S.RT) for x in LEG]
    q = [B.proj(pair(model, d, 10**x, **k), S.RT) / y for x, y in zip(LEG, s)]
    return key, {"q": q, "single": s[int(np.argmin(np.abs(LEG - math.log10(P["external_field"]))))]}


def tables(pool, d, expo=None):
    return dict(pool.map(_table, [(n, n, d, expo) for n in ("LCDM", "MOND", "VCG")], chunksize=1))


def summary(t, name, r=None):
    """Numbers read on the curve at the reference external field."""
    q = np.asarray(t[name]["q"][0 if name == "LCDM" else int(np.argmin(np.abs(LEG - math.log10(P["external_field"]))))])
    at = lambda x: float(np.interp(math.log(x), S.LRT, q))  # noqa: E731
    k = (S.RT > 130) & (S.RT < 3000)
    low = np.flatnonzero(k & (q < 0.95))
    i, j = np.flatnonzero(k)[np.argmin(q[k])], np.flatnonzero(k)[np.argmax(q[k])]
    return {"at": {str(x): at(x) for x in (150, 200, 250, 300, 350, 400, 450, 500, 600, 700, 800, 1000, 1500)}, "min": [float(S.RT[i]), float(q[i])], "max": [float(S.RT[j]), float(q[j])],
            "stays_above_0.95_from_kpc": float(S.RT[low[-1] + 1]) if len(low) else 130.0}


def powers(t, n, f0, gain=1.0, **k):
    x = Test(t, n, f0, gain=gain, **k)
    return {"MOND_vs_LCDM": x.both("MOND", "LCDM"), "VCG_vs_LCDM": x.both("VCG", "LCDM"), "VCG_vs_MOND": x.both("VCG", "MOND")}


# --- runs --------------------------------------------------------------------------------------------------------------------------------------------

def checks():
    r = np.array([150.0, 300.0, 600.0])
    o = {}
    iso = RG * 1e9
    mu, w = E._gauss(200)
    f = lambda a: 2 / math.pi * (2 * ellipe(a * a) - ellipk(a * a))  # noqa: E731
    o["isothermal_off_centre_over_formula"] = [float(B.proj(off_centre(iso, 100.0), np.array([x]))[0] / B.proj(iso, np.array([x]))[0] / (0.5 * np.sum(w * f(100.0 / x * np.sqrt(1 - mu**2))))) for x in r]
    o["newton_pair_over_sum"] = (B.proj(baryons(200.0) + phantom("Newton", 200.0, 0 * RG, 0.01), r) / B.proj(2 * off_centre(MB + 0 * RG, 100.0), r)).tolist()
    # one mass written as two coincident halves must give back the single galaxy of script 66 and of script 74
    for law, name in (("MOND", "MOND"), ("mu2D", "VCG")):
        if name == "MOND":
            a = 2 * MB + phantom("MOND", 1e-3, 0 * RG, 0.01)
            b = 2 * MB * M.g_exact("MOND", G * 2 * MB / RG**2 / GD, 0.01) / (G * 2 * MB / RG**2 / GD)
        else:
            m, x = B.bubble(2 * MB, LMH, 0.0, 0.01, full=True)
            a, b = 2 * MB + x["dust"] + x["phi"] * phantom("mu2D", 1e-3, x["dust"], 0.01), m
        o[f"coincident_masses_over_single_{name}"] = [float(np.interp(math.log(x), LG, a / b)) for x in (30, 100, 300, 1000)]
    far = lambda m: float(np.interp(math.log(2.5e4), LG, m))  # noqa: E731
    o["deep_limit_pair_over_sum_times_sqrt2"] = math.sqrt(2) * far(pair("MOND", 200.0, 0.0)) / (2 * far(off_centre(single("MOND", 0.0), 100.0)))
    m, x = pair("VCG", 200.0, 0.01, full=True)
    o["dust_conserved_at_5_mpc"] = float(np.interp(math.log(5000), LG, x["dust"] / x["halo"]))
    o["merged_bubble_kpc"] = x["rb"]
    a, b = phantom("MOND", 200.0, 0 * RG, 0.01), phantom("MOND", 200.0, 0 * RG, 0.01, nt=480, nphi=16, na=8)
    o["convergence_phantom"] = [float(np.interp(math.log(x), LG, a / np.where(b == 0, 1, b))) for x in (50, 150, 300, 1000)]
    o["false_pairs_quadrature_over_monte_carlo"] = [projection(c)["false"] / projection(c, n=8_000_000, seed=78) for c in F["cuts_kms"]]
    o["source_gain"] = T.source_gain()
    return o


def main():
    if "checks" in sys.argv:
        o = checks()
        with open(OUT_C, "w", encoding="utf-8") as fh:
            json.dump(o, fh, indent=1)
        print(json.dumps(o, indent=1))
        return
    n, f = counts(), {str(int(c)): projection(c) for c in F["cuts_kms"]}
    f0, f1 = f["300"]["false"], f["150"]["false"]
    keep = f["150"]["pairs"] / f["300"]["pairs"]
    g = T.source_gain() * W["pairs_gain_rubin"]
    with mp.get_context("fork").Pool(2) as pool:
        t = {d: tables(pool, d) for d in P["separations_kpc"]}
        ts = tables(pool, P["separation_kpc"], P["merged_bubble_exponent"]["gemini_text"])
    t0 = t[P["separation_kpc"]]
    sg = W["lcdm_sigma_control"]
    o = {"script": "scripts/78_tour28_paires_v78.py", "reference": {"baryons": MB, "m200_single": 10**LMH, "separation_kpc": P["separation_kpc"], "external_field": P["external_field"]},
         "counts": n, "false_pairs": {**f, "pairs_kept_by_150": keep, "true_pairs_kept_by_150": keep * (1 - f1) / (1 - f0)},
         "q": {str(int(d)): {m: summary(x, m) for m in x} for d, x in t.items()}, "q_bubble_370": summary(ts, "VCG"),
         "curves": {"r_kpc": S.RT.tolist(), **{m: np.asarray(t0[m]["q"][0 if m == "LCDM" else 8]).tolist() for m in t0}, "VCG_370": np.asarray(ts["VCG"]["q"][8]).tolist()}}
    q = {"now": powers(t0, n["now"], f0), "rubin": powers(t0, n["now"], f0, g), "rubin_lcdm_0.03": powers(t0, n["now"], f0, g, lcdm=(1.02, sg)),
         "now_lcdm_0.03": powers(t0, n["now"], f0, lcdm=(1.02, sg)), "now_low_n": powers(t0, n["low"], f0), "now_high_n": powers(t0, n["high"], f0),
         "now_gemini_n": powers(t0, 6500, f0), "rubin_gemini_n": powers(t0, 6500, f0, g),
         "now_cut_150": powers(t0, n["now"] * keep, f1), "rubin_cut_150": powers(t0, n["now"] * keep, f1, g),
         "rubin_infinite_pairs": powers(t0, 1e12, f0, g), "rubin_0.03_infinite_pairs": powers(t0, 1e12, f0, g, lcdm=(1.02, sg)),
         "rubin_floor_0": powers(t0, n["now"], f0, g, floor=1e-4), "rubin_bubble_370": powers(ts, n["now"], f0, g), "rubin_0.03_field_0.1_dex": powers(t0, n["now"], f0, g, lcdm=(1.02, sg), e_sigma=0.1),
         "rubin_with_singles_noise": powers(t0, n["now"], f0, g, singles=T.LE["blue_fraction"] * T.LE["base"]["n_lenses"])}
    o["power"] = q
    o["log10_e_index_check"] = float(LEG[8])
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    print(json.dumps({k: v for k, v in o.items() if k != "curves"}, indent=1))


if __name__ == "__main__":
    main()
