#!/usr/bin/env python3
"""Note V44, tour 26 : le bord de la bulle phi = 1, avec conservation de la masse de poussière (section 54).

    python scripts/74_tour26_bulle_v44.py checks    # contrôles, sans aucune comparaison aux données
    python scripts/74_tour26_bulle_v44.py           # environ 10 min
Sorties : results/tour26_controles_v44.json et results/tour26_bulle_v44.json

g = phi g_QUMOND(M_N, e) + (1 - phi) G M_N / r^2, avec M_N = baryons + poussière déplacée et phi = (1 - tanh((r - R_b)/w)) / 2.
La poussière chassée de la bulle est remise au-delà du bord ; après l'enveloppe, la masse est exactement celle du halo d'origine.
"""
import importlib.util
import json
import math
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from numpy.polynomial.hermite_e import hermegauss
from scipy.optimize import least_squares

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour26_bulle_v44.json")
OUT_C = os.path.join(BASE, "results", "tour26_controles_v44.json")


def _load(name, file):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", file))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


T = _load("pw72b", "72_tour25_puissance_v44.py")
C65 = _load("co65b", "65_tour21_covariance_v44.py")
S, M = T.S, T.M
R = T.LIT["round26"]
G, RG, LG, A0V = S.G, S.RG, S.LG, M.A0V
R19, R21, NU = T.R19, T.R21, T.NU
SH = math.hypot(R19["common_mass_prior_dex"], 0.5 * R19["red_blue_prior_dex"][0])          # halo mass of the blue ones alone
RULES = {"A": {}, "B": {"edge": "equal", "dust": "shell", "w": 0.05}, "C": {"dust": "shell"}, "D": {"dust": "uniform"}, "E": {"edge": "external"}, "F": {"dust": "lost"}}
X5, W5 = hermegauss(5)
W5 = W5 / W5.sum()

# --- gravity inside the bubble: boost g / g_N of mu_2D in QUMOND, exact angular average (script 66) ----------------------------------------

LY = np.linspace(-9, 6, 1501)
_B = {}


def boost(yn, e):
    if not _B:
        _B["t"] = np.array([np.log(M.g_exact("mu2D", 10**LY, 10**le) / 10**LY) for le in S.LE])
    x = np.clip((math.log10(e) - S.LE[0]) / (S.LE[1] - S.LE[0]), 0, len(S.LE) - 1.000001)
    i, f = int(x), x - int(x)
    return np.exp(np.interp(np.log10(yn), LY, (1 - f) * _B["t"][i] + f * _B["t"][i + 1]))


def halo(lm, dc):
    """Dust mass M(<r) on RG (BMO halo of rounds 21 to 25) and r200."""
    q = R21["halo_recipe"]
    r2 = (3 * 10**lm / (800 * math.pi * S.RHOC)) ** (1 / 3)
    x = RG * q["concentration_factor"] * 10 ** (dc + S.K.DM["a"] + S.K.DM["b"] * (lm + math.log10(S.H) - 12)) / r2
    d = RG**3 / (x * (1 + x) ** 2) * (q["tau"] * r2) ** 2 / ((q["tau"] * r2) ** 2 + RG**2)
    m = np.r_[d[0] / 2, d[0] / 2 + np.cumsum(0.5 * (d[1:] + d[:-1]) * np.diff(LG))]
    return m * 10**lm / np.interp(math.log(r2), LG, m), r2


def edge(mb, mh, e, rule, rho):
    if rule == "density":
        return (G * mb * A0V) ** 0.25 / math.sqrt(4 * math.pi * G * rho * S.RHOC)
    yn = G * mb / RG**2 / A0V
    if rule == "external":                                           # internal field (without external field) equal to the external one
        g = yn * M.nu_mu2d(yn) * A0V
        return float(np.exp(np.interp(-math.log(e * S.GD), -np.log(g), LG)))
    a = boost(yn, e) * mb - mb - mh                                  # equal speeds, same definition as D3 (round 13): last radius where the bubble speed rises above LCDM
    i = np.flatnonzero((a[:-1] < 0) & (a[1:] >= 0) & (RG[:-1] > 5) & (RG[:-1] < 3000))
    if len(i) == 0:
        return 5.0 if a[np.searchsorted(RG, 100.0)] >= 0 else 1.5e4
    j = i[-1]
    return float(math.exp(LG[j] - (LG[j + 1] - LG[j]) * a[j] / (a[j + 1] - a[j])))


