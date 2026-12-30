#!/usr/bin/env python3
"""Note V99, tour 49, volets B et C : taille des effets du mouvement de la matière, et filtre de 40 pc pour la VCG à un seul champ.

    python scripts/135_tour49_filtre_v99.py          # environ 30 s
Sortie : results/tour49_filtre_v99.json

Filtre de Gemini, champ auxiliaire B : energie |a|^2 - a.B + (l^2/2)(grad B)^2 + U(B), soit -l^2 lap B + a_H(B) = a et div(a - B/2) = 4 pi G rho.
Sans filtre, B/2 = (1 - mu) a. Filtre de la note V42 : la partie (1 - mu) est lissee deux fois par (1 - xi^2 lap)^-1.
"""
import importlib.util
import json
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.linalg import solve_banded
from scipy.optimize import brentq
from scipy.special import j1

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour49_filtre_v99.json")


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


E = _load("t131", "131_tour48_escalier_v98.py")
M = E.M
Q = M.LIT["round49"]["filter"]
PC = 3.0856775814913673e16
GMSUN = 1.32712440018e20                                             # m^3/s^2, IAU
A0_B = 1.071e-10                                                     # frozen law H_B, amendment B
G_EXT = 2.32e-10                                                     # m/s^2, as in note V45
EPS = 0.01
_T = brentq(lambda t: 1 - t / 2 - math.exp(-t), 0.5, 3)
Y_S = _T**2
D_MAX = Y_S / (math.exp(_T) - 1)


def psi_hb(y):
    """g - g_N in units of a0, law H_B, y = g_N / a0."""
    y = np.asarray(y, float)
    return np.where(y <= Y_S, y / np.expm1(np.sqrt(np.minimum(y, Y_S))), D_MAX + EPS * np.log(np.maximum(y, Y_S) / Y_S))


_Y = np.geomspace(1e-14, 1e8, 400001)
_P = psi_hb(_Y)
_X = _Y + _P


def psi_of_x(x, law="hb"):
    """(1 - mu) x and its derivative with respect to x = g / a0."""
    x = np.asarray(x, float)
    if law == "mu2d":
        u = np.sqrt(2 * x)
        return x * (1 + u) * np.exp(-u), (1 + u - u * u / 2) * np.exp(-u)
    y = np.exp(np.interp(np.log(x), np.log(_X), np.log(_Y)))
    h = 1e-4
    yp, ym = (np.exp(np.interp(np.log(x * (1 + s)), np.log(_X), np.log(_Y))) for s in (h, -h))
    return x - y, 1 - (yp - ym) / (2 * h * x)


def convexity():
    """Energy of B: U'' = da/dB > 0 and 2 U'' > 1, i.e. 0 < d[(1 - mu) x]/dx < 1."""
    x = np.geomspace(*Q["x_range"], 20001)
    out = {}
    for law in ("hb", "mu2d"):
        p, d = psi_of_x(x, law)
        out[law] = {"min_slope": float(d.min()), "max_slope": float(d.max()), "convex": bool(d.min() > 0 and d.max() < 1), "first_bad_x": float(x[np.argmax(d <= 0)]) if d.min() <= 0 else None}
    return out


def quadrupole(length, kind="aux", law="hb"):
    """|Q2| (s^-2) at the Sun, linear response around the galactic field. length in m."""
    a0 = A0_B if law == "hb" else M.A0_SI
    p, d = psi_of_x(G_EXT / a0, law)
    x = G_EXT / a0
    perp, par = float(p) / x, float(d)                               # 1 - mu and 1 - (x mu)'
    t = np.geomspace(1e-5, 1e5, 20001)                               # k l
    mu, w = np.polynomial.legendre.leggauss(64)
    if kind == "aux":
        a = 0.5 * ((1 - mu**2)[None] / (t[:, None] ** 2 + 0.5 / perp) + (mu**2)[None] / (t[:, None] ** 2 + 0.5 / par))
    else:
        a = ((1 - mu**2) * perp + mu**2 * par)[None] / (1 + t[:, None] ** 2) ** 2
    ang = (a / (1 - a)) @ (w * (mu**2 - 1 / 3))
    return abs(1.5 / math.pi * GMSUN / length**3 * np.trapezoid(ang * t**3, np.log(t)))


