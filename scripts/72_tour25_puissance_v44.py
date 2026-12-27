#!/usr/bin/env python3
"""Note V75, tour 25 : quand la VCG sera-t-elle réfutable ? Puissance attendue de quatre signatures d'ici 2035 (section 52).

    python scripts/72_tour25_puissance_v44.py checks    # contrôles, sans aucune signification
    python scripts/72_tour25_puissance_v44.py           # environ 10 min
Sorties : results/tour25_controles_v44.json et results/tour25_puissance_v44.json

Prévision, pas une mesure. Données « Asimov » : le modèle vrai, sans bruit, à ses valeurs centrales. On ajuste le modèle faux avec toutes ses
nuisances ; Z est la racine du chi2 minimal, pénalités des a priori comprises (aucune pénalité dans un intervalle uniforme).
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
from scipy.integrate import quad
from scipy.optimize import least_squares
from scipy.special import gammaln
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour25_puissance_v44.json")
OUT_C = os.path.join(BASE, "results", "tour25_controles_v44.json")
_s = importlib.util.spec_from_file_location("ce66", os.path.join(BASE, "scripts", "66_tour22_champ_externe_v44.py"))
M = importlib.util.module_from_spec(_s)
_s.loader.exec_module(M)
S = M.S
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    LIT = yaml.safe_load(fh)
R = LIT["round25"]
LE, NU = R["lensing"], R["lensing"]["nuisances"]
R19, R21 = S.R19, S.R21
OM = R19["mandelbaum2016"]["omega_m"]
MODELS = ("LCDM", "MOND", "VCG", "mu2D")                 # mu2D: VCG without the 18 % decline


def dc(z):
    return quad(lambda x: 1 / math.sqrt(OM * (1 + x) ** 3 + 1 - OM), 0, z)[0]


def source_gain():
    e = lambda zs: 1 - dc(LE["lens_redshift"]) / dc(zs)  # noqa: E731
    q, r = LE["source_density"], LE["source_redshift"]
    return q["future"] / q["now"] * (e(r["future"]) / e(r["now"])) ** 2


# --- lensing ------------------------------------------------------------------------------------------------------------------

# parameters: M*, blue baryons, red baryons (uniform, 0-1), halo mass, red-blue, concentration, log e, environment of the blue and red lenses
P0 = np.array([0, 0, 0.5, 0, 0, 0, 0, 0, 0.0])
GAUSS = np.array([1, 1, 0, 1, 1, 1, 1, 0, 0], bool)


def curve(name, kind, p, lr, o):
    lms = np.array([NU["log10_mstar"][0] + NU["log10_mstar"][1] * p[0]])
    red, w = kind == "red", o.get("halo_prior", 1.0)
    dr = R21["baryon_red_range_dex"][0] + p[2] * (R21["baryon_red_range_dex"][1] - R21["baryon_red_range_dex"][0])
    mb = lms + (dr if red else np.log10(1 + S.f_cold(lms)) + NU["baryon_blue_dex"] * p[1])
    if name == "LCDM" or (red and name in ("VCG", "mu2D")):
        lm = S.m200(kind, lms) + w * (R19["common_mass_prior_dex"] * p[3] + (0.5 if red else -0.5) * R19["red_blue_prior_dex"][0] * p[4])
        d = np.array([np.clip(w * R19["concentration_prior_dex"] * p[5], S.DCG[0], S.DCG[-1])])
        return S.ev(f"BMO_{kind}", lm, d, lr) + S.central(lms + dr * 0.15 / 0.35 if red else mb, lr)
    t = {"MOND": "MOND", "VCG": "mu2D_decline", "mu2D": "mu2D"}[name]
    c, s = o.get("log10_e", NU["log10_e"])
    e = np.clip(c + s * p[6], S.LE[0], S.LE[-1])
    return np.exp(M.tables()[t](np.stack([np.full(lr.shape, e), np.full(lr.shape, mb[0]), lr], -1)))


class Lensing:
    def __init__(self, kinds, floor=None, gain=None, red_blue_shared=False, stat=1.0, **o):
        d = S.data_b(LE["base"]["sample"], *LE["range_kpc"])
        self.kinds, self.o = kinds, o
        self.lr, self.k = np.log(d["R"])[None], len(d["R"])
        self.floor = LE["floor"]["official"] if floor is None else floor
        g = (LE["lens_gain"]["official"] if gain is None else gain) * source_gain()
        f = {"blue": LE["blue_fraction"], "red": 1 - LE["blue_fraction"]}
        self.stat = [stat * d["C"] / (g * f[k]) for k in kinds]
        q = np.exp(-np.abs(self.lr.T - self.lr) / LE["floor"]["correlation_ln_r"])
        self.q = np.block([[q if (i == j or red_blue_shared) else 0 * q for j in range(len(kinds))] for i in range(len(kinds))])
        self.env = tuple(o.get("env", NU["environment"]))
        self.t2 = S.two_halo(self.lr)[0]

    def signal(self, name, p):
        b = {"blue": p[7], "red": p[8]}
        return np.concatenate([curve(name, k, p, self.lr, self.o)[0] + b[k] * self.t2 for k in self.kinds])

    def cov(self, y):
        C = self.floor**2 * np.outer(y, y) * self.q
        for i, c in enumerate(self.stat):
            C[i * self.k:(i + 1) * self.k, i * self.k:(i + 1) * self.k] += c
        return C

    def fit(self, name, y, W, starts=49):
        """Minimum of chi2 + Gaussian penalties; W whitens the residuals."""
        lo, hi = self.env
        a, z = np.r_[-5.0, -5, 0, -5, -5, -5, -5, lo - 1e-9, lo - 1e-9], np.r_[5.0, 5, 1, 5, 5, 5, 5, hi + 1e-9, hi + 1e-9]
        f = lambda p: np.r_[W @ (y - self.signal(name, p)), p[GAUSS]]  # noqa: E731
        rng, sc = np.random.default_rng(72), np.r_[1.0, 1, 0.3, 1, 1, 1, 1, 0.5, 0.5]
        X = [[0, 0, 0.5, 0, 0, 0, 0, 0, 0], [0.7, 0.5, 0.8, -0.7, 0, -0.7, 1, 0.5, 0.5], [-0.7, -0.5, 0.2, 0.7, 0, 0.7, -1, -0.5, -0.5], [0.5, -0.5, 0.9, 1.5, 0.5, 1, 1.5, -0.9, 0.9]]
        X += [np.r_[0.8 * rng.standard_normal(2), rng.uniform(0.05, 0.95), rng.standard_normal(3), e, rng.uniform(lo, hi, 2)] for e in np.linspace(-3, 3, starts)]
        best = None                                                  # several local minima along the external field: one start for each value of log e
        for x in X:
            x0 = np.clip(np.array(x, float), a + 1e-6 * (z - a), z - 1e-6 * (z - a))
            r = least_squares(f, x0, bounds=(a, z), diff_step=2e-3, x_scale=sc, xtol=1e-10, ftol=1e-10)
            if best is None or r.cost < best.cost:
                best = r
        return 2 * best.cost, best.x

    def power(self, truth, wrong, detail=False):
        y = self.signal(truth, P0)
        W = np.linalg.inv(np.linalg.cholesky(self.cov(y)))
        c, x = self.fit(wrong, y, W)
        return {"Z": math.sqrt(max(c, 0)), "best_fit": x.tolist()} if detail else math.sqrt(max(c, 0))

    def noisy(self, truth, wrong, n=60, seed=25):
        """Check of the Asimov value: chi2(wrong) - chi2(truth) on noisy data."""
        y0 = self.signal(truth, P0)
        L = np.linalg.cholesky(self.cov(y0))
        W, rng = np.linalg.inv(L), np.random.default_rng(seed)
        d = []
        for _ in range(n):
            y = y0 + L @ rng.standard_normal(len(y0))
            d.append(self.fit(wrong, y, W, 13)[0] - self.fit(truth, y, W, 13)[0])
        return {"n": n, "mean_delta_chi2": float(np.mean(d)), "sqrt_mean": float(math.sqrt(max(np.mean(d), 0))), "std_delta_chi2": float(np.std(d))}


PAIRS = [("VCG", "MOND"), ("LCDM", "VCG"), ("VCG", "LCDM"), ("MOND", "VCG"), ("MOND", "LCDM"), ("LCDM", "MOND")]
SIG = {"1": ("blue",), "2": ("blue", "red")}
CONTROLS = {"official": {}, "floor_0": {"floor": 0.0}, "floor_2": {"floor": 0.02}, "floor_10": {"floor": 0.10}, "gain_3": {"gain": 3.0}, "gain_12": {"gain": 12.0},
            "floor_shared": {"red_blue_shared": True}, "env_-1_3": {"env": [-1.0, 3.0]}, "env_0": {"env": [0.0, 0.0]}, "halo_priors_half": {"halo_prior": 0.5},
            "no_external_field": {"log10_e": [-4.0, 1e-6]}, "present_data": {"gain": 1.0 / source_gain()}}


def _job(a):
    s, c, t, w = a
    return a, Lensing(SIG[s], **CONTROLS[c]).power(t, w, True)


# --- satellites -----------------------------------------------------------------------------------------------------------------

def v2_model(name, p):
    """V^2(r) on S.RG around an isolated blue galaxy; parameters: M*, baryons, halo mass, concentration, log e."""
    lms = NU["log10_mstar"][0] + NU["log10_mstar"][1] * p[0]
    mb = lms + math.log10(1 + S.f_cold(lms)) + NU["baryon_blue_dex"] * p[1]
    r = S.RG
    if name == "LCDM":
        q = R21["halo_recipe"]
        lm = float(S.m200("blue", np.array([lms]))[0]) + math.hypot(R19["common_mass_prior_dex"], 0.5 * R19["red_blue_prior_dex"][0]) * p[2]
        r2 = (3 * 10**lm / (800 * math.pi * S.RHOC)) ** (1 / 3)
        rs = r2 / (q["concentration_factor"] * 10 ** (R19["concentration_prior_dex"] * p[3] + S.K.DM["a"] + S.K.DM["b"] * (lm + math.log10(S.H) - 12)))
        d = 4 * math.pi * r**3 / (r / rs * (1 + r / rs) ** 2) * (q["tau"] * r2) ** 2 / ((q["tau"] * r2) ** 2 + r * r)
        m = np.r_[d[0] / 2, d[0] / 2 + np.cumsum(0.5 * (d[1:] + d[:-1]) * np.diff(S.LG))]
        return S.G * (m * 10**lm / np.interp(math.log(r2), S.LG, m) + 10**mb) / r
    law, e = ("MOND" if name == "MOND" else "mu2D"), 10 ** (NU["log10_e"][0] + NU["log10_e"][1] * p[4])
    yn = S.G * 10**mb / r**2 / M.AL[law]
    v2 = M.g_exact(law, yn, e) * M.AL[law] * r
    if name == "VCG":
        x = r[max(np.searchsorted(-(yn * M.NU[law](yn) * M.AL[law]), -(e * S.GD)) - 1, 0)]
        v2 = v2 * S.K.fade(np.minimum(r, x), 1.0)
    return v2


def sigma_los(v2, beta, gamma, R_):
    """Line-of-sight dispersion of tracers rho ~ r^-gamma with constant anisotropy beta (Jeans equation)."""
    r, L = S.RG, S.LG
    f = r ** (2 * beta - gamma) * v2
    c = np.r_[0.0, np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(L))]
    tail = f[-1] / (gamma + 1 - 2 * beta)                                    # Keplerian beyond the grid
    ps = r ** (-2 * beta) * (c[-1] - c + tail)
    out = []
    for x in np.atleast_1d(R_):
        t = np.linspace(0, math.acosh(r[-1] / x), 4001)
        s = x * np.cosh(t)
        w = np.full(len(t), t[1] - t[0])
        w[[0, -1]] *= 0.5
        q = np.exp(np.interp(np.log(s), L, np.log(ps)))
        out.append(np.sum(w * q * (1 - beta / np.cosh(t) ** 2) * s) / np.sum(w * s ** (1 - gamma)))
    return np.sqrt(np.array(out))


class Satellites:
    """Parameters: M*, baryons, halo mass, concentration, log e, anisotropy, tracer slope."""

    def __init__(self, floor=None, n=None):
        q = R["satellites"]
        b = np.geomspace(*q["range_kpc"], q["n_bins"] + 1)
        self.R, self.n = np.sqrt(b[1:] * b[:-1]), (n or q["n"]) / q["n_bins"]          # rho ~ r^-3 : same number of satellites per logarithmic bin
        self.q = np.exp(-np.abs(np.subtract.outer(np.log(self.R), np.log(self.R))) / LE["floor"]["correlation_ln_r"])
        self.floor, self.b, self.g = LE["floor"]["official"] if floor is None else floor, q["anisotropy_sigma"], q["tracer_slope"]

    def signal(self, name, p):
        return sigma_los(v2_model(name, p), np.clip(self.b * p[5], -3, 0.9), -self.g[0] - self.g[1] * p[6], self.R)

    def power(self, truth, wrong):
        y = self.signal(truth, np.zeros(7))
        W = np.linalg.inv(np.linalg.cholesky(np.diag(y**2 / (2 * self.n)) + self.floor**2 * np.outer(y, y) * self.q))
        c = min(2 * least_squares(lambda p: np.r_[W @ (y - self.signal(wrong, p)), p], x0, diff_step=1e-3, x_scale=1.0).cost for x0 in (np.zeros(7), np.full(7, 0.5), np.full(7, -0.5)))
        return math.sqrt(c)


# --- binaries and isolation --------------------------------------------------------------------------------------------------------

def binaries():
    with open(os.path.join(BASE, "results", "tour18_binaires_v44.json"), encoding="utf-8") as fh:
        f = json.load(fh)["fits"]
    pub = LIT["round18"]["published"]
    a = np.array([pub[k]["alpha"] for k in ("kupferberg2026", "devine2026", "eckert2026")] + [f["dr4_simple"]["A"]])
    q, o = R["binaries"], {"alpha_dr4_four_analyses": a.tolist(), "scatter_of_four_analyses": float(np.std(a, ddof=1))}
    for name, fl in [("official", q["alpha_floor"]["official"])] + [(f"floor_{x}", x) for x in q["alpha_floor"]["controls"]] + [("floor_scatter", o["scatter_of_four_analyses"])]:
        o[name] = {}
        for xi in ("8.3", "9.5", "11", "14", "20"):
            al, s = LIT["round18"]["alpha_vcg_g1.917"][xi if "." in xi else xi + ".0"], f[f"dr4_{xi}"]["sigma"]
            z = lambda g: 1 / math.sqrt(s * s / g + (fl / al) ** 2)  # noqa: E731
            o[name][xi] = {"DR4": z(1.0), "DR5": z(q["dr5_pairs_gain"]["official"]), "DR5_low": z(q["dr5_pairs_gain"]["low"]), "DR5_high": z(q["dr5_pairs_gain"]["high"])}
    return o


def isolation():
    q = R["isolation"]
    v = (dc(q["z_4hs"]) / dc(q["z_max"])) ** 3
    s, n = q["south_deg2"], q["north_deg2"]
    return {"volume_ratio": v, "share": (s * v * q["completeness_south"] + n * q["completeness_north"]) / (s + n)}


# --- runs --------------------------------------------------------------------------------------------------------------------------

def checks():
    o = {"source_gain": source_gain(), "self_fit_Z": {}, "velocity_ratio_800_over_250": {}}
    for s in SIG:
        for m in MODELS:
            o["self_fit_Z"][s + "_" + m] = Lensing(SIG[s]).power(m, m)
    for m in MODELS:
        v = np.sqrt(np.interp(np.log([250.0, 800.0]), S.LG, v2_model(m, np.zeros(7))))
        o["velocity_ratio_800_over_250"][m] = float(v[1] / v[0])
    b, g, x = 0.0, 3.0, np.array([50.0, 300.0])
    o["jeans_flat_ratio"] = (sigma_los(np.full(len(S.RG), 1e4), b, g, x) / (100 / math.sqrt(g))).tolist()
    bt = math.exp(2 * gammaln(g / 2) - gammaln((g + 1) / 2) - gammaln((g - 1) / 2))
    o["jeans_kepler_ratio"] = (sigma_los(1e7 / S.RG, b, g, x) / np.sqrt(1e7 / x / (g + 1) * bt)).tolist()
    o["jeans_flat_anisotropic_ratio"] = (sigma_los(np.full(len(S.RG), 1e4), 0.3, g, x) / (100 * math.sqrt((1 - 0.3 * (g - 1) / g) / (g - 0.6)))).tolist()
    # projected velocities against the lensing tables
    for m, t in (("MOND", "MOND"), ("VCG", "mu2D_decline")):
        y = (v2_model(m, np.zeros(7)) * S.RG / S.G) @ S.OP.T
        lms = NU["log10_mstar"][0]
        c = np.stack([np.full(len(S.LRT), NU["log10_e"][0]), np.full(len(S.LRT), lms + math.log10(1 + S.f_cold(lms))), S.LRT], -1)
        k = (S.RT > 50) & (S.RT < 800)
        o["table_error_" + m] = float(np.max(np.abs(y / np.exp(M.tables()[t](c)) - 1)[k]))
    return o


def threshold_floor(s, t, w, z=5.0):
    """Largest systematic floor that still gives z sigma (None if statistics alone are not enough)."""
    f = lambda x: Lensing(SIG[s], floor=x).power(t, w) - z  # noqa: E731
    if f(0.0) < 0:
        return None
    a, b = 0.0, 0.2
    for _ in range(12):
        m = 0.5 * (a + b)
        a, b = (m, b) if f(m) > 0 else (a, m)
    return a


def _thr(a):
    return "/".join(a), threshold_floor(*a)


def _noisy(a):
    return "/".join(a), Lensing(SIG[a[0]]).noisy(*a[1:])


def main():
    if sys.argv[1:] == ["checks"]:
        c = checks()
        with open(OUT_C, "w", encoding="utf-8") as fh:
            json.dump(c, fh, indent=1)
        print(json.dumps(c, indent=1))
        return
    jobs = [(s, c, t, w) for s in SIG for c in CONTROLS for t, w in PAIRS]
    jobs += [("1", c, t, w) for c in ("official", "floor_0", "floor_2", "floor_10") for t, w in (("VCG", "mu2D"), ("mu2D", "VCG"))]
    o = {"script": "scripts/72_tour25_puissance_v44.py", "source_gain": source_gain(), "lensing": {s: {c: {} for c in CONTROLS} for s in SIG}}
    main4 = [("1", "VCG", "MOND"), ("1", "LCDM", "VCG"), ("2", "VCG", "MOND"), ("2", "LCDM", "VCG"), ("1", "VCG", "LCDM"), ("2", "VCG", "LCDM")]
    with mp.Pool(2) as pool:
        for (s, c, t, w), z in pool.imap_unordered(_job, jobs, chunksize=2):
            o["lensing"][s][c][f"{t}_true_{w}_rejected"] = z
        o["floor_for_5_sigma"] = dict(pool.map(_thr, main4, chunksize=1))
        o["noisy_check"] = dict(pool.map(_noisy, main4[:4], chunksize=1))
    o["satellites"] = {k: {f"{t}_true_{w}_rejected": Satellites(**a).power(t, w) for t, w in PAIRS + [("VCG", "mu2D"), ("mu2D", "VCG")]}
                       for k, a in (("official", {}), ("floor_2", {"floor": 0.02}), ("floor_0", {"floor": 0.0}))}
    o["binaries"], o["isolation"] = binaries(), isolation()
    th = R["threshold_sigma"]
    o["chance_of_crossing_threshold"] = {f"{s}/{k}": float(norm.sf(th - v["Z"])) for s in SIG for k, v in o["lensing"][s]["official"].items()}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    for s in SIG:
        for c in CONTROLS:
            print(s, c, {k: round(v["Z"], 2) for k, v in o["lensing"][s][c].items()})
    print(json.dumps({k: o[k] for k in ("floor_for_5_sigma", "noisy_check", "satellites", "binaries", "isolation")}, indent=1))


if __name__ == "__main__":
    main()