def dust(mh, r2, rb, kind="envelope", fin=None, fout=None):
    """Dust mass M(<r) once the bubble is open; equal to the original halo beyond the envelope."""
    fin = R["residual_fraction"]["official"] if fin is None else fin
    fout = R["envelope_over_r200"]["official"] if fout is None else fout
    min_ = float(np.interp(math.log(rb), LG, mh))
    a = R["residual_fraction"]["inner_edge_over_rb"]
    ins = fin * min_ * np.clip((RG / rb - a) / (1 - a), 0, 1)
    ro = max(fout * r2, 1.5 * rb)
    if kind == "envelope":
        F = np.clip((RG - rb) / (ro - rb), 0, 1)
    elif kind == "uniform":
        F = np.clip((RG**3 - rb**3) / (ro**3 - rb**3), 0, 1)
    elif kind == "shell":
        F = np.clip((RG / rb - 1) / R["shell_width_over_rb"], 0, 1)
    else:
        x = R["lost_radius_kpc"]
        F = np.clip((RG / max(x, 1.5 * rb) - 1) / 0.1, 0, 1)
    return np.where(RG < rb, ins, ins + mh - min_ + (1 - fin) * min_ * F)


def bubble(mb, lm, dc, e, edge_rule="density", rho=None, w=None, kind="envelope", fin=None, fout=None, rb=None, full=False):
    """Apparent mass r^2 g / G on RG."""
    mh, r2 = halo(lm, dc)
    if rb is None:
        rb = edge(mb, mh, e, edge_rule, R["threshold_rho_crit"]["official"] if rho is None else rho)
    rb = min(rb, 1.5e4)
    md = dust(mh, r2, rb, kind, fin, fout)
    mn = mb + md
    phi = 0.5 * (1 - np.tanh((RG - rb) / ((R["wall_over_rb"]["official"] if w is None else w) * rb)))
    m = mn * (1 + phi * (boost(G * mn / RG**2 / A0V, e) - 1))
    return (m, {"rb": rb, "r200": r2, "halo": mh, "dust": md, "phi": phi}) if full else m


def shape(rule):
    q = RULES[rule]
    return {"edge_rule": q.get("edge", "density"), "kind": q.get("dust", "envelope"), "w": q.get("w")}


def proj(m, R_):
    """Delta Sigma at radii R_ (kpc) of the apparent mass m."""
    return np.interp(np.log(R_), S.LRT, (S.OP @ m) * S.RT) / R_


def stack(model, lms, lmb, dm, dc, e, sh, R_=None, g=None):
    """Blue lenses with a width of 0.2 dex in stellar mass; radii fixed (R_) or accelerations g_bar fixed (g, KiDS)."""
    s, out = R["mass_width_dex"], 0.0
    for x, w in zip(X5, W5):
        d = s * x
        mb, lm = 10 ** (lmb + d), float(S.m200("blue", np.array([lms + d]))[0]) + dm
        m = mb + halo(lm, dc)[0] if model == "LCDM" else bubble(mb, lm, dc, e, **sh)
        out = out + w * proj(m, R_ if g is None else np.sqrt(G * 10 ** (g[1] + d) / (g[0] / S.ACC)))
    return out


def minimise(f, gauss, lo, hi, ie, seed, starts=32, polish=10):
    """Global minimum of |f|^2: starts spread over the external field, then restarts around the best point. Fixed central steps, because the tables are piecewise linear."""
    n, rng = len(gauss), np.random.default_rng(seed)
    h, sc = np.where(gauss, 0.02, 0.004 * (hi - lo)), np.where(gauss, 1.0, 0.3 * (hi - lo))
    lo, hi = lo - 1e-9, hi + 1e-9

    def jac(x):
        a, b = np.minimum(x + h, hi), np.maximum(x - h, lo)
        J = []
        for i in range(n):
            u, v = x.copy(), x.copy()
            u[i], v[i] = a[i], b[i]
            J.append((f(u) - f(v)) / (a[i] - b[i]))
        return np.array(J).T
    best, E = None, np.linspace(-3, 3, starts)
    for j in range(starts + polish):
        if j < starts:
            x0 = np.where(gauss, 0.9 * rng.standard_normal(n), lo + (hi - lo) * rng.uniform(0.03, 0.97, n))
            if ie is not None:
                x0[ie] = E[j]
        else:
            x0 = best.x + sc * rng.normal(size=n) * (0.6 if j % 2 else 0.2)
        r = least_squares(f, np.clip(x0, lo + 1e-7, hi - 1e-7), jac=jac, bounds=(lo, hi), x_scale=sc, max_nfev=60)
        best = r if best is None or r.cost < best.cost else best
    return best


