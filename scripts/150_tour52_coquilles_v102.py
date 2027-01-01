#!/usr/bin/env python3
"""Note V102, tour 52, volet A2 : la poussière du khronon suivie dans 175 galaxies, de z = 49 à aujourd'hui. MOND se forme-t-il ?

    python scripts/150_tour52_coquilles_v102.py checks    # environ 5 min : cas connus, et calage du moment cinétique sur la matière noire froide
    python scripts/150_tour52_coquilles_v102.py           # environ 1 h : les 175 galaxies, la fonction de Gemini et la matière noire froide
    python scripts/150_tour52_coquilles_v102.py variantes # environ 1 h 30 : une galaxie sur sept, autres fonctions, variantes prévues, contrôles après coup
    python scripts/150_tour52_coquilles_v102.py gaz       # environ 5 min : après coup, le gaz invisible de la variante « gaz libre »
Sorties : results/tour52_coquilles_gaz_v102.json, results/tour52_coquilles_controles_v102.json, tour52_coquilles_v102.json, tour52_coquilles_variantes_v102.json. Hors audit, gcc.
"""
import ctypes
import importlib.util
import json
import math
import os
import subprocess
import sys
import tempfile
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import brentq
from scipy.special import erf

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour52_{n}_v102.json")  # noqa: E731
_s = importlib.util.spec_from_file_location("t147", os.path.join(BASE, "scripts", "147_tour51_simulation_v101.py"))
N = importlib.util.module_from_spec(_s)
sys.modules["t147"] = N
_s.loader.exec_module(N)
S, M = N.S, N.M
P = M.LIT["round52"]
Q, CRIT = P["shells"], P["criterion"]
RHO_M = M.OM * 3 * M.H0**2 / (8 * math.pi * M.G)                     # comoving mean matter density, Msun / Mpc^3
RHO_D = RHO_M * M.OD / M.OM
RHO_C = 3 * M.H0**2 / (8 * math.pi * M.G)
OUTER = 30.0                                                         # Lagrangian mass followed, in units of the halo
_d, _i = ctypes.c_double, ctypes.c_int
_DP, _IP = ctypes.POINTER(_d), ctypes.POINTER(_i)
_p = lambda v: v.ctypes.data_as(_DP)  # noqa: E731
_LIB = None


class Par(ctypes.Structure):
    _fields_ = [(k, _i) for k in ("np", "nc", "steps", "m", "nout", "ngal", "khronon", "gravity", "hold")] + [(k, _d) for k in (
        "x0", "x1", "G", "rhod", "rhom", "h0", "om", "ol", "rad", "a0", "od", "y0", "h", "a_avg", "j", "a_start", "a_end", "fric", "a_fric")]


def lib():
    global _LIB
    if _LIB is None:
        so = os.path.join(tempfile.gettempdir(), f"shells_v102_{os.getpid()}.so")
        subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", so, os.path.join(BASE, "scripts", "shells_v102.c"), "-lm"], check=True)
        _LIB = ctypes.CDLL(so)
        os.remove(so)
    return _LIB


def medium(name):
    """s(n) up to very high densities: a single shell in the innermost cell, at early times, goes beyond the table of the box."""
    p = N.functions()[name]
    return N.Medium((lambda n: N.F.shape(p, n)) if p[0] < 1e-3 else (lambda n: M.DBI(*p).s(M.I0 * n)), 1 << 16, 1e15)


# --- history of the halo -------------------------------------------------------------------------------------------------------------------------------------

_LZ = np.linspace(0, math.log(50), 400)
_DZ = np.array([S.linear_growth(math.exp(q) - 1)[0] for q in _LZ])   # D(z) / D(0)
growth = lambda z: np.interp(np.log1p(z), _LZ, _DZ)  # noqa: E731
_LM = np.linspace(math.log(1e4), math.log(1e17), 200)
_SM = np.log(S.sigma_m(np.exp(_LM)))
sig = lambda m: np.exp(np.interp(np.log(m), _LM, _SM))  # noqa: E731
DC = 1.686