def disc_check():
    """Vertical smoothing at the midplane by direct convolution, over the closed form used below."""
    lam2, h, out = 0.5, 0.7, []
    z = np.linspace(-60, 60, 2400001)
    for k in (0.1, 1.0, 3.0):
        q = math.sqrt(1 / lam2 + k * k)
        f = (np.exp(-k * np.abs(z)) - k * h * np.exp(-np.abs(z) / h)) / (1 - (k * h) ** 2)
        num = np.trapezoid(f * np.exp(-q * np.abs(z)) / (2 * lam2 * q), z)
        out.append(num / ((1 / (lam2 * q * (q + k)) - k * h / (lam2 * q * (q + 1 / h))) / (1 - (k * h) ** 2)))
    return np.array(out)


def smoothing(rr, rd, h, lam2):
    """Relative change of the in-plane field of an exponential disc (scale rd, height h, kpc) smoothed by (1 - lam2 lap)^-1, one lam2 per radius."""
    k = np.geomspace(1e-4 / rd, 400 / rd, 6000)
    kh = np.where(np.abs(k * h - 1) < 1e-6, k * h + 1e-5, k * h)
    q = np.sqrt(1 / lam2[:, None] + k[None] ** 2)
    sm = (1 / (lam2[:, None] * q * (q + k)) - kh / (lam2[:, None] * q * (q + 1 / h))) / (1 - kh**2)
    w = j1(k[None] * rr[:, None]) * k**2 / (1 + (k * rd) ** 2) ** 1.5
    return np.trapezoid(w * sm, np.log(k), axis=1) / np.trapezoid(w / (1 + kh), np.log(k), axis=1) - 1


def sparc(length_pc, scale=None, bound=False, points=False):
    """Relative change of g at the SPARC radii. Smoothed part: (1 - mu) g, with lam2 = 2 l^2 (1 - mu) ; bound: deep regime everywhere."""
    out, info = [], []
    for line in open(os.path.join(BASE, "data", "sparc", "SPARC_Lelli2016c.mrt"), encoding="utf-8"):
        c = line.split()
        f = os.path.join(BASE, "data", "sparc", (c[0] if c else "") + "_rotmod.dat")
        if len(c) < 18 or not os.path.exists(f) or not float(c[11]) > 0:
            continue
        rd, d = float(c[11]), np.loadtxt(f, comments="#", ndmin=2)
        r, v2 = d[:, 0], d[:, 3] * np.abs(d[:, 3]) + 0.5 * d[:, 4] ** 2 + 0.7 * d[:, 5] ** 2
        m = v2 > 0
        y = v2[m] * 1e6 / (r[m] * 1e3 * PC) / A0_B
        part = np.ones(m.sum()) if bound else psi_hb(y) / (y + psi_hb(y))             # 1 - mu
        out += list(np.abs(part * smoothing(r[m], rd, Q["scale_height_kpc"] if scale is None else scale(rd), 2 * length_pc**2 / 1e6 * part)))
        info += list(np.c_[r[m], d[m, 2] / np.maximum(d[m, 1], 1e-9)])
    o = np.array(out)
    if points:
        return o, np.array(info)                                     # radius (kpc) and relative error of the observed velocity
    return {"points": len(o), "max": float(o.max()), "p99": float(np.quantile(o, 0.99)), "median": float(np.median(o)), "share_above": float(np.mean(o > Q["sparc_change"]))}


def plummer(rh_pc, m, length_pc):
    """Mass-weighted r g of a Plummer sphere, with and without the filter, over the Newtonian value (no external field)."""
    a0 = A0_B
    b = rh_pc / 1.305 * PC                                           # 3D half-mass radius = 1.305 b ; rh taken as that radius
    gm = GMSUN * m
    r = b * np.geomspace(1e-3, 3e4, 4000)
    gn = gm * r / (r**2 + b**2) ** 1.5
    x_of = lambda p: np.exp(np.interp(np.log(np.maximum(p, 1e-30)), np.log(_P), np.log(_Y)))  # noqa: E731  # Newtonian field that gives (1 - mu) x = p
    p = psi_hb(gn / a0)
    free = p.copy()
    l2 = (length_pc * PC) ** 2
    lr = np.log(r)
    dl = lr[1] - lr[0]
    # B/2 = P a0 ; -2 l^2 (P'' + 2 P'/r - 2 P/r^2) + y(P) - gn/a0 = 0, in ln r
    for n in range(400):
        y = x_of(p)
        dy = np.maximum((x_of(p * 1.0001) - y) / (p * 1e-4), 1e-12)
        c = 2 * l2 / r**2
        lo, di, up = -c * (1 / dl**2 - 0.5 / dl), c * (2 / dl**2 + 2) + dy, -c * (1 / dl**2 + 0.5 / dl)
        res = np.zeros_like(p)
        res[1:-1] = lo[1:-1] * p[:-2] + (di - dy)[1:-1] * p[1:-1] + up[1:-1] * p[2:] + y[1:-1] - gn[1:-1] / a0
        di[0], up[0], res[0] = 1, -r[0] / r[1], p[0] - p[1] * r[0] / r[1]          # P ~ r at the centre
        di[-1], lo[-1], res[-1] = 1, 0, p[-1] - free[-1]
        ab = np.zeros((3, len(p)))
        ab[0, 1:], ab[1], ab[2, :-1] = up[:-1], di, lo[1:]
        dp = solve_banded((1, 1), ab, -res)
        t = 1.0
        while np.any(p + t * dp <= 0):
            t *= 0.5
        p = p + t * dp
        if np.max(np.abs(t * dp) / p) < 1e-9:
            break
    rho = (1 + (r / b) ** 2) ** -2.5
    avg = lambda g: np.trapezoid(rho * r**3 * r * g, lr)  # noqa: E731
    n0 = avg(gn)
    return {"without_filter": float(avg(gn + free * a0) / n0), "with_filter": float(avg(gn + p * a0) / n0), "iterations": n}