# --- reference galaxy ------------------------------------------------------------------------------------------------------------------

def reference():
    mb = R["reference_baryons_msun"]
    lms = float(S.lms_of_mgal(math.log10(mb)))
    return mb, lms, float(S.m200("blue", np.array([lms]))[0])


def drop(m):
    v = np.sqrt(np.interp(np.log([250.0, 800.0]), LG, G * m / RG))
    return float(1 - v[1] / v[0])


def profile(m, ml, rb):
    """Shape of Delta Sigma against LCDM, and radius beyond which the speed stays within 10 %."""
    r = np.geomspace(40, 2500, 1200)
    q = proj(m, r) / proj(ml, r)
    k = (r >= 0.8 * rb) & (r <= 1.5 * rb)
    i = int(np.flatnonzero(k)[np.argmin(q[k])]) if k.any() else 0    # no edge between 40 and 2 500 kpc: no hole to look for
    bad = np.flatnonzero((np.abs(np.sqrt(m / ml) - 1) > 0.10) & (RG < 3000))
    v = np.sqrt(G * m / RG)
    return {"edge_in_range": bool(k.any()), "hole": float(q[i]), "hole_radius_kpc": float(r[i]), "rebound": float(q[i:].max() - q[i]), "overshoot_outside": float(q[i:].max() - 1), "highest_inside": float(q[:i + 1].max()),
            "speed_joins_kpc": float(RG[bad[-1] + 1]) if len(bad) else 0.0, "v_250_kms": float(np.interp(math.log(250), LG, v)), "v_800_kms": float(np.interp(math.log(800), LG, v)),
            "v_min_kms": float(v[(RG > 50) & (RG < 800)].min())}


def energy(m_dust, mb):
    d = np.diff(m_dust)
    return -G * float(np.sum((mb + 0.5 * (m_dust[1:] + m_dust[:-1])) * d / np.sqrt(RG[1:] * RG[:-1])))


def reference_results():
    mb, lms, lm = reference()
    ml = mb + halo(lm, 0.0)[0]
    o = {"log10_mstar": lms, "m200": 10**lm, "r200_kpc": halo(lm, 0.0)[1], "LCDM_drop": drop(ml), "LCDM_v_250_800": [float(math.sqrt(G * np.interp(math.log(x), LG, ml) / x)) for x in (250, 800)], "rules": {}}
    for k in RULES:
        o["rules"][k] = {}
        for e in R["external_fields"]:
            m, q = bubble(mb, lm, 0.0, e, **shape(k), full=True)
            o["rules"][k][str(e)] = {"rb_kpc": q["rb"], "drop": drop(m), **profile(m, ml, q["rb"])}
    m, q = bubble(mb, lm, 0.0, 0.01, full=True)
    U0, U1 = energy(q["halo"], mb), energy(q["dust"], mb)
    far = energy(dust(q["halo"], q["r200"], q["rb"], "lost"), mb)
    o["mass"] = {"dust_inside_before": float(np.interp(math.log(q["rb"]), LG, q["halo"])), "expelled": 0.95 * float(np.interp(math.log(q["rb"]), LG, q["halo"])),
                 "envelope_edge_kpc": max(3 * q["r200"], 1.5 * q["rb"]), "energy_over_binding": (U1 - U0) / abs(U0), "energy_over_binding_if_lost": (far - U0) / abs(U0)}
    lo, hi = R["threshold_rho_crit"]["range"]
    o["threshold_scan"] = {str(e): [{"rho": float(x), "rb_kpc": bubble(mb, lm, 0.0, e, rho=x, full=True)[1]["rb"], "drop": drop(bubble(mb, lm, 0.0, e, rho=x))} for x in np.geomspace(lo, hi, 13)] for e in R["external_fields"]}
    a, b = R["decline_window"]["range"]
    hit = [(k, e) for k in RULES for e in R["external_fields"][1:] if a <= o["rules"][k][str(e)]["drop"] <= b and abs(o["rules"][k][str(e)]["drop"] - o["LCDM_drop"]) >= R["decline_window"]["min_gap_to_lcdm"]]
    o["decline_criterion"] = {"rules_that_pass": hit, "abandoned": not hit}
    r = np.geomspace(30, 1500, 60)
    o["curves"] = {"r_kpc": r.tolist(), "LCDM": proj(ml, r).tolist(), "V_LCDM": np.sqrt(G * np.interp(np.log(r), LG, ml) / r).tolist()}
    for k in RULES:
        m = bubble(mb, lm, 0.0, 0.01, **shape(k))
        o["curves"][k], o["curves"]["V_" + k] = proj(m, r).tolist(), np.sqrt(G * np.interp(np.log(r), LG, m) / r).tolist()
    return o


