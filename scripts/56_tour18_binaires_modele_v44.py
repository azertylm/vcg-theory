#!/usr/bin/env python3
"""Note V44, tour 18, étape 1 : modèle des binaires larges et témoins, sans lire aucune vitesse observée (section 36).

    python scripts/56_tour18_binaires_modele_v44.py        # environ 30 min (gabarits d'orbites et témoins)
Sortie : results/tour18_temoins_v44.json.  Gabarits en cache hors du dépôt (variable WB_CACHE).

Vraisemblance couple par couple de v = v_ciel / sqrt(G M / s), sachant s, M et l'erreur : orbites dans la force de chaque théorie
(code C wb_templates.c), petites vitesses d'étoiles cachées, rapprochements fortuits, plafond de sélection d'El-Badry et al. (2021).
"""
import ctypes
import importlib.util
import json
import math
import os
import subprocess
import sys
from multiprocessing import Pool

import numpy as np
import yaml
from scipy.optimize import brentq, minimize
from scipy.special import i0e

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour18_temoins_v44.json")
CACHE = os.environ.get("WB_CACHE", os.path.join(os.path.expanduser("~"), ".cache", "vcg_wb"))
os.makedirs(CACHE, exist_ok=True)
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    R18 = yaml.safe_load(fh)["round18"]
MD = R18["model"]
VUNIT = 0.941874903 / 1.0                          # sqrt(G Msun / kau) in km/s
KICK = np.array(MD["kick_widths_kms"])
NC = 1 + len(KICK)
NE, NS, NM, NT, NV, NU = 12, 18, 6, 24, 251, 300
LM = np.linspace(math.log(0.3), math.log(3.0), NM)
LS = np.linspace(math.log(0.35), math.log(45.0), NS)
LT = np.linspace(math.log(0.012), math.log(20.0), NT)
DV, DU = 0.02, 0.01
VGRID = np.arange(NV) * DV
NUG = np.linspace(0.84, 1.16, 9)
LR = np.linspace(math.log(1e-5), math.log(3000.0), 4000)
NAMES = ["nu0", "beta", "eta0", "eta1"] + [f"w{k}" for k in KICK] + ["F", "A"]

_so = os.path.join(CACHE, "libwb.so")
subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-w", "-shared", "-fPIC", os.path.join(BASE, "scripts", "wb_templates.c"), "-o", _so, "-lm"], check=True)
LIB = ctypes.CDLL(_so)
_d, _f = (np.ctypeslib.ndpointer(dtype=t, flags="C_CONTIGUOUS") for t in (np.float64, np.float32))
_i, _l, _x = ctypes.c_int, ctypes.c_long, ctypes.c_double
LIB.orbits.argtypes = [_l, ctypes.c_uint64, _x, _x, _i, _d, _d, _x, _x, _x, _x, _x, _i, _i, _x, _i, _d]
LIB.pair_tensor.argtypes = [_l] + [_i] * 8 + [_f, _f] + [_x] * 7 + [_d] * 6 + [_f]
LIB.pair_tensor.restype = None
LIB.loglike.argtypes = [_l, _i, _i, _i, _i, _f] + [_d] * 4 + [_x] * 4 + [_d]
LIB.loglike.restype = _x
G_MW = 1.917e-10