def linear_profile(m0, m):
    """Overdensity of linear theory today inside the mass m: median history of the halo inside, mean shape of a peak outside."""
    f = np.minimum(m / m0, 1.0)
    al, p, q = Q["alpha"]
    w = np.sqrt(2 * np.log(al * np.exp(-q * f**3) / f**p + 1))
    inn = DC + w * np.sqrt(np.maximum(sig(f * m0) ** 2 - sig(m0) ** 2, 0))
    k = np.geomspace(1e-4, 3e2, 3000)
    d2 = S.delta2(k)
    win = lambda x: np.where(x < 1e-2, 1 - x * x / 10, 3 * (np.sin(x) - x * np.cos(x)) / np.maximum(x, 1e-9) ** 3)  # noqa: E731
    r0 = (3 * m0 / (4 * math.pi * RHO_M)) ** (1 / 3)
    w0 = win(k * r0)
    x = np.geomspace(1, OUTER * 2, 60)
    cr = np.array([np.trapezoid(d2 * w0 * win(k * r0 * u ** (1 / 3)), np.log(k)) for u in x])
    out = DC * np.interp(np.log(np.maximum(m / m0, 1)), np.log(x), cr / cr[0])
    return np.where(m <= m0, inn, out)


def progenitor(m0, a):
    """Mass of the main halo at scale factor a, over m0."""
    f = np.geomspace(1e-5, 1, 400)
    d = DC / linear_profile(m0, f * m0)                              # growth factor when it formed
    return np.interp(growth(1 / a - 1), d[::1], f, left=0.0)


def hubble(a):
    return M.H0 * np.sqrt(M.OM / a**3 + M.OR / a**4 + M.OL)


def shells(m0, n_in, n_out, a, seed, gas=False):
    """Positions and velocities at scale factor a: spherical collapse to second order. Labels: mass inside."""
    e = np.r_[m0 * np.linspace(0, 1, n_in + 1) ** 2, m0 * np.geomspace(1, OUTER * 1.3, n_out + 1)[1:]]
    lab, dm = 0.5 * (e[1:] + e[:-1]), np.diff(e)
    dl = np.minimum(linear_profile(m0, lab) * growth(1 / a - 1), 0.8)
    f = S.linear_growth(1 / a - 1)[1]
    q = (3 * lab / (4 * math.pi * RHO_M)) ** (1 / 3)
    x = q * (1 - dl / DC) ** (DC / 3)
    v = -(a**2) * x * hubble(a) * f * dl / 3 / (1 - dl / DC)
    fr = (M.OB if gas else M.OD) / M.OM
    rnd = -np.log(np.random.default_rng(5200 + seed).uniform(1e-12, 1, len(x)))
    return x, v, dm * fr, np.where(gas & (lab < m0), -lab, lab), rnd