# --- data ----------------------------------------------------------------------------------------------------------------------------------

def soft_shape(x):
    lo, hi = np.log(R["threshold_rho_crit"]["range"])
    a = lambda k, v: R[k]["range"][0] + v * (R[k]["range"][1] - R[k]["range"][0])  # noqa: E731
    return {"rho": math.exp(lo + x[0] * (hi - lo)), "w": a("wall_over_rb", x[1]), "fout": a("envelope_over_r200", x[2]), "fin": a("residual_fraction", x[3])}


class Fit:
    """chi2 + Gaussian penalties at the minimum. model: LCDM, or a dictionary of bubble arguments, or 'soft' (four free shape parameters)."""

    def __init__(self, data):
        self.kind = data
        if data == "li":
            d = S.data_b("clean1")
            self.R, self.y, P = d["R"], d["y"], d["P"]
            self.lr, self.t2 = np.log(self.R)[None], S.two_halo(np.log(self.R))
            self.env = tuple(R21["li2026"]["environment_range"])
        else:
            d = C65.types(data)
            n = len(d["curves"][0]["g"])
            self.g, self.y, P = d["curves"][0]["g"], d["y"][:n], np.linalg.inv(d["C"][:n, :n])                 # blue ones only
            self.env = (0.0, 1.0)
        self.W = np.linalg.cholesky(P).T

    def spec(self, model):
        """Names, Gaussian flags, bounds and scales of the parameters."""
        g = ["mass", "baryon", "halo", "conc"] + (["e"] if model != "LCDM" else [])
        u = ["env"] + (["fred", "bred"] if self.kind == "li" else []) + (["s0", "s1", "s2", "s3"] if model == "soft" else [])
        if self.kind == "li":
            g, u = g[1:] + ["rb"], ["mass"] + u
        n = g + u
        return n, np.array([k in g for k in n]), np.array([-5.0 if k in g else (self.env[0] if k == "env" else 0.0) for k in n]), np.array([5.0 if k in g else (self.env[1] if k == "env" else 1.0) for k in n])

    def signal(self, model, p):
        e = 10 ** np.clip(NU["log10_e"][0] + NU["log10_e"][1] * p.get("e", 0.0), S.LE[0], S.LE[-1])
        sh = {} if model == "LCDM" else soft_shape([p[f"s{i}"] for i in range(4)]) if model == "soft" else model
        dc, name = R19["concentration_prior_dex"] * p["conc"], "LCDM" if model == "LCDM" else "bubble"
        db = R21["baryon_blue_dex"] * p["baryon"]
        if self.kind != "li":
            a, s = R21["brouwer2021_types"]["log10_mgal"]
            lmg = a + s * p["mass"]
            t = S.two_halo(0.5 * np.log(G * 10**lmg / (self.g / S.ACC)))
            return stack(name, float(S.lms_of_mgal(lmg)), lmg + db, SH * p["halo"], dc, e, sh, g=(self.g, lmg)) + p["env"] * t
        q = R21["li2026"]
        lms = q["log10_mstar_range"][0] + p["mass"] * (q["log10_mstar_range"][1] - q["log10_mstar_range"][0])
        f = q["red_fraction_range"][0] + p["fred"] * (q["red_fraction_range"][1] - q["red_fraction_range"][0])
        c, r = R19["common_mass_prior_dex"] * p["halo"], R19["red_blue_prior_dex"][0] * p["rb"]
        a = np.array([lms])
        red = S.ev("BMO_red", S.m200("red", a) + c + 0.5 * r, np.array([np.clip(dc, S.DCG[0], S.DCG[-1])]), self.lr) + S.central(a + R21["baryon_red_range_dex"][1] * p["bred"] * 0.15 / 0.35, self.lr)
        blue = stack(name, lms, lms + math.log10(1 + S.f_cold(lms)) + db, c - 0.5 * r, dc, e, sh, R_=self.R)
        return (1 - f) * blue + f * red[0] + p["env"] * self.t2

    def fit(self, model, seed=74, **k):
        n, gauss, lo, hi = self.spec(model)
        best = minimise(lambda x: np.r_[self.W @ (self.y - self.signal(model, dict(zip(n, x)))), x[gauss]], gauss, lo, hi, n.index("e") if "e" in n else None, seed, **k)
        c = float(np.sum((self.W @ (self.y - self.signal(model, dict(zip(n, best.x))))) ** 2))
        return {"total": 2 * float(best.cost), "chi2": c, "n_points": len(self.y), "parameters": dict(zip(n, best.x.tolist()))}


