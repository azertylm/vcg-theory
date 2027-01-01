#!/usr/bin/env python3
"""Note V101, tour 51, volets A et B : poussière du khronon et baryons dans une boîte à trois dimensions.

    python scripts/147_tour51_simulation_v101.py checks                 # environ 15 min : les cas connus du protocole
    python scripts/147_tour51_simulation_v101.py croissance             # environ 2 h : les fonctions, les témoins, deux tirages
    python scripts/147_tour51_simulation_v101.py fine                   # environ 2 h : grille de 256³, ma meilleure forme
    python scripts/147_tour51_simulation_v101.py petite                 # environ 1 h : boîte de 64 Mpc, z = 3 à 2,2
Sorties : results/tour51_controles_v101.json, tour51_croissance_v101.json, tour51_fine_v101.json, tour51_petite_v101.json. Hors audit, gcc avec OpenMP.

Unités : Mpc comobile, km/s, S = c² s en (km/s)². Positions en cellules. Mêmes conventions que la simulation à une dimension du tour 49.
"""
import ctypes
import importlib.util
import json
import math
import os
import subprocess
import sys
import tempfile
import time

import numpy as np
import scipy.fft as sf

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour51_{n}_v101.json")  # noqa: E731


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


G = _load("t146", "146_tour51_fonctions_v101.py")
F = G.F
S, M, E = F.S, F.M, F.E
Q = G.Q
SIM, BAND = Q["sim"], F.SIM["band"]
WORKERS = max(1, os.cpu_count() or 1)
_DP, _LIB = ctypes.POINTER(ctypes.c_double), None


def library():
    global _LIB
    if _LIB is None:
        so = os.path.join(tempfile.gettempdir(), f"khronon3d_v101_{os.getpid()}.so")
        subprocess.run(["gcc", "-Ofast", "-march=native", "-fopenmp", "-shared", "-fPIC", "-o", so, os.path.join(BASE, "scripts", "khronon3d_v101.c"), "-lm"], check=True)
        _LIB = ctypes.CDLL(so)
        os.remove(so)
        _LIB.prepare()
        _LIB.threads(int(os.environ.get("KHRONON_THREADS", WORKERS)))
        _LIB.solve.restype = ctypes.c_double
    return _LIB


_p = lambda v: v.ctypes.data_as(_DP)  # noqa: E731
_d, _l = ctypes.c_double, ctypes.c_long


class Cosmo:
    """Expansion and densities. By default, those of the previous rounds."""

    def __init__(self, od=None, ob=None, ol=None, rad=None, h0=None):
        self.od, self.ob = M.OD if od is None else od, M.OB if ob is None else ob
        self.om, self.ol, self.rad, self.h0 = self.od + self.ob, M.OL if ol is None else ol, M.OR if rad is None else rad, h0 or M.H0

    def h(self, a):
        return self.h0 * math.sqrt(self.om / a**3 + self.rad / a**4 + self.ol)


class Medium:
    """S(n) on nodes uniform in ln n ; linear to zero below 1 % of today's mean density, as in one dimension."""

    def __init__(self, s_of_n, m=1 << 15, top=1e9):
        y = np.linspace(math.log(1e-2), math.log(top), m)
        self.n = np.exp(y)
        s = np.asarray(s_of_n(self.n), float) * M.CL**2
        self.s = np.maximum.accumulate(s + 1e-9 * np.arange(1, m + 1) / m)
        self.y0, self.h, self.m = y[0], y[1] - y[0], m

    def at(self, n):
        n = np.asarray(n, float)
        return np.where(n < self.n[0], self.s[0] / self.n[0] * np.maximum(n, 0), np.interp(n, self.n, self.s))      # linear between nodes, as in C


def medium(p):
    return Medium(lambda n: F.shape(p, n)) if p[0] < 1e-3 else Medium(lambda n: M.DBI(*p).s(M.I0 * n))