def simulate(med, m0, rout, gal=None, j=0.0, hold=True, n=None, steps=None, cells=None, a0=None, a1=1.0, seed=0, avg=None, full_from=None, fric_gyr=None, z_fric=0.0, share200=1.0):
    """One halo. med: Medium or None (cold dust). gal: (r_kpc, mass inside) of the galaxy today. Returns masses inside the physical radii rout (kpc), averaged.
    m0: mass inside the shell that collapses today ; share200 of it lies within r200, measured on cold matter."""
    n, steps, nc = n or Q["n_dust"], steps or Q["steps"], cells or Q["cells"]
    a0 = a0 or 1 / (1 + Q["z_start"])
    d = shells(m0, n * 3 // 4, n // 4, a0, seed)
    g = shells(m0, Q["n_gas"] * 3 // 4, Q["n_gas"] // 4, a0, seed + 1, gas=True)
    x, v, w, lab, rnd = (np.r_[u, t].astype(float) for u, t in zip(d, g))
    kind = np.r_[np.zeros(len(d[0]), np.int32), np.ones(len(g[0]), np.int32)]
    L, tn = np.zeros(len(x)), np.zeros(len(x), np.int32)
    la = math.log(a0) + math.log(a1 / a0) / steps * (np.arange(steps) + 0.5)
    a = np.exp(la)
    fm = progenitor(m0, a)
    rc = RHO_C * (M.OM / a**3 + M.OR / a**4 + M.OL)
    x2 = (3 * np.maximum(fm * m0 * share200, 1.0) / (800 * math.pi * rc)) ** (1 / 3) / a
    if gal is None:
        lr, mg, ng, mb = np.zeros(2), np.zeros(2), 0, 0.0
    else:
        lr = np.linspace(math.log(gal[0][0] / 1e3), math.log(gal[0][-1] / 1e3), 600)
        mg, ng = np.interp(lr, np.log(gal[0] / 1e3), gal[1]), 600
        mb = gal[1][-1]
    gr = fm if full_from is None else np.where(1 / a - 1 <= full_from, 1.0, fm / progenitor(m0, np.array([1 / (1 + full_from)]))[0])
    gr = np.minimum(gr, 1.0)
    wg = np.clip(1 - mb * gr / (m0 * M.OB / M.OM), 0, 1)
    tmp = med or N.Medium(lambda q: 1e-6 * q)
    ga = Q["average_gyr"] if avg is None else avg
    t0 = 977.8 / M.H0                                                # Gyr
    aa = np.linspace(0.3, a1, 4000)
    lag = np.cumsum((t0 * M.H0 / (aa * hubble(aa)) * np.gradient(aa))[::-1])[::-1]
    r = np.asarray(rout, float) / 1e3
    p = Par(len(x), nc, steps, tmp.m, len(r), ng, int(med is not None), 1, int(hold), Q["r_min_kpc"] / 1e3 / 2, (3 * m0 * OUTER / (4 * math.pi * RHO_M)) ** (1 / 3), M.G, RHO_D, RHO_M, M.H0, M.OM, M.OL, M.OR, M.A0, M.OD,
            tmp.y0, tmp.h, float(np.interp(-ga, -lag, aa)), j, a0, a1, 0.0 if fric_gyr is None else 977.8 / fric_gyr, 1 / (1 + z_fric))
    mo, mk, mh, st = np.zeros(len(r)), np.zeros(len(r)), np.zeros(len(r)), np.zeros(8)
    at = np.zeros(len(x))
    lib().evolve(ctypes.byref(p), _p(x), _p(v), _p(L), _p(w), _p(lab), _p(rnd), kind.ctypes.data_as(_IP), tn.ctypes.data_as(_IP), _p(tmp.n), _p(tmp.s), _p(lr), _p(mg), _p(x2), _p(gr), _p(wg), _p(r), _p(mo), _p(mk), _p(mh), _p(st), _p(at))
    return {"dust": mo, "bare": mk, "gas": mh, "stat": {"worst": st[0], "iterations": st[1] / steps, "bad": int(st[2]), "snapshots": int(st[3]), "stages": int(st[4]), "kept": int(st[5]), "parked": float(st[6])}, "a_turn": at, "x": x, "v": v, "L": L}


# --- known cases ---------------------------------------------------------------------------------------------------------------------------------------------

def _raw(par, x, v, L, w, lab, rnd=None, kind=None, rout=(50.0,), med=None, lr=None, mg=None):
    """Bare call for the simple cases."""
    n = len(x)
    steps = par["steps"]
    tmp = med or N.Medium(lambda q: 1e-6 * q)
    r = np.asarray(rout, float) / 1e3
    base = dict(np=n, nc=400, m=tmp.m, nout=len(r), ngal=0 if lr is None else len(lr), khronon=int(med is not None), gravity=1, hold=0, x0=5e-4, x1=5.0, G=M.G, rhod=RHO_D, rhom=RHO_M, h0=M.H0, om=M.OM, ol=M.OL, rad=M.OR, a0=M.A0, od=M.OD,
                y0=tmp.y0, h=tmp.h, a_avg=0.99, j=0.0, a_start=0.02, a_end=1.0, fric=0.0, a_fric=1.0)
    base.update(par)
    p = Par(**base)
    z, u, o = np.zeros(steps), np.ones(steps), [np.zeros(len(r)) for _ in range(3)]
    st, tn, at = np.zeros(8), np.zeros(n, np.int32), np.zeros(n)
    kind = np.zeros(n, np.int32) if kind is None else kind
    lr = np.zeros(2) if lr is None else lr
    mg = np.zeros(2) if mg is None else mg
    lib().evolve(ctypes.byref(p), _p(x), _p(v), _p(L), _p(w), _p(lab), _p(np.ones(n) if rnd is None else rnd), kind.ctypes.data_as(_IP), tn.ctypes.data_as(_IP), _p(tmp.n), _p(tmp.s), _p(lr), _p(mg), _p(z), _p(u), _p(u), _p(r), *(_p(q) for q in o), _p(st), _p(at))
    return o, st, at


def check_top_hat():
    """Uniform sphere, Einstein-de Sitter: date of the turnaround from the cycloid."""
    m0, a0, dl, n = 1e12, 0.02, 0.05, 4000
    rm = 3 * M.H0**2 / (8 * math.pi * M.G)
    e = m0 * np.linspace(0, 1, n + 1)
    lab = 0.5 * (e[1:] + e[:-1])
    x = (3 * lab / (4 * math.pi * rm)) ** (1 / 3) * (1 + dl) ** (-1 / 3)
    h = M.H0 * a0**-1.5
    v = np.zeros(n)                                                  # comoving with the background: pure Hubble flow, denser sphere
    r, rd = a0 * (3 * m0 / (4 * math.pi * rm)) ** (1 / 3) * (1 + dl) ** (-1 / 3), None
    rd = h * r
    en = 0.5 * rd**2 - M.G * m0 / r
    rmax = -M.G * m0 / en
    th = math.acos(1 - 2 * r / rmax)
    b = rmax / 2 / math.sqrt(M.G * m0 / (rmax / 2))
    t = 2 / 3 / h + b * (math.pi - (th - math.sin(th)))
    exact = (1.5 * M.H0 * t) ** (2 / 3)
    _, _, at = _raw(dict(steps=8000, om=1.0, ol=0.0, rad=0.0, rhom=rm, a_start=a0, x1=1.2 * x[-1]), x, v, np.zeros(n), np.diff(e), lab)
    q = np.percentile(at[n // 100:-n // 10], (0, 50, 100))
    return {"turnaround_a": q.tolist(), "exact": exact, "ok": bool(np.max(np.abs(q / exact - 1)) < 0.005)}


def check_free():
    """Free dust released from the centre at z = 2.4: share left inside 50 and 200 kpc today."""
    q, out, worst = P["free_dust"], [], 0
    a0 = 1 / (1 + q["z"])
    a = np.linspace(a0, 1, 20001)
    k = float(np.trapezoid(1 / (a**3 * hubble(a)), a)) * a0 * 1e3    # comoving kpc today per km/s
    g = np.random.default_rng(1)
    for s in q["sigma_kms"]:
        u = g.normal(0, s, (400000, 3))
        n = len(u)
        x = np.full(n, 1e-5)
        _raw(dict(steps=300, a_start=a0, gravity=0, a_avg=0.9999, x1=20.0), x, a0 * u[:, 0], 1e-5 * a0 * np.hypot(u[:, 1], u[:, 2]), np.ones(n), np.ones(n))
        for R in q["r_kpc"]:
            y = R / (k * s * math.sqrt(2))
            ex, m = float(erf(y) - 2 / math.sqrt(math.pi) * y * math.exp(-y * y)), float(np.mean(x < R / 1e3))
            err = math.sqrt(max(ex, 1e-9) / n)
            out.append({"sigma": s, "r_kpc": R, "here": m, "exact": ex})
            if ex > 2e-3:                                            # enough particles for 5 %
                worst = max(worst, max(abs(m / ex - 1) - 2 * err / ex, 0))
    return {"kpc_per_kms": k, "rows": out, "ok": bool(worst < 0.05 and abs(k / q["gemini_kpc_per_kms"] - 1) < 0.01)}


def field(med, nin, a, nc=400, x0=5e-4, x1=3.0):
    o = [np.zeros(nc) for _ in range(5)]
    e = _d()
    it = lib().field(nc, _d(x0), _d(x1), _p(nin), _d(1.5 * M.H0**2 * M.OD * a**2), _d(a * M.A0), _d(float(med.at(a**-3))), _d(a**-3), med.m, _d(med.y0), _d(med.h), _p(med.n), _p(med.s), *(_p(q) for q in o), ctypes.byref(e))
    return dict(zip(("s", "ds", "n", "xc", "xf"), o), error=e.value, iterations=it)


def check_field():
    """A profile of s chosen in advance, its source computed on the same cells with numpy, and the solution found again."""
    r = {}
    for name, a in (("gemini_51", 1.0), ("gemini_51", 0.35), ("dbi_5.4", 1.0), ("best_50", 0.5)):
        med, nc = medium(name), 400
        g = field(med, np.full(nc, a**-3), a)
        xc, xf = g["xc"], np.r_[0, g["xf"]]
        s_out = float(med.at(a**-3))
        depth = 1.5e-6 * M.CL**2
        s0 = s_out + depth * np.exp(-xc / 0.3) * np.log1p(0.3 / (xc + 0.01)) / 3.4
        n0 = np.interp(s0, med.s, med.n)
        s0 = med.at(n0)
        d = np.r_[np.diff(xc), xf[-1] - xc[-1]]
        ds = (np.r_[s0[1:], s_out] - s0) / d
        x = ds / (a * M.A0)
        f = 4 * math.pi * xf[1:] ** 2 * np.sign(x) * S.flux(np.abs(x))[0] * a * M.A0 / (1.5 * M.H0**2 * M.OD * a**2)
        vol = 4 * math.pi / 3 * np.diff(xf**3)
        nin = n0 - (f - np.r_[0, f[:-1]]) / vol
        q = field(med, nin, a)
        w = 4 * math.pi * xc**2 * d
        er = math.sqrt(np.sum(w * (q["ds"] - ds) ** 2) / np.sum(w * ds**2))
        r[f"{name}, a = {a}"] = {"force_error": er, "largest": float(np.max(np.abs(q["ds"] - ds)) / np.max(np.abs(ds))), "iterations": q["iterations"], "solver": q["error"]}
    return {**r, "ok": bool(max(q["force_error"] for q in r.values()) < 1e-3)}


def check_equilibrium(rd=6.0, n=20000):
    """Dust placed at rest as MOND asks around 1e10 Msun (exponential profile, scale rd in kpc): gravity 5 billion years later."""
    med, mb, a0 = medium("gemini_51"), 1e10, 0.66
    enc = lambda q: mb * (1 - (1 + q / rd) * np.exp(-q / rd))  # noqa: E731
    rk, r = np.geomspace(0.02, 200, 400), np.geomspace(0.02, 3000, 20000)
    need = enc(r) * (M.nu(M.G * enc(r) / (r / 1e3) ** 2 / M.A0) - 1) + 4 * math.pi / 3 * RHO_D * (r / 1e3 / a0) ** 3
    e = np.interp(1000, r, need) * np.linspace(0, 1, n + 1) ** 3
    lab = 0.5 * (e[1:] + e[:-1])
    ph = np.interp(lab, need, r) / 1e3
    x, v = ph / a0, -(a0**2) * hubble(a0) * ph / a0                  # at rest in physical coordinates
    q = np.array([5.0, 10.0, 20.0, 50.0])
    o, st, _ = _raw(dict(steps=4000, a_start=a0, a_avg=0.93, x1=1.5), x, v, np.zeros(n), np.diff(e), lab, rout=q, med=med, lr=np.log(rk / 1e3), mg=enc(rk))
    g = 1 + (o[0] + 4 * math.pi / 3 * RHO_D * (q / 1e3 / 0.965) ** 3) / enc(q)
    ex = M.nu(M.G * enc(q) / (q / 1e3) ** 2 / M.A0)
    return {"scale_kpc": rd, "r_kpc": q.tolist(), "gravity_over_mond": (g / ex).tolist(), "stat": st[:4].tolist(), "ok": bool(np.max(np.abs(g / ex - 1)) < 0.02)}


def concentration(j, m0, seeds=(0, 1)):
    """NFW concentration from the mass inside a tenth of r200, cold matter, no galaxy, gas like dust."""
    r2 = (3 * m0 / (800 * math.pi * RHO_C)) ** (1 / 3) * 1e3
    rr = r2 * np.geomspace(0.03, 1.6, 60)
    o = np.mean([[q["dust"] * M.OM / M.OD for q in [simulate(None, m0, rr, j=j, hold=False, seed=s)]][0] for s in seeds], 0)
    mean = o / (4 * math.pi / 3 * (rr / 1e3) ** 3) / RHO_C
    r200 = float(np.interp(-200, -mean, rr))
    m200 = float(np.interp(r200, rr, o))
    x = float(np.interp(0.1 * r200, rr, o)) / m200
    nf = lambda q: math.log1p(q) - q / (1 + q)  # noqa: E731
    f = lambda c: nf(0.1 * c) / nf(c) - x  # noqa: E731
    c = brentq(f, 0.5, 100) if f(0.5) * f(100) < 0 else float("nan")
    return {"c": c, "m200_over_m0": m200 / m0}


def published_c(m):
    t = sys.modules.get("t76_v97") or M._load("t76_v97", "76_tour27_energie_bulle_v44.py")
    return t.halo(m)["c"]


def calibrate():
    """One number j, fixed on cold dust alone, for the mean of the two masses."""
    ms, rows = Q["c_masses"], []
    for j in (0.1, 0.15, 0.2, 0.3, 0.4, 0.5):
        q = [concentration(j, m) for m in ms]
        d = [math.log10(u["c"] / published_c(m)) for u, m in zip(q, ms)]
        rows.append({"j": j, "c": [u["c"] for u in q], "log_ratio": d, "m200_over_m0": [u["m200_over_m0"] for u in q]})
        print(rows[-1], flush=True)
    y = [np.mean(q["log_ratio"]) for q in rows]
    js = [q["j"] for q in rows]
    i = next((i for i in range(len(y) - 1) if y[i] * y[i + 1] <= 0), None)
    j = js[int(np.argmin(np.abs(y)))] if i is None else js[i] + (js[i + 1] - js[i]) * y[i] / (y[i] - y[i + 1])
    q = [concentration(j, m) for m in ms]
    d = [math.log10(u["c"] / published_c(m)) for u, m in zip(q, ms)]
    return {"rows": rows, "j": j, "published": [published_c(m) for m in ms], "final": q, "log_ratio": d, "ok": bool(max(map(abs, d)) < 0.10)}


def checks():
    r = {}
    for f in (check_top_hat, check_free, check_field, check_equilibrium, calibrate):
        r[f.__name__.replace("check_", "")] = f()
        print(f.__name__, json.dumps(r[f.__name__.replace("check_", "")], default=float)[:1200], flush=True)
    r["ok"] = all(q["ok"] for q in r.values())
    return r


# --- the 175 galaxies ----------------------------------------------------------------------------------------------------------------------------------------

EXTRA = (50.0, 100.0, 200.0)
_G = {}


def galaxy_table():
    if not _G:
        o = M.objects()["galaxies"]
        for i, q in enumerate(o["obj"]):
            r = o["r"][i] * 1e3
            d = np.loadtxt(os.path.join(BASE, "data", "sparc", q["name"] + "_rotmod.dat"), comments="#", ndmin=2)
            keep = d[:, 0] >= Q["r_min_kpc"]
            if keep.sum() < 2:
                keep = d[:, 0] > 0
            _G[q["name"]] = {"m0": q["halo"]["m200"], "gal": (r, np.maximum.accumulate(o["gb"][i] * o["r"][i] ** 2 / M.G)), "r": d[keep, 0], "gobs": d[keep, 1] ** 2 / (d[keep, 0] / 1e3), "mbar": q["mbar"]}
    return _G


def one(a):
    name, model, j, share, kw = a
    g = galaxy_table()[name]
    rout = np.unique(np.r_[g["r"], EXTRA])
    q = simulate(None if model == "cold" else medium(model), g["m0"] / share, rout, gal=g["gal"], j=j, seed=sum(map(ord, name)), share200=share, **kw)
    b = np.interp(rout, *g["gal"])
    gn = M.G * b / (rout / 1e3) ** 2
    mond, dyn = M.nu(gn / M.A0) * gn, gn + M.G * (q["dust"] + q["gas"]) / (rout / 1e3) ** 2
    s, e = np.isin(rout, g["r"]), np.isin(rout, EXTRA)
    lg = np.log10(np.maximum(dyn, 1e-3 * gn) / mond)
    na = gn + M.G * q["gas"] / (rout / 1e3) ** 2                     # every baryon, seen or not
    la = np.log10(np.maximum(dyn, 1e-3 * gn) / (M.nu(na / M.A0) * na))
    return {"name": name, "model": model, "m_bar": g["mbar"], "m_halo": g["m0"], "log_dyn_over_mond": float(np.mean(lg[s])), "last_point": float(lg[s][-1]), "extra": lg[e].tolist(),
            "newton": float(np.mean(np.log10(gn / mond)[s])), "bare_over_baryons": float((q["bare"] / b)[s][-1]), "gas_over_visible": float((q["gas"] / b)[s][-1]), "log_dyn_over_mond_all": float(np.mean(la[s])), "obs_over_dyn": float(np.mean(np.log10(g["gobs"] / dyn[s]))), "obs_over_mond": float(np.mean(np.log10(g["gobs"] / mond[s]))),
            "points": np.c_[rout[s], lg[s]].tolist(), "stat": q["stat"]}


def digest(rows):
    f = lambda k: np.array([q[k] for q in rows])  # noqa: E731
    d = f("log_dyn_over_mond")
    p = np.percentile(d, (16, 50, 84))
    s = float((p[2] - p[0]) / 2)
    ok, no = CRIT["forms"], CRIT["fails"]
    return {"n": len(rows), "median": float(p[1]), "scatter": s, "p16_p84": [float(p[0]), float(p[2])], "last_point": float(np.median(f("last_point"))), "newton": float(np.median(f("newton"))),
            "extra_kpc": dict(zip(map(str, EXTRA), np.median(f("extra"), 0).tolist())), "bare_over_baryons": float(np.median(f("bare_over_baryons"))),
            "obs_over_dyn": [float(np.median(f("obs_over_dyn"))), float(np.std(f("obs_over_dyn")))], "obs_over_mond": [float(np.median(f("obs_over_mond"))), float(np.std(f("obs_over_mond")))],
            "bad_steps": int(sum(q["stat"]["bad"] for q in rows)), "verdict": "forms" if abs(p[1]) <= ok[0] and s <= ok[1] else "fails" if abs(p[1]) > no[0] or s > no[1] else "open"}


def galaxies(models=("gemini_51", "cold"), kw=None, names=None, tag=""):
    c = json.load(open(RES("coquilles_controles"), encoding="utf-8"))["calibrate"]                 # both numbers come from cold matter alone
    j, share = c["j"], float(np.mean([q["m200_over_m0"] for q in c["final"]]))
    names, out = names or list(galaxy_table()), {"j": j, "share200": share, "summary": {}, "rows": {}}
    with Pool(int(os.environ.get("SHELL_PROCS", os.cpu_count() or 1))) as pool:
        for m in models:
            r = pool.map(one, [(n, m, j, share, kw or {}) for n in names], chunksize=1)
            out["rows"][m], out["summary"][m] = r, digest(r)
            print(tag, m, json.dumps(out["summary"][m]), flush=True)
            if not tag:
                json.dump(M.rnd(json.loads(json.dumps(out, default=float))), open(RES("coquilles"), "w", encoding="utf-8"), ensure_ascii=False)
    return out


def variants():
    """One galaxy in seven, sorted by mass. First the planned variants, then the controls added after the fact (friction)."""
    g = galaxy_table()
    names = sorted(g, key=lambda n: g[n]["mbar"])[3::7]
    q = {"reference": {}, "galaxy_in_place_at_z2": {"full_from": 2.0}, "free_gas": {"hold": False}, "double": {"n": 2 * Q["n_dust"], "steps": 2 * Q["steps"]},
         **{f"friction_{x}_gyr": {"fric_gyr": x, "z_fric": 40.0 ** (1 / 3) - 1} for x in (10.0, 3.0, 1.0, 0.3)},
         "friction_3.0_gyr_always": {"fric_gyr": 3.0, "z_fric": Q["z_start"]}}
    out = {"names": names, "after_the_fact": [k for k in q if k.startswith("friction")] + ["compact_galaxy_at_rest", "budget"], "summary": {}, "rows": {}}
    q = {**{k: ("gemini_51", v) for k, v in q.items()}, **{m: (m, {}) for m in ("cold", "best_51", "best_50", "dbi_5.4")}}
    for k, (m, kw) in q.items():
        r = galaxies((m,), kw, names, k)
        out["summary"][k], out["rows"][k] = r["summary"][m], [{x: v for x, v in u.items() if x != "points"} for u in r["rows"][m]]
        json.dump(M.rnd(json.loads(json.dumps(out, default=float))), open(RES("coquilles_variantes"), "w", encoding="utf-8"), ensure_ascii=False)
    out["compact_galaxy_at_rest"] = check_equilibrium(3.0)
    out["budget"] = budget()
    return out


def free_gas():
    """After the fact: in the planned variant where the other baryons fall freely, how much unseen gas does that put in the galaxy?"""
    g = galaxy_table()
    names = sorted(g, key=lambda n: g[n]["mbar"])[3::7]
    r = galaxies(("gemini_51", "cold"), {"hold": False}, names, "gaz")
    f = lambda m, k: np.percentile([q[k] for q in r["rows"][m]], (16, 50, 84)).tolist()  # noqa: E731
    return {"n": len(names), **{m: {"summary": r["summary"][m], "gas_over_visible": f(m, "gas_over_visible"), "log_dyn_over_mond_all": f(m, "log_dyn_over_mond_all")} for m in ("gemini_51", "cold")}}


def budget():
    """How much dust the law of MOND needs around each galaxy, over what its halo has ever received."""
    r = {}
    for k in ("last", *EXTRA):
        v = []
        for g in galaxy_table().values():
            x = g["r"][-1] if k == "last" else k
            b = float(np.interp(x, *g["gal"]))
            v.append(b * (float(M.nu(M.G * b / (x / 1e3) ** 2 / M.A0)) - 1) / (g["m0"] * M.OD / M.OM))
        r[str(k)] = np.percentile(v, (16, 50, 84)).tolist()
    return r


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "galaxies"
    r = {"checks": checks, "galaxies": galaxies, "variantes": variants, "gaz": free_gas}[what]()
    r = M.rnd(json.loads(json.dumps(r, default=float)))
    json.dump(r, open(RES({"checks": "coquilles_controles", "variantes": "coquilles_variantes", "gaz": "coquilles_gaz"}.get(what, "coquilles")), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in r.items() if k != "rows"}, indent=1, ensure_ascii=False)[:3000])