def _data_job(a):
    data, name = a
    model = "LCDM" if name == "LCDM" else "soft" if name == "soft" else {"rb": float(name)} if name.replace(".", "").isdigit() else shape(name)
    return a, min((Fit(data).fit(model, seed=x) for x in ((74, 75, 76, 77) if name == "B" else (74,))), key=lambda r: r["total"])       # rule B has jumps in its edge


# --- power in 2035 --------------------------------------------------------------------------------------------------------------------------

class Power(T.Lensing):
    """Forecast of round 25 with the mass-conserving bubble; blue lenses with the same width in mass for every model."""

    def signal(self, name, p):
        out = []
        for k in self.kinds:
            if k == "red":
                y = T.curve("LCDM" if name == "soft" or isinstance(name, dict) else name, k, p[:9], self.lr, self.o)[0]
            elif name == "MOND":
                y = T.curve(name, k, p[:9], self.lr, self.o)[0]
            else:
                lms = NU["log10_mstar"][0] + NU["log10_mstar"][1] * p[0]
                lmb = lms + math.log10(1 + S.f_cold(lms)) + NU["baryon_blue_dex"] * p[1]
                dm = R19["common_mass_prior_dex"] * p[3] - 0.5 * R19["red_blue_prior_dex"][0] * p[4]
                e = 10 ** np.clip(NU["log10_e"][0] + NU["log10_e"][1] * p[6], S.LE[0], S.LE[-1])
                sh = {} if name == "LCDM" else soft_shape(p[9:13]) if name == "soft" else name
                y = stack("LCDM" if name == "LCDM" else "bubble", lms, lmb, dm, R19["concentration_prior_dex"] * p[5], e, sh, R_=np.exp(self.lr[0]))
            out.append(y + p[7 if k == "blue" else 8] * self.t2)
        return np.concatenate(out)

    def z(self, truth, wrong, seed=75, **q):
        p0 = T.P0
        y = self.signal(truth, p0)
        W = np.linalg.inv(np.linalg.cholesky(self.cov(y)))
        k = 13 if wrong == "soft" else 9
        gauss = np.r_[T.GAUSS, np.zeros(k - 9, bool)]
        lo, hi = np.r_[-5.0, -5, 0, -5, -5, -5, -5, self.env[0], self.env[0], np.zeros(k - 9)], np.r_[5.0, 5, 1, 5, 5, 5, 5, self.env[1], self.env[1], np.ones(k - 9)]
        best = minimise(lambda p: np.r_[W @ (y - self.signal(wrong, p)), p[gauss]], gauss, lo, hi, 6, seed, **q)
        return {"Z": math.sqrt(2 * best.cost), "best_fit": best.x.tolist()}


POWER = [(s, f, t, w) for s in ("1", "2") for f in ("official", "floor_10") for t, w in (("LCDM", "A"), ("LCDM", "soft"), ("A", "LCDM"))] + [("1", "official", "LCDM", "B"), ("1", "official", "A", "MOND"), ("2", "official", "A", "MOND")]


def _power_job(a):
    s, c, t, w = a
    f = lambda x: shape(x) if x in RULES else x  # noqa: E731
    P = Power(T.SIG[s], **T.CONTROLS[c])
    return "/".join(a), min((P.z(f(t), f(w), seed=x) for x in ((75, 76, 77, 78) if w == "B" else (75,))), key=lambda r: r["Z"])


# --- runs --------------------------------------------------------------------------------------------------------------------------------------