# ------------------------------------------------------------------ gravity
def _amas():
    s = importlib.util.spec_from_file_location("amas32", os.path.join(BASE, "scripts", "32_tour10_filtre_amas_v44.py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def boost_nodes(theory, g_mw=G_MW):
    """Angle-averaged boost B(ln r ; mass nodes) on LR. theory: "simple" (QUMOND, a0 = 1.2e-10, 1.785 a0) or a value of xi in kau."""
    m = _amas()
    a = m.audit
    lr = a._LR
    out = []
    for lnm in LM:
        mass = math.exp(lnm)
        b = a.boost_simple_qumond(np.exp(lr), np.full(len(lr), mass)) if theory == "simple" else m.boost_curve(float(theory) * a.KAU, mass, g_mw, "QUMOND")
        out.append(np.interp(LR, lr, b))
    return np.array(out)


def force_tables(b, amp):
    """Boost with amplitude amp in velocity, and r phi(r) = - r int_r^inf B / r^2 dr."""
    ba = np.maximum(1 + amp * (np.sqrt(b) - 1), 0.3) ** 2
    r = np.exp(LR)
    f = ba / r                                      # B / r^2 * r (d ln r)
    c = np.concatenate([[0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(LR))])
    return ba, -r * (c[-1] - c + ba[-1] / r[-1])


def _template(arg):
    b, amp, n, seed = arg
    ba, rphi = force_tables(b, amp)
    h = np.zeros(NS * NE * NU)
    dls = LS[1] - LS[0]
    LIB.orbits(n, seed, LR[0], LR[1] - LR[0], len(LR), ba, rphi, MD["axis_slope"], *MD["axis_range_kau"], LS[0] - 0.5 * dls, dls, NS, NE, DU, NU, h)
    h = h.reshape(NS, NE, NU)
    return h / h.sum(-1, keepdims=True)


def rice():
    """p(v | u, tau) for a 2D velocity u blurred by an isotropic Gaussian of width tau per axis: [tau][u][v], and its cumulative in v."""
    u = (np.arange(NU) + 0.5) * DU
    fine = 5
    v = (np.arange((NV - 1) * fine + 1)) * DV / fine
    P, C = np.empty((NT, NU, NV)), np.empty((NT, NU, NV))
    for i, t in enumerate(np.exp(LT)):
        p = v[None] / t**2 * np.exp(-0.5 * ((v[None] - u[:, None]) / t) ** 2) * i0e(v[None] * u[:, None] / t**2)
        c = np.concatenate([np.zeros((NU, 1)), np.cumsum(0.5 * (p[:, 1:] + p[:, :-1]), axis=1) * DV / fine], axis=1)
        P[i], C[i] = p[:, ::fine], c[:, ::fine]
    return P, C


def amp_nodes(theory):
    if theory == "simple":
        return np.array([-1.0, -0.5, 0.0, 0.5, 1.0, 1.5])
    a = R18["alpha_vcg_g1.917"].get(f"{float(theory):.1f}") or 0.25
    return np.array([-2, -1, 0, 1, 2, 3]) * max(1.0, 0.176 / a)


def tables(theory, g_mw=G_MW, n=1_500_000, seed=18):
    """Templates and blurred tables P, C [amp][mass][sep][ecc][tau][v] (float32), cached."""
    tag = f"{theory}_{g_mw:.3e}_{n}"
    path = os.path.join(CACHE, f"hist_{tag}.npy")
    amps = amp_nodes(theory)
    if os.path.exists(path):
        H = np.load(path)
    else:
        b = boost_nodes(theory, g_mw)
        with Pool(2) as p:
            H = np.array(p.map(_template, [(b[j], a, n, seed) for a in amps for j in range(NM)], chunksize=1)).reshape(len(amps), NM, NS, NE, NU).astype(np.float32)
        np.save(path, H)
    P, C = rice()
    F = H.reshape(-1, NU)
    # [rows][tau][v]
    out = [np.ascontiguousarray(np.einsum("ru,tuv->rtv", F, X.astype(np.float32), optimize=True).reshape(len(amps), NM, NS, NE, NT, NV)) for X in (P, C)]
    return {"theory": theory, "amps": amps, "H": H, "P": out[0], "C": out[1]}


# ------------------------------------------------------------------ pairs and likelihood
def load_dr4(with_velocity=False):
    z = np.load(os.path.join(BASE, R18["dr4_pairs"]["file"]))
    d = {k: z[k].astype(float) for k in ("d_pc", "s_kAU", "M_tot", "v_circ", "cov_aa", "cov_dd")}
    out = {"s": d["s_kAU"], "M": d["M_tot"], "d": d["d_pc"], "sig": np.sqrt(0.5 * (d["cov_aa"] + d["cov_dd"])) / d["v_circ"]}
    out["ceil"] = np.sqrt(MD["selection_ceiling_msun"] / out["M"]) + 2 * MD["edr3_over_dr4_error"] * out["sig"]
    if with_velocity:
        out["v"] = z["v_tilde"].astype(float)
    return out


def select(d, ranges, dmax=1e9):
    k = np.zeros(len(d["s"]), bool)
    for a, b in ranges:
        k |= (d["s"] >= a) & (d["s"] < b)
    k &= d["d"] < dmax
    if "v" in d:
        k &= (d["v"] < d["ceil"]) & (d["v"] > 0)
    return {x: y[k] for x, y in d.items()}


OFFICIAL = [MD["calibration_kau"], MD["test_kau"]]


class Fit:
    """Likelihood of a set of pairs for one theory with a free amplitude."""

    def __init__(self, d, tab):
        self.d, self.tab, self.n = d, tab, len(d["s"])
        self.lm, self.ls = np.ascontiguousarray(np.log(d["M"])), np.ascontiguousarray(np.log(d["s"]))
        vc = VUNIT * np.sqrt(d["M"] / d["s"])
        tau = np.sqrt(d["sig"][:, None] ** 2 + (np.concatenate([[0], KICK])[None] / vc[:, None]) ** 2)
        self.na = len(tab["amps"])
        self.V = np.empty(self.n * NC * len(NUG) * self.na * NE, dtype=np.float32)
        LIB.pair_tensor(self.n, NC, NE, len(NUG), self.na, NM, NS, NT, NV, tab["P"], tab["C"], DV, LT[0], LT[1] - LT[0], LM[0], LM[1] - LM[0], LS[0], LS[1] - LS[0],
                        self.lm, self.ls, np.ascontiguousarray(d["v"]), np.ascontiguousarray(d["ceil"]), np.ascontiguousarray(tau), NUG, self.V)
        self.pch = 2 * d["v"] / d["ceil"] ** 2
        self.gch = (d["s"] / 10) ** MD["chance_slope"]
        self.a0, self.da = tab["amps"][0], tab["amps"][1] - tab["amps"][0]
        self.free_eta1, self.kicks = True, np.ones(len(KICK), bool)

    def lnl(self, th):
        return LIB.loglike(self.n, NC, NE, len(NUG), self.na, self.V, self.lm, self.ls, self.pch, self.gch, NUG[0], NUG[1] - NUG[0], self.a0, self.da, np.ascontiguousarray(th))

    def lnp(self, th):
        w = th[4:4 + len(KICK)]
        lo, hi = MD["velocity_scale_range"]
        if not (lo <= th[0] <= hi and MD["eta0_range"][0] <= th[2] <= MD["eta0_range"][1] and np.all(w >= 0) and w.sum() < 0.8 and 0 <= th[-2] <= MD["chance_max_at_10kau"] and self.tab["amps"][0] <= th[-1] <= self.tab["amps"][-1]):
            return -np.inf
        if (not self.free_eta1 and th[3] != 0) or np.any(w[~self.kicks] != 0):
            return -np.inf
        return self.lnl(th) - 0.5 * (th[1] / MD["mass_slope_sigma"]) ** 2 - 0.5 * (th[3] / MD["eta1_sigma"]) ** 2

    def start(self, amp=0.0):
        w = np.where(self.kicks, [0.03, 0.03, 0.04, 0.04, 0.02], 0.0)
        return np.concatenate([[1.0, 0.0, 1.0, 0.1 if self.free_eta1 else 0.0], w, [0.02, amp]])

    def _active(self):
        k = np.ones(len(NAMES), bool)
        k[3] = self.free_eta1
        k[4:4 + len(KICK)] = self.kicks
        return k

    def maximise(self, th0, fix_amp=None):
        act = self._active()
        if fix_amp is not None:
            act[-1] = False
        lo = np.array([MD["velocity_scale_range"][0], -0.3, 0, -1.2] + [0] * len(KICK) + [0, self.tab["amps"][0]])
        hi = np.array([MD["velocity_scale_range"][1], 0.3, 2.5, 1.2] + [0.7] * len(KICK) + [0.5, self.tab["amps"][-1]])
        full = np.array(th0, float)
        if fix_amp is not None:
            full[-1] = fix_amp

        scale = np.array([0.005, 0.02, 0.1, 0.1] + [0.02] * len(KICK) + [0.005, 0.2 * abs(self.da)])[act]
        lo, hi = lo[act] / scale, hi[act] / scale

        def f(y):
            t = full.copy()
            t[act] = y * scale
            q, pen = t[4:4 + len(KICK)].sum(), 0.0
            if q > 0.79:                             # prior: hidden companions below 0.8 in total
                t[4:4 + len(KICK)] *= 0.79 / q
                pen = 1e3 * (q - 0.79)
            return -(self.lnl(t) - 0.5 * (t[1] / MD["mass_slope_sigma"]) ** 2 - 0.5 * (t[3] / MD["eta1_sigma"]) ** 2) + pen

        def grad(y, h=0.05):                         # central differences in units of the expected errors, one-sided at the bounds
            g = np.empty(len(y))
            for k in range(len(y)):
                a, b = y.copy(), y.copy()
                a[k], b[k] = max(y[k] - h, lo[k]), min(y[k] + h, hi[k])
                g[k] = (f(b) - f(a)) / (b[k] - a[k]) if b[k] > a[k] else 0.0
            return g
        y = np.clip(full[act] / scale, lo, hi)
        for _ in range(3):
            r = minimize(f, y, jac=grad, method="L-BFGS-B", bounds=list(zip(lo, hi)), options={"maxiter": 150, "ftol": 1e-11, "gtol": 1e-3})
            done = abs(f(y) - r.fun) < 0.02
            y = r.x
            if done:
                break
        full[act] = y * scale
        return full, -float(f(y))

    def profile(self, ngrid=11):
        """Profile likelihood of the amplitude on a grid (warm starts in both directions): best value, error from 2 Delta ln L = 1, and 2 Delta ln L at A = 0 and 1."""
        lo, hi = self.tab["amps"][0], self.tab["amps"][-1]
        th, best = self.maximise(self.start())
        grid = np.unique(np.concatenate([np.linspace(lo, hi, ngrid), [0.0, min(1.0, hi)]]))
        val, arg = {}, {}
        for side in (grid[grid >= th[-1]], grid[grid < th[-1]][::-1]):
            t = th
            for a in side:
                t, l = self.maximise(t, a)  # noqa: E741
                val[a], arg[a] = l, t
        k = max(val, key=val.get)
        if val[k] > best + 0.05:
            th, best = self.maximise(arg[k])
        x, y = np.array(sorted(list(val) + [th[-1]])), None
        y = np.array([best if q == th[-1] else val[q] for q in x])
        q = 2 * (y.max() - y)
        A = float(x[q.argmin()])
        up, dn = x[q.argmin():], x[:q.argmin() + 1][::-1]

        def cross(u, v):                             # A where 2 Delta ln L = 1, linear in its square root
            z = np.sqrt(np.maximum(v, 0))
            m = np.where(z >= 1)[0]
            return float(abs(np.interp(1, z[m[0] - 1:m[0] + 1], u[m[0] - 1:m[0] + 1]) - A)) if len(m) and m[0] > 0 else None
        e = [cross(up, q[q.argmin():]), cross(dn, q[:q.argmin() + 1][::-1])]
        ok = [v for v in e if v is not None]
        return {"A": A, "up": e[0], "down": e[1], "sigma": float(np.mean(ok)) if ok else None, "lnL": float(y.max()), "m2dlnL_at_0": float(q[np.where(x == 0.0)[0][0]]), "m2dlnL_at_1": float(q[np.where(x == min(1.0, hi))[0][0]]),
                "curve": [x.tolist(), q.tolist()], "theta": [float(v) for v in th]}


# ------------------------------------------------------------------ mocks
TRUE = np.array([1.0, 0.0, 1.2, 0.2, 0.03, 0.03, 0.04, 0.04, 0.02, 0.02])


def mock(d, tab, ia, rng, th=TRUE):
    """Velocities drawn for the real separations, masses and errors ; ia: index of the amplitude node. Independent of the blurred tables."""
    n = len(d["s"])
    cdf = np.cumsum(tab["H"][ia].astype(float), axis=-1)
    v = np.full(n, np.nan)
    eta = np.maximum(th[2] + th[3] * np.log10(d["s"] / 1.5), -0.9)
    w = np.concatenate([[1 - th[4:9].sum()], th[4:9]])
    vc = VUNIT * np.sqrt(d["M"] / d["s"])
    f = np.minimum(th[9] * (d["s"] / 10) ** MD["chance_slope"], 0.9)
    ch = rng.random(n) < f
    comp = rng.choice(NC, n, p=w)
    ie = np.minimum((rng.random(n) ** (1 / (1 + eta)) * NE).astype(int), NE - 1)
    todo = np.arange(n)
    while len(todo):
        i = todo
        jm = np.clip((np.log(d["M"][i]) - LM[0]) / (LM[1] - LM[0]), 0, NM - 1.000001)
        js = np.clip((np.log(d["s"][i]) - LS[0]) / (LS[1] - LS[0]), 0, NS - 1.000001)
        jm = (jm + rng.random(len(i))).astype(int)      # stochastic interpolation between nodes
        js = (js + rng.random(len(i))).astype(int)
        c = cdf[np.minimum(jm, NM - 1), np.minimum(js, NS - 1), ie[i]]
        u = ((c < rng.random(len(i))[:, None] * c[:, -1:]).sum(1) + rng.random(len(i))) * DU
        t = np.sqrt(d["sig"][i] ** 2 + (np.concatenate([[0], KICK])[comp[i]] / vc[i]) ** 2)
        x = np.hypot(u + t * rng.standard_normal(len(i)), t * rng.standard_normal(len(i)))
        x = np.where(ch[i], d["ceil"][i] * np.sqrt(rng.random(len(i))), x)
        ok = (x < d["ceil"][i]) & (x < DV * (NV - 2))
        v[i[ok]] = x[ok]
        todo = i[~ok]
    return {**d, "v": v}


_G = {}


def _one_mock(arg):
    truth, k = arg
    d, tabs = _G["d"], _G["tabs"]
    rng = np.random.default_rng([18, k, {"newton": 0, "9.5": 1, "simple": 2}[truth]])
    src = tabs["simple"] if truth == "newton" else tabs[truth]
    m = mock(d, src, int(np.argmin(abs(src["amps"] - (0 if truth == "newton" else 1)))), rng)
    out = {"truth": truth}
    for t in ("simple", "9.5"):
        r = Fit(m, tabs[t]).profile(6)
        out[t] = {q: r[q] for q in ("A", "sigma", "m2dlnL_at_0", "m2dlnL_at_1")}
        out[t]["f_triple"] = float(sum(r["theta"][4:9]))
    return out


def checks(tab):
    """Newtonian templates against direct Kepler orbits, and one modified orbit family against a leapfrog integration."""
    rng = np.random.default_rng(3)
    n = 4_000_000
    a = np.exp(rng.uniform(math.log(0.1), math.log(300), n))
    w = a ** (1 - MD["axis_slope"])
    e = rng.random(n)
    M = rng.uniform(0, 2 * np.pi, n)
    E = M + e * np.sin(M)
    for _ in range(30):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    r = a * (1 - e * np.cos(E))
    vr = np.sqrt(a) * e * np.sin(E) / r
    vt = np.sqrt(a * (1 - e**2)) / r
    c, p = rng.uniform(-1, 1, n), rng.uniform(0, 2 * np.pi, n)
    sn = np.sqrt(1 - c**2)
    s = r * sn
    u = np.hypot(vr * sn + vt * np.cos(p) * c, vt * np.sin(p)) * np.sqrt(s)
    out = {}
    for js, ie in ((6, 3), (12, 9)):
        lo, hi = np.exp(LS[js] - 0.5 * (LS[1] - LS[0])), np.exp(LS[js] + 0.5 * (LS[1] - LS[0]))
        k = (s >= lo) & (s < hi) & (e >= ie / NE) & (e < (ie + 1) / NE)
        h = tab["H"][int(np.argmin(abs(tab["amps"]))), 3, js, ie]
        mean = float((h * (np.arange(NU) + 0.5) * DU).sum() / h.sum())
        out[f"newton_mean_u_s{js}_e{ie}"] = [mean, float(np.average(u[k], weights=w[k]))]
    return out


def leapfrog_check(theory="9.5"):
    """Mean projected u of circular-ish to eccentric orbits (a = 15 kau, e = 0.5, 1.19 Msun) : quadrature of the C code against a direct integration."""
    b = boost_nodes(theory)[3]
    M = 1.0                                          # the mass only scales velocities, the boost table carries its own mass
    ba, rphi = force_tables(b, 1.0)
    acc = lambda x: -M * np.interp(0.5 * np.log((x**2).sum()), LR, ba) * x / (x**2).sum() ** 1.5  # noqa: E731
    a, e = 15.0, 0.5
    vc = math.sqrt(np.interp(math.log(a), LR, ba) * M / a)
    x, v = np.array([a, 0.0]), vc * np.array([-e, math.sqrt(1 - e**2)])
    dt = 2 * math.pi * a / vc / 4000
    r, sp = [], []
    f = acc(x)
    for _ in range(120000):
        v = v + 0.5 * dt * f
        x = x + dt * v
        f = acc(x)
        v = v + 0.5 * dt * f
        r.append(math.hypot(*x))
        sp.append((v**2).sum())
    r, sp = np.array(r), np.array(sp)
    E = sp / 2 + np.interp(np.log(r), LR, rphi) / r
    # same averages by the quadrature used in C
    E0, L = vc**2 / 2 + np.interp(math.log(a), LR, rphi) / a, a * vc * math.sqrt(1 - e**2)
    k = np.where((r[1:-1] >= r[:-2]) & (r[1:-1] > r[2:]))[0] + 1      # apocentres: average over a whole number of radial periods
    r, sp = r[k[0]:k[-1]], sp[k[0]:k[-1]]
    x = np.pi * (np.arange(20000) + 0.5) / 20000
    f2 = lambda q: 2 * (E0 - np.interp(math.log(q), LR, rphi) / q) - (L / q) ** 2  # noqa: E731
    r1, r2 = brentq(f2, 0.1 * a, a, xtol=1e-13), brentq(f2, a, 10 * a, xtol=1e-13)
    mid = 0.5 * (r2 + r1) - 0.5 * (r2 - r1) * np.cos(x)
    vr = np.sqrt(np.maximum(2 * (E0 - np.interp(np.log(mid), LR, rphi) / mid) - (L / mid) ** 2, 1e-12))
    wt = np.sin(x) / vr
    return {"energy_drift": float(E.std() / abs(E.mean())), "mean_r": [float(r.mean()), float((wt * mid).sum() / wt.sum())], "mean_v2r": [float((sp * r).mean()), float((wt * (vr**2 + (L / mid) ** 2) * mid).sum() / wt.sum())]}


def main(nm=10):
    d = select(load_dr4(), OFFICIAL)
    assert "v" not in d
    tabs = {t: tables(t) for t in ("simple", "9.5")}
    out = {"script": "scripts/56_tour18_binaires_modele_v44.py", "n_pairs": int(len(d["s"])), "n_calibration": int((d["s"] < 2).sum()), "n_test": int((d["s"] >= 5).sum()), "checks": {**checks(tabs["simple"]), "leapfrog": leapfrog_check()}, "true_nuisance": TRUE.tolist()}
    b = {t: boost_nodes(t)[3] for t in ("simple", "8.3", "9.5", "14.0")}
    out["velocity_boost_1.19Msun"] = {t: {f"{r:g}": float(np.sqrt(np.interp(math.log(r), LR, x)) - 1) for r in (1, 2, 5, 10, 20, 30)} for t, x in b.items()}
    _G.update(d=d, tabs=tabs)
    with Pool(2) as p:
        res = p.map(_one_mock, [(t, k) for k in range(nm) for t in ("newton", "9.5", "simple")], chunksize=1)
    out["mocks"] = {}
    for t in ("newton", "9.5", "simple"):
        q = [r for r in res if r["truth"] == t]
        out["mocks"][t] = {"n": len(q)}
        for h in ("simple", "9.5"):
            A = np.array([r[h]["A"] for r in q])
            out["mocks"][t][h] = {"A_mean": float(A.mean()), "A_std": float(A.std(ddof=1)), "sigma_mean": float(np.mean([r[h]["sigma"] for r in q if r[h]["sigma"]])), "rejects_0_at_3sigma": float(np.mean([r[h]["m2dlnL_at_0"] >= 9 for r in q])),
                                  "rejects_1_at_3sigma": float(np.mean([r[h]["m2dlnL_at_1"] >= 9 for r in q])), "f_triple_mean": float(np.mean([r[h]["f_triple"] for r in q]))}
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(json.dumps(o, indent=0, ensure_ascii=False))