def growth_change():
    """Largest change of the growth at k = 0.2 and 1 per Mpc when |J_Y| is multiplied by the filter."""
    b = json.load(open(os.path.join(BASE, "results", "tour48_escalier_v98.json"), encoding="utf-8"))["best"]
    lm = Q["length_pc"] / 1e6
    out = []
    for kf, w in ((M.DBI(30.0, 1.77828e-5), None), (E.stairs(b["spacing"], b["height"], b["width"]), b["width"])):
        E.set_grid(w, 3.0)
        f = M.pressure_ratio
        t0 = E.transfer(kf, [0.2, 1.0], "mond")
        M.pressure_ratio = lambda q, k, jy: f(q, k, jy / (1 + 2 * (k * lm / M.AA) ** 2))
        t1 = E.transfer(kf, [0.2, 1.0], "mond")
        M.pressure_ratio = f
        out.append(float(np.max(np.abs(t1 / t0 - 1))))
    E.set_grid()
    return max(out)


def main():
    r = {"convexity": convexity()}
    L = Q["length_pc"] * PC
    r["q2"] = {"aux_hb": quadrupole(L), "v42_hb": quadrupole(L, "v42"), "v42_mu2d": quadrupole(L, "v42", "mu2d")}
    lim = 1.6e-27 + 2 * 1.8e-27                                      # Park et al. 2026, 2 sigma, as in constants.yaml
    r["q2_limit_2sigma"], r["q2_sigma"] = lim, 1.8e-27
    r["min_length_kau"] = {k: float((quadrupole(L, *a) / lim) ** (1 / 3) * L / 1.495978707e11 / 1e3) for k, a in (("aux_hb", ("aux", "hb")), ("v42_hb", ("v42", "hb")), ("v42_mu2d", ("v42", "mu2d")))}
    r["margin"] = 1.8e-27 / r["q2"]["aux_hb"]
    r["radial_residual_m_s2"] = GMSUN / (4 * L**2)
    r["check_disc"] = float(np.max(np.abs(disc_check() - 1)))
    r["growth_change"] = growth_change()
    r["sparc"] = sparc(Q["length_pc"])
    r["sparc_bound"] = sparc(Q["length_pc"], bound=True)
    r["sparc_thin"] = sparc(Q["length_pc"], lambda rd: 0.196 * rd**0.633)             # SPARC convention for the scale height
    r["sparc_by_length"] = {str(x): sparc(x) for x in (1.0, 5.0, 10.0, 20.0)}
    r["dwarfs"] = [{"r_half_pc": h, "mass": m, **{f"filter_{int(x)}_pc": plummer(h, m, x)["with_filter"] for x in (1.0, 10.0, Q["length_pc"])}, "without_filter": plummer(h, m, 1.0)["without_filter"]} for h, m in ((20, 1e3), (40, 1e3), (40, 1e4), (100, 1e5), (220, 5e5), (500, 1e7))]
    r["conditions"] = {"convex": r["convexity"]["hb"]["convex"], "cassini": r["margin"] >= Q["q2_margin"], "growth": r["growth_change"] < Q["growth_change"], "sparc": r["sparc"]["max"] < Q["sparc_change"]}
    r["available"] = all(r["conditions"].values())
    r["motion"] = {n: (v / 299792.458) ** 2 for n, v in (("spiral_220", 220.0), ("elliptical_250", 250.0), ("cluster_1000", 1000.0))}
    return r


if __name__ == "__main__":
    res = M.rnd(main())
    json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(res, indent=1, ensure_ascii=False))