def checks():
    mb, lms, lm = reference()
    o = {"rb_kpc_a0_1.2e-10": (G * mb * S.GD) ** 0.25 / math.sqrt(4 * math.pi * G * 50 * S.RHOC), "rb_kpc_a0_vcg": edge(mb, None, 0.01, "density", 50.0)}
    m, q = bubble(mb, lm, 0.0, 0.01, full=True)
    k = RG > max(3 * q["r200"], 1.5 * q["rb"]) * 1.05
    o["mass_error_beyond_envelope"] = float(np.max(np.abs(q["dust"][k] / q["halo"][k] - 1)))
    o["dust_never_decreases"] = {x: bool(np.all(np.diff(dust(q["halo"], q["r200"], q["rb"], x)) >= -1e-3 * mb)) for x in ("envelope", "uniform", "shell", "lost")}
    r0 = 400.0                                                       # thin shell: closed form of Gemini, checked by hand
    sh = 1e12 * np.clip((RG / r0 - 0.99) / 0.02, 0, 1)
    x = np.array([100.0, 200.0, 300.0, 600.0, 1000.0])
    s = np.sqrt(np.clip(1 - (x / r0) ** 2, 0, None))
    f = np.where(x < r0, 1e12 / (math.pi * r0**2) * (s - 1) / (2 * np.where(s > 0, s, 1) * (1 + s)), 1e12 / (math.pi * x**2)) / 1e6
    o["shell_formula_ratio"] = (S.operator(x) @ sh / f).tolist()
    big = bubble(mb, lm, 0.0, 0.01, rb=1.5e4, kind="lost", fin=0.0)
    c = np.stack([np.full(len(S.LRT), -2.0), np.full(len(S.LRT), math.log10(mb)), S.LRT], -1)
    j = (S.RT > 50) & (S.RT < 800)
    o["infinite_bubble_vs_mu2D_table"] = float(np.max(np.abs((S.OP @ big) / np.exp(M.tables()["mu2D"](c)) - 1)[j]))
    b, q = bubble(mb, lm, 0.0, 0.01, **shape("B"), full=True)
    o["rule_B_edge_kpc"] = q["rb"]
    j = RG > 1.3 * q["rb"]
    o["rule_B_vs_LCDM_beyond_edge"] = float(np.max(np.abs(b / (mb + q["halo"]) - 1)[j]))
    x = np.array([60.0, 120.0, 250.0, 400.0, 700.0])
    o["single_halo_vs_table_with_scatter"] = (proj(halo(lm, 0.0)[0], x) / S.ev("BMO_blue", np.array([lm]), np.zeros(1), np.log(x)[None])[0]).tolist()
    return o


def main():
    if sys.argv[1:] == ["checks"]:
        c = checks()
        with open(OUT_C, "w", encoding="utf-8") as fh:
            json.dump(c, fh, indent=1)
        print(json.dumps(c, indent=1))
        return
    o = {"script": "scripts/74_tour26_bulle_v44.py", "reference": reference_results(), "data": {}, "scan": {}, "power": {}}
    scan = [str(round(x)) for x in np.geomspace(*R["scan_rb_kpc"], 17)]
    boost(np.array([1.0]), 0.01)
    with mp.Pool(2) as pool:
        for (d, n), r in pool.imap_unordered(_data_job, [(d, n) for d in ("color", "sersic", "li") for n in ["LCDM", "soft"] + list(RULES) + scan]):
            o["scan" if n in scan else "data"].setdefault(d, {})[n] = r
        o["power"] = dict(pool.imap_unordered(_power_job, POWER))
    for d in o["data"]:
        z = o["data"][d]["LCDM"]["total"]
        for q in (o["data"][d], o["scan"][d]):
            for r in q.values():
                r["delta_chi2"] = r["total"] - z
        o["scan"][d] = {k: o["scan"][d][k] for k in scan}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    show(o)


def show(o):
    r = o["reference"]
    print("LCDM", round(r["LCDM_drop"], 3), r["LCDM_v_250_800"], r["m200"], r["r200_kpc"], r["mass"], r["decline_criterion"])
    for k, v in r["rules"].items():
        for e, q in v.items():
            print(k, e, {a: round(b, 3) for a, b in q.items()})
    for e, v in r["threshold_scan"].items():
        print("seuil", e, [(round(x["rho"]), round(x["rb_kpc"]), round(x["drop"], 3)) for x in v])
    for d in o["data"]:
        print(d, {k: (round(v["delta_chi2"], 1), round(v["chi2"], 1)) for k, v in o["data"][d].items()}, o["data"][d]["LCDM"]["n_points"])
        print("   R_b", {k: round(v["delta_chi2"], 1) for k, v in o["scan"][d].items()})
    print({k: round(v["Z"], 1) for k, v in o["power"].items()})


if __name__ == "__main__":
    main()