class Grid:
    def __init__(self, n, box):
        self.n, self.box, self.dx = n, box, box / n
        k = 2 * np.pi / box * np.fft.fftfreq(n, 1 / n)
        kz = 2 * np.pi / box * np.arange(n // 2 + 1)
        self.k1, self.kz = k, kz
        e = lambda q: (2 * np.sin(0.5 * q * self.dx) / self.dx) ** 2  # noqa: E731
        ke = e(k)[:, None, None] + e(k)[None, :, None] + e(kz)[None, None, :]
        ke[0, 0, 0] = 1
        self.green = -1 / ke
        self.green[0, 0, 0] = 0

    def poisson(self, rho, coef):
        """Potential of coef x (rho - mean), with the same discrete Laplacian as the khronon solver."""
        return sf.irfftn(sf.rfftn(rho, workers=WORKERS) * self.green * coef, s=(self.n,) * 3, workers=WORKERS)

    def kmag(self):
        return np.sqrt(self.k1[:, None, None] ** 2 + self.k1[None, :, None] ** 2 + self.kz[None, None, :] ** 2)

    def modes(self, d):
        """|delta_k|^2 of the half grid, with the weight of the missing half."""
        p = np.abs(sf.rfftn(d, workers=WORKERS)) ** 2 / self.n**6
        w = np.full(p.shape, 2.0)
        w[..., 0] = 1
        w[..., -1] = 1
        return p, w

    def gradient(self, u):
        return [(8 * (np.roll(u, -1, i) - np.roll(u, 1, i)) - np.roll(u, -2, i) + np.roll(u, 2, i)) / (12 * self.dx) for i in range(3)]


def solve_s(med, g, s, nn, nin, a, co, cycles=2, tol=1e-3, scale=None, limit=40, pre=2, post=2):
    """Updates S and n in place. Error: force that the residual would carry if nothing screened it, over `scale`."""
    lib, res = library(), np.empty_like(s)
    c, it = 1.5 * co.h0**2 * co.od * a**2, 0
    while True:
        lib.solve(g.n, _p(s), _p(nn), _p(nin), _p(res), _d(c), _d(a * M.A0), _d(g.dx), cycles, pre, post, med.m, _d(med.y0), _d(med.h), _p(med.n), _p(med.s))
        it += cycles
        if scale is None:
            return None, it
        p = np.abs(sf.rfftn(res, workers=WORKERS)) ** 2 * np.abs(g.green)
        err = c * math.sqrt(2 * float(p.sum())) / g.n**3 / scale
        if err < tol or it >= limit:
            return err, it


def noise(seed, n, master=256):
    """White noise of unit variance per mode, the same large waves whatever the grid."""
    w = sf.rfftn(np.random.default_rng(5100 + seed).standard_normal((master,) * 3), workers=WORKERS) / master**1.5
    if n < master:
        h = n // 2
        i = np.r_[0:h, master - h:master]
        w = w[np.ix_(i, i, np.arange(h + 1))]
    h = n // 2
    w[h], w[:, h], w[..., h] = 0, 0, 0
    return w


def field(seed, g, transfer=None):
    """delta_k of linear theory today (amplitudes such that delta(x) = sum of delta_k exp(ikx))."""
    k = g.kmag()
    k[0, 0, 0] = 1
    p = 2 * np.pi**2 * np.interp(np.log(k), np.log(KT), S.delta2(KT)) / k**3
    d = noise(seed, g.n) * np.sqrt(p / g.box**3)
    if transfer is not None:
        d = d * np.interp(np.log(k), np.log(transfer[0]), transfer[1])
    d[0, 0, 0] = 0
    return d


KT = np.geomspace(1e-3, 60, 4000)


def displacement(g, dk):
    """psi, in cells, at the particles (corners of the cells): delta = -div psi."""
    k = g.kmag()
    k[0, 0, 0] = 1
    out = np.empty((g.n**3, 3))
    for i, q in enumerate((g.k1[:, None, None], g.k1[None, :, None], g.kz[None, None, :])):
        out[:, i] = sf.irfftn(1j * q / k**2 * dk, s=(g.n,) * 3, workers=WORKERS).ravel() * g.n**3 / g.dx
    return out


def lattice(n, centre=False):
    """Particles start at the corners of the cells: the deposit is then smooth for tiny displacements, without a kink."""
    q = np.arange(n) + (0.5 if centre else 0.0)
    return np.stack(np.meshgrid(q, q, q, indexing="ij"), -1).reshape(-1, 3)


def run(med, g, psi, z_end=0.0, steps=None, z_start=None, growth=None, co=None, stops=(), tol=1e-3, log=False, keep=False, hook=None, brake=None):
    """brake(a, dt, x, v): called after each step (round 53). psi: displacement at a = 1 (linear), in cells, one array or a pair (dust, baryons). Without medium, all matter is one cold species."""
    co, lib = co or Cosmo(), library()
    zs = SIM["z_start"] if z_start is None else z_start
    d0, f0 = growth or S.linear_growth(zs)
    steps = steps or SIM["steps"]
    a, a_end = 1 / (1 + zs), 1 / (1 + z_end)
    la = np.linspace(math.log(a), math.log(a_end), steps + 1)
    marks = {int(np.argmin(np.abs(la + math.log(1 + z)))): z for z in stops}
    q = lattice(g.n)
    ps = psi if isinstance(psi, tuple) else (psi, psi)
    x = [q + d0 * u for u in (ps if med is not None else ps[:1])]
    v = [a**2 * co.h(a) * f0 * d0 * u * g.dx for u in (ps if med is not None else ps[:1])]
    del q
    np3, shape = _l(g.n**3), (g.n,) * 3
    rho = [np.empty(shape) for _ in x]
    s = nn = None
    stat, out = {"worst": 0.0, "cycles": 0, "bad": 0}, {}

    def forces(a, h):
        """Half kick at scale factor a ; h = d ln a / H."""
        nonlocal s, nn
        for u, r in zip(x, rho):
            lib.deposit(np3, _p(u), g.n, _p(r))
        tot = rho[0] if med is None else (co.od * rho[0] + co.ob * rho[1]) / co.om
        phi = g.poisson(tot, 1.5 * co.h0**2 * co.om / a)
        if med is not None:
            nin = rho[0] / a**3
            gr = g.gradient(phi)
            scale = math.sqrt(sum(float(np.mean(q**2)) for q in gr))
            if s is None:
                nn = nin.copy()
                s = med.at(np.full(shape, 1 / a**3))
            else:                                                    # first guess: last field, moved with the mean density
                s += float(med.at(a**-3) - med.at(stat["a"] ** -3))
                np.maximum(s, 0, out=s)
                nn *= (stat["a"] / a) ** 3
            stat["a"] = a
            err, it = solve_s(med, g, s, nn, nin, a, co, tol=tol, scale=scale)
            stat["worst"], stat["cycles"], stat["bad"] = max(stat["worst"], err), stat["cycles"] + it, stat["bad"] + (err > 10 * tol)
        for i in range(len(x)):
            u = phi + s if med is not None and i == 0 else phi
            lib.kick(np3, _p(x[i]), _p(v[i]), g.n, _p(u), _d(g.dx), _d(h))
        return tot, phi

    t0 = time.time()
    tot, phi = forces(a, (la[1] - la[0]) / 2 / co.h(a))
    for i in range(steps):
        h = la[i + 1] - la[i]
        am, a1 = math.exp(la[i] + h / 2), math.exp(la[i + 1])
        for u, w in zip(x, v):
            lib.drift(np3, _p(u), _p(w), _d(h / co.h(am) / am**2 / g.dx))
        last = i == steps - 1
        nxt = 0 if last else la[i + 2] - la[i + 1]
        tot, phi = forces(a1, (h + nxt) / 2 / co.h(a1))
        if brake is not None:
            brake(a1, h / co.h(a1), x, v)
        if i + 1 in marks or last:
            z = marks.get(i + 1, z_end)
            out[z] = g.modes(tot - 1)[0]
            if hook is not None:
                hook(z, rho, s, nn)
            if keep and last:
                out["fields"] = {"tot": tot, "rho": rho, "s": s, "n": nn, "phi": phi}
        if log and (i % 20 == 19 or last):
            print(f"   pas {i + 1}/{steps}, z = {1 / a1 - 1:.2f}, cycles {stat['cycles']}, pire erreur {stat['worst']:.1e}, {time.time() - t0:.0f} s", flush=True)
    out["stat"] = {**stat, "seconds": time.time() - t0}
    return out


def band_power(g, p, band):
    k, w = g.kmag(), np.full(p.shape, 2.0)
    w[..., 0] = w[..., -1] = 1
    m = (k >= band[0]) & (k <= band[1])
    return float((p * w)[m].sum())


# --- known cases -------------------------------------------------------------------------------------------------------------------------------------------

BEST = tuple(json.load(open(os.path.join(BASE, "results", "tour50_recherche_v100.json"), encoding="utf-8"))["final"][0]["p"])


def wave(g, m, sigma, phase=0.0):
    """Displacement at a = 1, in cells, of a plane wave with integer wave vector m."""
    k = 2 * np.pi / g.box * np.array(m, float)
    q = lattice(g.n) * g.dx
    return sigma / (k @ k) * np.sin(q @ k + phase)[:, None] * k[None, :] / g.dx


def mode(p, m):
    return math.sqrt(float(p[tuple(m)]))


def check_zeldovich():
    r = {}
    for name, m in (("axis", (2, 0, 0)), ("diagonal", (1, 1, 1))):
        g = Grid(128, 256.0)
        u = wave(g, m, 0.8)                                          # crossing when D sigma = 1
        o = run(None, g, u, steps=200)[0.0]
        exact = np.empty((g.n,) * 3)
        library().deposit(_l(g.n**3), _p(lattice(g.n) + u), g.n, _p(exact))
        r[name] = mode(o, m) / mode(g.modes(exact)[0], m) - 1
    return {**r, "ok": bool(max(abs(q) for q in r.values()) < 0.005)}


def check_two_fluids():
    """Einstein-de Sitter, very stiff dust: baryons grow as a^p, dust follows them without its own weight."""
    f, q = Q["two_fluids"]["fb"], Q["two_fluids"]
    p = -0.25 + math.sqrt(0.0625 + 1.5 * (f + (1 - f) * q["ratio"]))                                # exponent from the quoted ratio
    co, g = Cosmo(od=1 - f, ob=f, ol=0.0, rad=0.0), Grid(64, 50.0)
    m, a0 = (2, 0, 0), 0.05
    med = Medium(lambda n: 1e-3 * n)                                 # c_ad^2 k^2 >> C a^2 at all times
    u = wave(g, m, 1e-3)
    o = run(med, g, (q["ratio"] * u, u), z_start=1 / a0 - 1, growth=(1.0, p), co=co, steps=200, tol=1e-4, keep=True)
    lin = 1e-3                                                       # amplitude at the start
    d, b = (mode(g.modes(w - 1)[0], m) for w in o["fields"]["rho"])
    k = 2 * math.pi / g.box * 2 * g.dx
    b, d = b / (np.sinc(k / 2 / np.pi) ** 2), d / (np.sinc(k / 2 / np.pi) ** 2)                     # window of the deposit
    ex = math.log(2 * b / lin) / math.log(1 / a0)
    return {"exponent": ex, "ratio": d / b, "from_formula": p, "ok": bool(abs(ex / q["exponent"] - 1) < 0.01 and abs(d / b / q["ratio"] - 1) < 0.01)}


def check_sphere():
    """Plummer sphere of baryons alone: the resting khronon gives back deep MOND gravity and follows the potential."""
    g = Grid(128, 8.0)
    m0, rc = 3e13, 0.3
    r1 = np.linspace(1e-4, g.box, 200001)
    gn = M.G * m0 * r1 / (r1**2 + rc**2) ** 1.5
    gg = gn * M.nu(gn / M.A0)                                        # mu(g) g = gn
    t = np.clip((r1 - 0.25 * g.box) / (0.2 * g.box), 0, 1)
    gs = gg * (1 - t * t * (3 - 2 * t))                              # taken smoothly to zero beyond L/4
    xs = gs / M.A0
    fl = S.flux(xs)[0] * M.A0                                        # (1 - mu) grad S, inward
    c = 1.5 * M.H0**2 * M.OD
    q = (lattice(g.n, True) - g.n / 2) * g.dx
    r = np.sqrt((q**2).sum(1)).reshape((g.n,) * 3)
    med = Medium(lambda n: 1e9 / M.CL**2 * n)                        # density almost frozen: no real dust
    pot = np.r_[0, np.cumsum(0.5 * (gs[1:] + gs[:-1]) * np.diff(r1))]
    target = np.interp(r, r1, pot[-1] - pot)
    div = np.gradient(r1**2 * fl, r1) / r1**2                        # density carried by the field, inward flux
    nin = 1 + np.interp(r, r1, div) / c + target / 1e9
    s, nn = med.at(np.ones((g.n,) * 3)), np.ones((g.n,) * 3)
    err, it = solve_s(med, g, s, nn, nin, 1.0, Cosmo(), tol=1e-4, scale=float(np.sqrt(np.mean(np.interp(r, r1, gs) ** 2))), limit=60)
    rho = 3 * m0 / (4 * math.pi * rc**3) * (1 + (r / rc) ** 2) ** -2.5
    phi = g.poisson(rho, 4 * math.pi * M.G) + g.poisson(nin, c)
    sel = (r > 3 * g.dx) & (r < g.box / 4)
    qr = q.reshape((g.n,) * 3 + (3,)) / np.maximum(r, 1e-9)[..., None]
    rad = lambda u: sum(w * qr[..., i] for i, w in enumerate(g.gradient(u)))  # noqa: E731
    gp, gk, ex = rad(phi)[sel], -rad(s)[sel], np.interp(r[sel], r1, gg)
    b = np.digitize(r[sel], np.linspace(3 * g.dx, g.box / 4, 11)) - 1
    med_ = lambda y: [float(np.median(y[b == i])) for i in range(10)]  # noqa: E731
    p_, k_ = med_(gp / ex - 1), med_(gk / ex - 1)
    return {"x": float(gn.max() / M.A0), "potential": p_, "khronon": k_, "solver_error": err, "cycles": it, "ok": bool(max(map(abs, p_ + k_)) < 0.03)}


def operator(g, s, a):
    """div[(1 - mu) grad S], written again with numpy."""
    out, acc = np.zeros_like(s), a * M.A0
    d = [np.roll(s, -1, i) - np.roll(s, 1, i) for i in range(3)]
    for i in range(3):
        u = (np.roll(s, -1, i) - s) / g.dx
        t = [0.25 * (d[j] + np.roll(d[j], -1, i)) / g.dx for j in range(3) if j != i]
        x = np.sqrt(u**2 + t[0] ** 2 + t[1] ** 2) / acc
        f = S.flux(np.maximum(x, 1e-12))[0] / np.maximum(x, 1e-12) * u
        out += (f - np.roll(f, 1, i)) / g.dx
    return out


def check_manufactured():
    r = {}
    for name, p, a in (("best", BEST, 0.6), ("dbi", (5.3954, 5.62341e-06), 1.0), ("gemini", G.NEW, 0.35)):
        g, med = Grid(64, 100.0), medium(p)
        k = 2 * np.pi / g.box * g.dx
        q = lattice(g.n) * k
        y = 1.0 * np.sin(q[:, 0]) * np.cos(q[:, 1]) + 0.7 * np.sin(2 * q[:, 2] + q[:, 0]) + 0.5 * np.cos(3 * q[:, 1] - q[:, 2])
        s0 = med.at(np.exp(y - 3 * math.log(a)).reshape((g.n,) * 3))
        kk = g.kmag()
        s0 = sf.irfftn(sf.rfftn(s0) * np.exp(-0.5 * (kk * 1.5 * g.dx) ** 2), s=s0.shape)
        n0 = np.interp(s0, med.s, med.n)
        nin = n0 - operator(g, s0, a) / (1.5 * M.H0**2 * M.OD * a**2)
        gr = g.gradient(s0)
        sc = math.sqrt(sum(float(np.mean(w**2)) for w in gr))
        s, nn = med.at(np.full(s0.shape, a**-3)), nin.copy()
        err, it = solve_s(med, g, s, nn, nin, a, Cosmo(), tol=1e-4, scale=sc, limit=100)
        r[name] = {"force_error": math.sqrt(sum(float(np.mean((u - w) ** 2)) for u, w in zip(g.gradient(s), gr))) / sc, "estimate": err, "cycles": it}
    return {**r, "ok": bool(max(q["force_error"] for q in r.values()) < 1e-3)}


def check_sheets():
    """Plane wave with pressure, tiny then crossed: khronon over cold, in three dimensions and with the sheets of round 49."""
    r, box = [], 128.0
    g = Grid(128, box)
    m = (2, 0, 0)
    k = 2 * math.pi / box * 2
    for name, p in (("best", BEST), ("gemini", G.NEW)):
        for sg in (1e-3, 1.5):
            u = wave(g, m, sg)
            a, b = (run(q, g, u, steps=400)[0.0] for q in (medium(p), None))
            c, d = (S.run(q, single=(k, sg), box=box, n=1024, steps=2000) for q in (F.Form(p), None))
            o = {"form": name, "sigma": sg, "sheets": math.sqrt(c["pk"][2] / d["pk"][2]), "cube": mode(a, m) / mode(b, m)}
            if sg > 1:
                o.update(sheets_2=math.sqrt(c["pk"][4] / d["pk"][4]), cube_2=mode(a, (4, 0, 0)) / mode(b, (4, 0, 0)))
            r.append(o)
            print(o, flush=True)
    return {"rows": r, "ok": bool(max(abs(q["cube"] / q["sheets"] - 1) for q in r) < 0.01)}


def check_warm():
    """Warm dark matter: the published fit of Viel et al. 2012 at z = 1."""
    w = Q["warm"]
    h, lin, nl = M.H0 / 100, w["linear"], w["nonlinear"]
    al = lin["alpha"] * w["m_kev"] ** -lin["mass"] * (0.226 / 0.25) ** lin["omega"] * (0.703 / 0.7) ** lin["h"]      # their cosmology, in Mpc/h
    g = Grid(128, w["box_h"] / h)
    t = (1 + (al * KT / h) ** (2 * lin["nu"])) ** (-2.5 / lin["nu"])
    bn = nl["alpha"] * w["m_kev"] ** -nl["mass"] * ((1 + w["z"]) / 2) ** nl["z"]
    out = {}
    a = run(None, g, displacement(g, field(0, g, (KT, t))), z_end=w["z"], steps=200)[w["z"]]
    b = run(None, g, displacement(g, field(0, g)), z_end=w["z"], steps=200)[w["z"]]
    for lo, hi in ((1.0, 1.5), (1.5, 2.0), (2.0, 3.0)):
        kc = math.sqrt(lo * hi)
        out[f"{lo}-{hi}"] = {"here": math.sqrt(band_power(g, a, (lo * h, hi * h)) / band_power(g, b, (lo * h, hi * h))), "published": (1 + (bn * kc) ** (nl["nu"] * nl["l"])) ** (-nl["s"] / nl["nu"] / 2),
                             "linear": float(np.interp(kc * h, KT, t))}
    return {**out, "ok": bool(max(abs(q["here"] / q["published"] - 1) for q in out.values()) < 0.05)}


def checks():
    r = {}
    for f in (check_zeldovich, check_manufactured, check_sphere, check_two_fluids, check_warm, check_sheets):
        t = time.time()
        r[f.__name__[6:]] = f()
        print(f.__name__, json.dumps(r[f.__name__[6:]], default=float)[:900], f"{time.time() - t:.0f} s", flush=True)
    r["ok"] = all(q["ok"] for q in r.values())
    return r



# --- growth --------------------------------------------------------------------------------------------------------------------------------------------------

def functions():
    r = json.load(open(RES("recherche"), encoding="utf-8"))
    log = json.load(open(os.path.join(BASE, "results", "tour50_logarithme_v100.json"), encoding="utf-8"))["best"][0]["p"]
    return {"best_50": BEST, "form_1": tuple(F.Q["forms"]["form_1"]), "dbi_5.4": (5.3954, 5.62341e-06), "log_best": tuple(log), "gemini_51": G.NEW, **({"best_51": tuple(r["best"]["p"])} if r["best"] else {})}


BANDS = {"0.05-0.10": (0.05, 0.10), "0.10-0.15": (0.10, 0.15), "0.15-0.25": tuple(BAND), "0.3-0.5": (0.3, 0.5), "0.5-1.0": (0.5, 1.0)}
WITNESS = ("best_50", "dbi_5.4", "log_best")


def linear_transfer(p):
    """Transfer of equation 4.31 at the simulation's scales, over cold dark matter."""
    ks = np.geomspace(0.01, 2.2, 40)
    E.set_grid()
    kf = M.DBI(*p) if len(p) == 2 and p[0] > 1e-3 else F.table(p)
    return ks, np.array(E.transfer(kf, list(ks), "mond"))


def sums(g, p):
    return {b: band_power(g, p, w) for b, w in BANDS.items()}


def summary(num, den):
    """Root of the power ratio over the seeds, and its leave-one-out error."""
    out = {}
    for b in BANDS:
        u, w = np.array([q[b] for q in num]), np.array([q[b] for q in den])
        t = math.sqrt(u.sum() / w.sum())
        j = np.sqrt((u.sum() - u) / (w.sum() - w)) if len(u) > 1 else np.array([t])
        out[b] = {"t": t, "err": float(math.sqrt((len(u) - 1) / len(u) * np.sum((j - j.mean()) ** 2)))}
    return out


def growth(seeds=None, n=None, fs=None, witness=WITNESS, steps=None):
    seeds, g = SIM["seeds"] if seeds is None else seeds, Grid(n or SIM["cells"], SIM["box_mpc"])
    fs = functions() if fs is None else fs
    lin = {k: linear_transfer(p) for k, p in fs.items()}
    got = {}
    for sd in seeds:
        psi = displacement(g, field(sd, g))
        got.setdefault("cold", []).append(sums(g, run(None, g, psi, steps=steps)[0.0]))
        for k, p in fs.items():
            o = run(medium(p), g, psi, steps=steps)
            got.setdefault(k, []).append(sums(g, o[0.0]))
            print(k, sd, math.sqrt(got[k][-1]["0.15-0.25"] / got["cold"][-1]["0.15-0.25"]), o["stat"], flush=True)
        for k in witness:
            if k in fs:
                o = run(None, g, displacement(g, field(sd, g, lin[k])))
                got.setdefault("witness_" + k, []).append(sums(g, o[0.0]))
                print("witness", k, sd, math.sqrt(got["witness_" + k][-1]["0.15-0.25"] / got["cold"][-1]["0.15-0.25"]), flush=True)
    r = {"cells": g.n, "box": g.box, "seeds": list(seeds)}
    for k, p in fs.items():
        r[k] = {"p": p, "linear_0.2": float(np.interp(0.2, *lin[k])), "cube": summary(got[k], got["cold"])}
        r[k]["ok_growth"] = bool(r[k]["cube"]["0.15-0.25"]["t"] >= F.SIM["t_min"])
        if "witness_" + k in got:
            r[k]["witness"] = summary(got["witness_" + k], got["cold"])
    return r


def fine():
    """Planned control: 256^3 cells, one seed, my best form of round 50. The two functions of Gemini's family are added after the fact, because their margin is thin."""
    fs = {k: p for k, p in functions().items() if k in ("best_50", "gemini_51", "best_51")}
    a, b = (growth([0], n, fs, (), 100) for n in (SIM["cells"], SIM["fine"]))           # 100 steps: the time step changes nothing (see the checks of the note)
    return {k: {"p": p, "128": a[k]["cube"], "256": b[k]["cube"], "change": b[k]["cube"]["0.15-0.25"]["t"] - a[k]["cube"]["0.15-0.25"]["t"]} for k, p in fs.items()}


def small():
    """Box of 64 Mpc, stopped at z = 3, 2.6 and 2.2: matter power around the pivot of the Lyman-alpha forest."""
    g, zs, b = Grid(SIM["cells"], SIM["box_small_mpc"]), SIM["z_small"], tuple(SIM["band_small"])
    fs, out = functions(), {}
    cold = []
    for sd in SIM["seeds"]:
        psi = displacement(g, field(sd, g))
        c = run(None, g, psi, z_end=zs[-1], stops=zs)
        cold.append({z: band_power(g, c[z], b) for z in zs})
        for k in ("best_50", "dbi_5.4", "gemini_51", "best_51"):
            if k in fs:
                o = run(medium(fs[k]), g, psi, z_end=zs[-1], stops=zs)
                out.setdefault(k, []).append({z: band_power(g, o[z], b) for z in zs})
                print(k, sd, {z: math.sqrt(out[k][-1][z] / cold[-1][z]) for z in zs}, flush=True)
    return {"band": b, **{k: {str(z): math.sqrt(sum(q[z] for q in v) / sum(q[z] for q in cold)) for z in zs} for k, v in out.items()}}


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "checks"
    r = M.rnd(json.loads(json.dumps({"checks": checks, "croissance": growth, "fine": fine, "petite": small}[what](), default=float)))
    json.dump(r, open(RES({"checks": "controles"}.get(what, what)), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(r, indent=1, ensure_ascii=False)[:9000])
