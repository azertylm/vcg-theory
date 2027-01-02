#!/usr/bin/env python3
"""Note V108, tour 58 : la lumière et le gaz sentent-ils la même gravité dans des spirales qui font loupe ?

    python scripts/168_tour58_loupes_v108.py checks      # environ 20 s : formules contrôlées, sans donnée de loupe
    python scripts/168_tour58_loupes_v108.py puissance   # environ 20 min : loupes fictives, tailles et redshifts réels, aucune masse lue
    python scripts/168_tour58_loupes_v108.py ajuste      # environ 2 min : les vraies loupes, une seule fois
Sorties : results/tour58_{controles,puissance,loupes}_v108.json. Hors audit.

Le gaz sent g_atomes + g_halo + lambda (a0 g_atomes)^1/2 ; la lumière ne sent que g_atomes + g_halo. lambda = 0 : même gravité. lambda = 1 : phonons du superfluide.
Bulbe de Hernquist, disque exponentiel mince vu incliné, halo gNFW (masse, concentration, pente libres). Vitesses vues à travers la fente et le flou de l'atmosphère.
"""
import json
import math
import os
import sys
from multiprocessing import Pool

import numpy as np
import yaml
from scipy.integrate import quad
from scipy.optimize import least_squares
from scipy.special import erf, iv, kv

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour58_{n}_v108.json")  # noqa: E731
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    P = yaml.safe_load(fh).get("round58", {})
G, C = 4.30091e-6, 299792.458                                           # kpc (km/s)^2 / Msun ; km/s
ACC = 1e-10 * 3.0856775814913673e19 / 1e6                               # 1e-10 m/s^2 in (km/s)^2 / kpc
H0, OM = 70.0, 0.3                                                      # cosmology of the SWELLS articles
RHOC = 3 * (H0 / 1e3) ** 2 / (8 * math.pi * G)                          # Msun / kpc^3
ASEC = math.pi / 180 / 3600


def rnd(x, n=5):
    if isinstance(x, dict):
        return {k: rnd(v, n) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [rnd(v, n) for v in x]
    return float(f"{x:.{n}g}") if isinstance(x, float) else x


def save(r, what):
    json.dump(rnd(json.loads(json.dumps(r, default=float))), open(RES(what), "w", encoding="utf-8"), indent=1, ensure_ascii=False)


# --- distances -----------------------------------------------------------------------------------------------------------------------------------------------

def comoving(z):
    return C / H0 * 1e3 * quad(lambda x: 1 / math.sqrt(OM * (1 + x) ** 3 + 1 - OM), 0, z)[0]


def sigma_crit(zl, zs):
    """Critical surface density, Msun / kpc^2."""
    a, b = comoving(zl), comoving(zs)
    return C**2 / (4 * math.pi * G) * b / (a * (b - a)) * (1 + zl)        # c^2 Ds / (4 pi G Dl Dls), angular distances


# --- one unit of mass: circular speed squared, and share seen by the lens inside an ellipse of area pi b^2 -----------------------------------------------------

def bulge_v2(a, r):
    return G * r / (r + a) ** 2


def bulge_sigma(a, s):
    s = np.maximum(s / a, 1e-7)
    s = np.where(np.abs(s - 1) < 1e-4, 1 + 1e-4, s)
    x = np.where(s < 1, np.arccosh(1 / np.minimum(s, 1 - 1e-12)) / np.sqrt(np.maximum(1 - s * s, 1e-12)), np.arccos(1 / np.maximum(s, 1 + 1e-12)) / np.sqrt(np.maximum(s * s - 1, 1e-12)))
    return ((2 + s * s) * x - 3) / (2 * math.pi * a * a * (1 - s * s) ** 2)


def disc_v2(rd, r):
    y = np.maximum(r / (2 * rd), 1e-7)
    return 2 * G / rd * y * y * (iv(0, y) * kv(0, y) - iv(1, y) * kv(1, y))


_U, _WU = np.polynomial.legendre.leggauss(96)
_T = (np.arange(48) + 0.5) * 2 * math.pi / 48


def in_ellipse(sigma, b, q):
    """Mass inside the ellipse of area pi b^2 and axis ratio q (long axis along the disc)."""
    s, w = 0.5 * (_U + 1), 0.5 * _WU
    rr = b * s[:, None]
    x, y = rr * np.cos(_T) / math.sqrt(q), rr * np.sin(_T) * math.sqrt(q)
    return float((sigma(x, y) * rr * b * w[:, None]).sum() * 2 * math.pi / len(_T))


# --- halo rho ~ x^-g (1 + x)^(g - 3): tables of the mass and of the projected mass ------------------------------------------------------------------------------

GG, LX = np.linspace(0, 1.9, 39), np.linspace(-5, 3, 161)


def _tables():
    x = np.geomspace(1e-8, 1e5, 8001)
    lx, m3, m2 = np.log(x), np.zeros((len(GG), len(LX))), np.zeros((len(GG), len(LX)))
    for i, g in enumerate(GG):
        f = 4 * math.pi * x ** (3 - g) * (1 + x) ** (g - 3)
        c = np.r_[0, np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(lx))] + 4 * math.pi * x[0] ** (3 - g) / (3 - g)
        m3[i] = np.interp(LX * math.log(10), lx, np.log(c))
        dm, xm = np.diff(c), np.sqrt(x[1:] * x[:-1])
        for j, q in enumerate(10**LX):
            m2[i, j] = math.log((dm * np.where(xm < q, 1, 1 - np.sqrt(np.maximum(1 - (q / xm) ** 2, 0)))).sum() + c[0])
    return m3, m2


M3, M2 = _tables()


def look(t, g, x):
    u = min(max(g, 0), 1.8999) / (GG[1] - GG[0])
    i = int(u)
    a, v = u - i, (np.clip(np.log10(x), -5, 2.9999) + 5) / (LX[1] - LX[0])
    j = v.astype(int)
    b = v - j
    return np.exp((1 - a) * ((1 - b) * t[i, j] + b * t[i, j + 1]) + a * ((1 - b) * t[i + 1, j] + b * t[i + 1, j + 1]))


def halo(lm, lc, g, r, b, share=0.85):
    """Circular speed squared at r and projected mass inside b ; M200 = 10^lm, c = r200 / r_-2 = 10^lc."""
    m = 10**lm
    r200 = (m / (4 / 3 * math.pi * 200 * RHOC)) ** (1 / 3)
    rs = r200 / 10**lc / (2 - g)
    k = m * share / look(M3, g, np.array([r200 / rs]))[0]
    return G * k * look(M3, g, r / rs) / r, k * look(M2, g, np.array([b / rs]))[0]


def conc(lm):
    """Dutton and Maccio 2014, z = 0, M200 in Msun / h."""
    return 0.905 - 0.101 * (lm + math.log10(H0 / 100) - 12)


def halo_mass(ms):
    """Moster, Naab and White 2013, z = 0, stars -> halo."""
    m1, n, b, g = 10**11.59, 0.0351, 1.376, 0.608
    lo, hi = 10.0, 15.0
    for _ in range(50):
        m = 0.5 * (lo + hi)
        lo, hi = (m, hi) if 2 * n * 10**m / ((10**m / m1) ** -b + (10**m / m1) ** g) < ms else (lo, m)
    return min(lo, 13.0)


# --- what the slit sees -------------------------------------------------------------------------------------------------------------------------------------------

NODES = np.r_[np.geomspace(0.02, 80, 90)]


def slit(x0, cosi, rgas, fwhm, width, nx=41, ny=121):
    """W with V_seen / sin i = W @ V(NODES): mean weighted by the light of the gas (scale rgas), slit on the long axis. Lengths in kpc."""
    s = max(fwhm, 1e-3) / 2.3548
    w = np.zeros((len(x0), len(NODES)))
    dx, ym = np.linspace(-3.5 * s, 3.5 * s, nx), min(3.5 * s + width / 2, 12 * rgas * cosi)
    y = np.linspace(-ym, ym, ny)
    ky = 0.5 * (erf((width / 2 - y) / (math.sqrt(2) * s)) + erf((width / 2 + y) / (math.sqrt(2) * s)))
    for k, q in enumerate(x0):
        xx, yy = np.meshgrid(q + dx, y / cosi, indexing="ij")
        r = np.maximum(np.hypot(xx, yy), 1e-3)
        f = np.exp(-0.5 * (dx / s) ** 2)[:, None] * ky[None, :] * np.exp(-r / rgas)
        c = f / f.sum() * xx / r
        j = np.clip(np.searchsorted(NODES, r) - 1, 0, len(NODES) - 2)
        t = np.clip((r - NODES[j]) / (NODES[j + 1] - NODES[j]), 0, 1)
        np.add.at(w[k], j.ravel(), (c * (1 - t)).ravel())
        np.add.at(w[k], j.ravel() + 1, (c * t).ravel())
    return w


class Lens:
    """Geometry of one lens ; lengths in kpc. radii: where the speed is measured ; b: circularised Einstein radius ; q: axis ratio of the critical curve."""
    def __init__(s, name, zl, rb, rd, qd, radii, b, q=0.7, qb=0.8, seeing=1.0, width=1.0, thick=0.15, smear=True, inc=None):
        s.name, s.kpc = name, comoving(zl) / (1 + zl) * ASEC
        s.a, s.rd, s.r, s.b = rb / 1.8153, rd, np.asarray(radii, float), b
        s.cosi = math.cos(math.radians(inc)) if inc else math.sqrt(max((qd**2 - thick**2) / (1 - thick**2), 0.01))
        s.vb, s.vd = bulge_v2(s.a, NODES), disc_v2(rd, NODES)
        if smear:
            s.w = slit(s.r, s.cosi, rd, seeing * s.kpc, width * s.kpc)
        else:
            j = np.clip(np.searchsorted(NODES, s.r) - 1, 0, len(NODES) - 2)
            t = (s.r - NODES[j]) / (NODES[j + 1] - NODES[j])
            s.w = np.zeros((len(s.r), len(NODES)))
            s.w[np.arange(len(s.r)), j], s.w[np.arange(len(s.r)), j + 1] = 1 - t, t
        s.pb = in_ellipse(lambda x, y: bulge_sigma(s.a, np.sqrt(x * x * qb + y * y / qb)), b, q)
        s.pd = in_ellipse(lambda x, y: np.exp(-np.hypot(x, y / qd) / rd) / (2 * math.pi * rd * rd * qd), b, q)

    def see(s, lb, ld, lm, lc, g, lam, a0, dark=None):
        """Speeds (divided by sin i) and mass inside the critical curve."""
        mb, md = 10**lb, 10**ld
        v2 = mb * s.vb + md * s.vd
        vh, ph = halo(lm, lc, g, NODES, s.b) if dark is None else dark
        v = np.sqrt(np.maximum(v2 + vh + lam * np.sqrt(a0 * ACC * v2 * NODES), 1.0))       # R (a0 g_b)^1/2 = (a0 R v_b^2)^1/2
        return s.w @ v, mb * s.pb + md * s.pd + ph


# --- fit ----------------------------------------------------------------------------------------------------------------------------------------------------------

def width(c, L):
    """Width of the unknown projection factor ; J2141 has a published inclination and its slit lies on the major axis."""
    return 0.0 if L.name == "J2141" else c.get(f"projection_{L.name}", c.get("projection", 0.0))


def residuals(p, lenses, data, c, lam):
    """data: (speeds, errors, mass in the critical curve, relative error, log bulge, log disc from the colours with a Chabrier mass function, log halo)."""
    n = len(lenses)
    q, ab, ad = p[: 5 * n].reshape(n, 5), p[5 * n], p[5 * n + 1]
    la, r = p[-1] if lam is None else lam, []
    wide = [width(c, L) for L in lenses]                                     # after the fact: one unknown projection factor per galaxy
    k = p[5 * n + 2: 6 * n + 2] if any(wide) else np.zeros(n)
    for L, d, (lb, ld, lm, lc, g), s in zip(lenses, data, q, k):
        v, m = L.see(lb, ld, lm, lc, g, la, c["a0"])
        r += [*((v * (1 + s) - d["v"]) / d["ev"])]
        if width(c, L):
            r.append(s / width(c, L))
        if c["use_lens"]:
            r.append((m / d["m"] - 1) / d["em"])
        r += [(lc - conc(lm)) / c["conc"], (lb - d["sps"][0] - ab) / c["stars"], (ld - d["sps"][1] - ad) / c["stars"]]
        if c["halo_mass"]:
            r.append((lm - halo_mass(10 ** (d["sps"][0] + ab) + 10 ** (d["sps"][1] + ad))) / c["halo_mass"])
    if c["same_imf"]:
        r.append((ab - ad) / c["same_imf"])
    return np.array(r)


STARTS = ((0.1, 1.0, 0.3), (0.1, 0.3, 0.8), (0.3, 0.6, 0.0))


def fit(lenses, data, c, lam, starts=STARTS, warm=()):
    """Best fit from several starts ; warm: solutions already found (used when lambda is free)."""
    lo, hi, best = [], [], None
    for d in data:
        lo += [d["sps"][0] - 1.5, d["sps"][1] - 1.5, 9.0, 0.0, 0.0]
        hi += [d["sps"][0] + 1.5, d["sps"][1] + 1.5, 14.5, 2.0, c["slope_max"]]
    lo, hi = lo + [c["imf"][0]] * 2, hi + [c["imf"][1]] * 2
    free = [0.0] * len(data) if any(width(c, L) for L in lenses) else []
    lo, hi = lo + [-0.6 * (width(c, L) > 0) - 1e-3 for L, _ in zip(lenses, free)], hi + [0.6 * (width(c, L) > 0) + 1e-3 for L, _ in zip(lenses, free)]
    if lam is None:
        lo, hi = lo + [-1.5], hi + [3.0]
    lo, hi = np.array(lo), np.array(hi)
    first = [[q for d in data for q in (d["sps"][0] + a, d["sps"][1] + a, d["sps"][2], conc(d["sps"][2]), g)] + [a, a] + free + ([la] if lam is None else []) for a, g, la in starts]
    for x in first + [list(w) for w in warm]:
        s = least_squares(residuals, np.clip(x, lo + 1e-4, hi - 1e-4), bounds=(lo, hi), args=(lenses, data, c, lam), x_scale="jac", max_nfev=80)
        best = s if best is None or s.cost < best.cost else best
    return best


def three(lenses, data, c):
    """lambda = 0, lambda = 1, lambda free (started from the two others)."""
    f0, f1 = fit(lenses, data, c, 0.0), fit(lenses, data, c, 1.0)
    return f0, f1, fit(lenses, data, c, None, starts=(STARTS[0],), warm=(np.r_[f0.x, 0.0], np.r_[f1.x, 1.0]))


# --- power: fictitious lenses, real sizes and redshifts ---------------------------------------------------------------------------------------------------------------

def dark_superfluid(L, ms):
    """A superfluid core holds little dark matter near the centre (round 57): a flat core, here a halo of slope 0 and low concentration."""
    return halo(halo_mass(ms), conc(halo_mass(ms)) - 0.35, 0.0, NODES, L.b)


def mock(seed, names, c, truth):
    g, W = np.random.default_rng(seed), P["mock"]
    ab, ad, lenses, data = g.uniform(*W["imf_bulge"]), g.uniform(*W["imf_disc"]), [], []
    for n in names:
        q = P["geometry"][n]
        ms, bt, be = 10 ** g.uniform(*W["log_stars"]), g.uniform(*q.get("bulge_share", W["bulge_share"])), g.uniform(*W["einstein_arcsec"])
        kpc = comoving(q["z"]) / (1 + q["z"]) * ASEC
        rd = q["disc_r50"] / 1.678
        r = np.arange(max(W["inner_arcsec"] * kpc, rd), max(3 * rd, W["outer_arcsec"] * kpc) + 1e-9, W["step_arcsec"] * kpc)
        make = lambda k=1.0, kb=1.0, dq=0.0: Lens(n, q["z"], q["bulge_r50"] * kb, rd * k, min(max(q.get("disc_q", W["disc_q"]) + dq, 0.2), 0.9), r, be * kpc, seeing=q.get("seeing", 1.0), inc=q.get("inc"))  # noqa: E731
        L = make()
        true = make(1 + W["size_disc"] * g.normal(), max(0.5, 1 + W["size_bulge"] * g.normal()), W["disc_q_error"] * g.normal())
        true.w = slit(true.r, true.cosi, true.rd * 10 ** (W["gas_scale_dex"] * g.normal()), q.get("seeing", 1.0) * kpc, kpc)
        lb, ld = math.log10(ms * bt), math.log10(ms * (1 - bt))
        sps = [lb - ab + c["stars"] * g.normal(), ld - ad + c["stars"] * g.normal(), halo_mass(ms)]
        if truth == 0:
            lm = sps[2] + 0.2 * g.normal()
            v, m = true.see(lb, ld, lm, conc(lm) + 0.11 * g.normal(), float(np.clip(g.normal(*W["halo_slope"]), 0, 1.8)), 0.0, c["a0"])
        else:
            v, m = true.see(lb, ld, 0, 0, 0, truth, c["a0"], dark=dark_superfluid(true, ms))
        v = v * (1 + W["common_speed"] * g.normal()) * (1 + W["speed"] * g.normal(size=len(v)))
        lenses.append(L)
        data.append({"v": v, "ev": np.maximum(c["speed_floor"] * v, 1e-3), "m": m * (1 + W["lens"] * g.normal()), "em": c["lens_floor"], "sps": sps})
    return lenses, data


def _job(a):
    seed, names, c, truth = a
    L, d = mock(seed, names, c, truth)
    f0, f1, ff = three(L, d, c)
    return 2 * f0.cost, 2 * f1.cost, 2 * ff.cost, ff.x[-1]


def power(n=None, names=None, **k):
    c, out = {**P["fit"], **k}, {}
    for truth in (0, 1):
        with Pool(os.cpu_count()) as p:
            r = np.array(p.map(_job, [(5800 + i, names or P["lenses"], c, truth) for i in range(n or P["mock"]["draws"])], chunksize=1))
        d = r[:, 1] - r[:, 0]
        out[f"lambda_{truth}"] = {"D": np.percentile(d, (16, 50, 84)).tolist(), "same": float(np.mean(d >= P["threshold"])), "different": float(np.mean(d <= -P["threshold"])), "lambda": [float(np.median(r[:, 3])), float(np.diff(np.percentile(r[:, 3], (16, 84)))[0] / 2)], "chi2": float(np.median(r[:, 2]))}
    return out


# --- the real lenses (read after the protocol was pushed) -----------------------------------------------------------------------------------------------------------------

def observed(names=None, c=None, own_slit=False, gas=None, inc_shift=0.0):
    """Lenses and data. J2141: table, seen through my slit. The others: the ratio seen / circular speed is the one of the authors' own model,
    because the angle of the slit is not published (departure from the protocol, decided before any fit)."""
    D, c = yaml.safe_load(open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8"))["round58_data"], c or P["fit"]
    lenses, data = [], []
    for n in names or P["lenses"]:
        q, d = dict(P["geometry"].get(n) or D[f"geometry_{n}"]), D["lenses"][n]
        q["disc_q"] = D["disc_q_corrected"].get(n, q["disc_q"])
        kpc = comoving(q["z"]) / (1 + q["z"]) * ASEC
        b = d["einstein"][0] * kpc
        if n in D["rotation_table"]:
            t = np.array(D["rotation_table"][n])
            r, v, e, f = t[:, 0], t[:, 1], t[:, 2], np.full(len(t), math.sin(math.radians(q["inc"] + inc_shift)))      # seen speeds, not corrected for the inclination
        else:
            r, v, e = [], [], []
            for x, v1, e1, v2, e2 in D["rotation_figure"][n]:
                s = [(y, z) for y, z in ((v1, e1), (v2, e2)) if y is not None]
                r.append(x)
                v.append(np.mean([y for y, _ in s]))
                e.append(max(np.mean([z for _, z in s]), abs(s[0][0] - s[-1][0]) / 2))
            r, v, e, f = np.array(r), np.array(v), np.array(e), np.array(D["factor"][n])
        smear = n in D["rotation_table"]
        L = Lens(n, q["z"], q["bulge_r50"], q["disc_r50"] / 1.678, q["disc_q"], r * kpc, b, q=d["q"], seeing=q.get("seeing", 1.0), smear=smear, inc=(q["inc"] + inc_shift) if "inc" in q else None)
        if smear and gas:
            L.w = slit(L.r, L.cosi, gas, q.get("seeing", 1.0) * kpc, kpc)
        if own_slit and not smear:                                          # control: my slit, scaled to the authors' ratio at the last radius
            w = slit(L.r, L.cosi, L.rd, kpc, kpc)
            f = f[-1] * w.sum(1) / w.sum(1)[-1]
        m = d["mass"][0] * 1e10
        lenses.append(L)
        data.append({"v": v / f, "ev": np.maximum(c["speed_floor"] * v, e) / f, "m": m, "em": max(c["lens_floor"], d["mass"][1] / d["mass"][0]), "sps": [*d["stars"], halo_mass(10 ** d["stars"][0] * 1.4 + 10 ** d["stars"][1] * 1.4)], "m_from_b": math.pi * b * b * sigma_crit(q["z"], q["zs"])})
    return lenses, data


def mock_real(seed, c, truth, names=None):
    """Same radii, errors, sizes and Einstein radii as the real lenses ; masses drawn at random. No real speed is used, only the relative errors."""
    g, W = np.random.default_rng(seed), P["mock"]
    L0, d0 = observed(names, c)
    ab, ad, data = g.uniform(*W["imf_bulge"]), g.uniform(*W["imf_disc"]), []
    for L, d in zip(L0, d0):
        n = L.name
        q = P["geometry"].get(n) or {}
        ms, bt = 10 ** g.uniform(*W["log_stars"]), g.uniform(*q.get("bulge_share", W["bulge_share"]))
        t = Lens(n, 0.1, L.a * 1.8153 * max(0.5, 1 + W["size_bulge"] * g.normal()), L.rd * (1 + W["size_disc"] * g.normal()), 0.5, L.r, L.b, smear=False)
        t.w, t.pd, t.cosi = L.w, L.pd, L.cosi                               # same slit and same aperture for the disc
        lb, ld = math.log10(ms * bt), math.log10(ms * (1 - bt))
        sps = [lb - ab + c["stars"] * g.normal(), ld - ad + c["stars"] * g.normal(), halo_mass(ms)]
        if truth == 0:
            lm = sps[2] + 0.2 * g.normal()
            v, m = t.see(lb, ld, lm, conc(lm) + 0.11 * g.normal(), float(np.clip(g.normal(*W["halo_slope"]), 0, 1.8)), 0.0, c["a0"])
        else:
            v, m = t.see(lb, ld, 0, 0, 0, truth, c["a0"], dark=dark_superfluid(t, ms))
        rel = d["ev"] / d["v"]
        v = v * (1 + W["common_speed"] * g.normal()) * (1 + rel * g.normal(size=len(v)))
        data.append({"v": v, "ev": rel * v, "m": m * (1 + d["em"] * g.normal()), "em": d["em"], "sps": sps})
    return L0, data


def _job_real(a):
    seed, c, truth, names = a
    L, d = mock_real(seed, c, truth, names)
    f0, f1, ff = three(L, d, c)
    return 2 * f0.cost, 2 * f1.cost, 2 * ff.cost, ff.x[-1]


def power_real(n=None, names=None, **k):
    c, out = {**P["fit"], **k}, {}
    for truth in (0, 1):
        with Pool(os.cpu_count()) as p:
            r = np.array(p.map(_job_real, [(6800 + i, c, truth, names) for i in range(n or P["mock"]["draws"])], chunksize=1))
        d = r[:, 1] - r[:, 0]
        out[f"lambda_{truth}"] = {"D": np.percentile(d, (16, 50, 84)).tolist(), "same": float(np.mean(d >= P["threshold"])), "different": float(np.mean(d <= -P["threshold"])), "lambda": [float(np.median(r[:, 3])), float(np.diff(np.percentile(r[:, 3], (16, 84)))[0] / 2)], "chi2_median": float(np.median(r[:, 2])), "chi2_99": float(np.percentile(r[:, 2], P["chi2_centile"]))}
    return out


def interval(lenses, data, c, f, dchi=4.8, hi=4.0, lo=-3.0):
    """Values of lambda where chi2 rises by dchi above the minimum."""
    x0, c0, out = f.x[-1], 2 * f.cost, []
    for s, end in ((-1, lo), (1, hi)):
        a, b, w = x0, x0 + s * 0.15, f.x[:-1]
        g = lambda z, w: fit(lenses, data, c, z, starts=(), warm=(w,))  # noqa: E731
        while True:
            q = g(b, w)
            w = q.x
            if 2 * q.cost - c0 > dchi or abs(b) >= abs(end):
                break
            a, b = b, b + s * 0.15
        for _ in range(8):
            m = 0.5 * (a + b)
            q = g(m, w)
            a, b = (m, b) if 2 * q.cost - c0 <= dchi else (a, m)
        out.append(0.5 * (a + b))
    return out


def seen_by_light(lenses, f, c, lam):
    """Gravity for light over gravity for the gas, at the Einstein radius and at the measured radii."""
    out, q = {}, f.x[: 5 * len(lenses)].reshape(-1, 5)
    for L, (lb, ld, lm, lc, g) in zip(lenses, q):
        x = np.r_[L.b, L.r]
        v2 = 10**lb * bulge_v2(L.a, x) + 10**ld * disc_v2(L.rd, x)
        h = halo(lm, lc, g, x, L.b)[0]
        n = (v2 + h) / (v2 + h + lam * np.sqrt(c["a0"] * ACC * v2 * x))
        out[L.name] = {"einstein": float(n[0]), "measured": [float(n[1:].min()), float(n[1:].max())], "log_bulge": float(lb), "log_disc": float(ld), "log_stars": float(np.log10(10**lb + 10**ld)), "halo": [float(lm), float(lc), float(g)], "dark_share_einstein": float(h[0] / (v2[0] + h[0]))}
    return out


def analyse(names=None, full=False, obs=None, **k):
    c = {**P["fit"], **k}
    L, d = observed(names, c, **(obs or {}))
    f0, f1, ff = three(L, d, c)
    n = len(L)
    r = {"D": 2 * (f1.cost - f0.cost), "chi2": {"lambda_0": 2 * f0.cost, "lambda_1": 2 * f1.cost, "free": 2 * ff.cost}, "lambda": float(ff.x[-1]), "imf_bulge_disc": {"lambda_0": f0.x[5 * n: 5 * n + 2].tolist(), "lambda_1": f1.x[5 * n: 5 * n + 2].tolist()}}
    if full:
        r["interval_95"] = interval(L, d, c, ff)
        r["interval_68"] = interval(L, d, c, ff, dchi=1.0)
        r["galaxies"] = {"lambda_0": seen_by_light(L, f0, c, 0.0), "lambda_1": seen_by_light(L, f1, c, 1.0), "free": seen_by_light(L, ff, c, ff.x[-1])}
        r["residuals"] = {}
        for tag, f, la in (("lambda_0", f0, 0.0), ("lambda_1", f1, 1.0)):
            q = f.x[: 5 * n].reshape(-1, 5)
            r["residuals"][tag] = {x.name: {"speed_sigma": ((x.see(*q[i], la, c["a0"])[0] - d[i]["v"]) / d[i]["ev"]).tolist(), "lens_sigma": float((x.see(*q[i], la, c["a0"])[1] / d[i]["m"] - 1) / d[i]["em"])} for i, x in enumerate(L)}
    return r


def real():
    out = {"main": analyse(full=True)}
    save(out, "loupes")
    o = out["main"]
    print("D", round(o["D"], 2), "chi2", o["chi2"], "lambda", round(o["lambda"], 3), o["interval_68"], o["interval_95"], flush=True)
    names = P["lenses"]
    tests = {"a0_0.87": {"a0": 0.87}, "errors_8_percent": {"speed_floor": 0.08, "lens_floor": 0.08}, "without_the_lens": {"use_lens": False}, "stars_0.25_dex": {"stars": 0.25}, "halo_mass_tied": {"halo_mass": 0.2},
             "with_J0841": {"names": names + ["J0841"]}, "my_slit": {"obs": {"own_slit": True}}, "uniform_gas_J2141": {"obs": {"gas": 40.0}}, "J2141_inc_plus_3": {"obs": {"inc_shift": 3.0}}, **{f"without_{n}": {"names": [x for x in names if x != n]} for n in names}}
    out["controls"] = {}
    for n, k in tests.items():
        r = out["controls"][n] = analyse(**k)
        print(f"{n:22s} D {r['D']:6.2f}  lambda {r['lambda']:5.2f}  chi2 {r['chi2']['free']:.1f}", flush=True)
        save(out, "loupes")
    out["one_by_one"] = {n: analyse(names=[n], full=True) for n in names + ["J0841"]}
    for n, r in out["one_by_one"].items():
        print(n, "D", round(r["D"], 2), "lambda", round(r["lambda"], 2), [round(x, 2) for x in r["interval_68"]], flush=True)
    save(out, "loupes")
    return out


def after():
    """Added after the result: the projection factor of four galaxies comes from a model with lambda = 0, so let it be free ; and what a better sample would do."""
    out = {"projection_free": {}}
    if os.path.exists(RES("apres_coup")):                                  # ten fictitious lenses: long, and independent of the data
        old = json.load(open(RES("apres_coup"), encoding="utf-8"))
        out.update({k: old[k] for k in ("power_ten_lenses_5_percent",) if k in old})
    for s in (0.05, 0.1, 0.2):
        r = analyse(projection=s, full=s == 0.1)
        out["projection_free"][str(s)] = r
        print("projection", s, "D", round(r["D"], 2), "lambda", round(r["lambda"], 2), r.get("interval_95"), flush=True)
    # asked by the first agent: at lambda = 1 the discs sit on the lower bound of the protocol (half a Chabrier mass)
    out["lower_bound_of_the_stars"] = {str(lo): analyse(imf=[lo, P["fit"]["imf"][1]])["D"] for lo in (-0.3, -0.6, -1.2)}
    print("lower bound", out["lower_bound_of_the_stars"], flush=True)
    L, d = observed()
    c = {**P["fit"], "projection": 0.1}
    f = three(L, d, c)
    n = len(L)
    out["projection_wanted"] = {t: dict(zip(P["lenses"], (1 + q.x[5 * n + 2: 6 * n + 2]).tolist())) for t, q in zip(("lambda_0", "lambda_1"), f)}
    save(out, "apres_coup")
    out["power_real_with_projection_0.1"] = power_real(n=60, projection=0.1)
    print(json.dumps(out["power_real_with_projection_0.1"]), flush=True)
    save(out, "apres_coup")
    out["power_real_with_projection_of_J1331_only"] = power_real(n=60, projection_J1331=0.2)
    print(json.dumps(out["power_real_with_projection_of_J1331_only"]), flush=True)
    r = out["projection_of_J1331_free"] = analyse(projection_J1331=0.2, full=True)
    print("J1331 free: D", round(r["D"], 2), "lambda", round(r["lambda"], 2), r["interval_95"], flush=True)
    save(out, "apres_coup")
    if "power_ten_lenses_5_percent" not in out:
        out["power_ten_lenses_5_percent"] = power(n=40, names=P["lenses"] * 2)
        save(out, "apres_coup")


PUBLISHED = {"J0915": 10.94, "J0955": 11.14, "J1251": 11.35, "J1331": 11.37, "J2141": 10.99}      # log stars, lens and rotation together, same gravity: arXiv:1206.4310v2 (table 2), arXiv:1101.1622


def checks():
    """Formulas against closed forms, mass inside the critical curve against the published one, stars at lambda = 0 against the published ones."""
    m, out = 1e11, {}
    a = 2.0 / 1.8153
    out["bulge_inside_its_half_light_radius"] = in_ellipse(lambda x, y: m * bulge_sigma(a, np.hypot(x, y)), 2.0, 1.0) / m                     # 0.5
    out["disc_face_on"] = in_ellipse(lambda x, y: m / (2 * math.pi * 16) * np.exp(-np.hypot(x, y) / 4), 5.0, 1.0) / (m * (1 - (1 + 5 / 4) * math.exp(-5 / 4)))      # 1
    r, x = np.array([5.0, 50.0]), None
    v2, p2 = halo(12.3, 0.9, 1.0, r, 5.0, share=1.0)
    r200 = (10**12.3 / (4 / 3 * math.pi * 200 * RHOC)) ** (1 / 3)
    rs, ms = r200 / 10**0.9, 10**12.3 / (math.log(1 + 10**0.9) - 10**0.9 / (1 + 10**0.9))
    x = 5.0 / rs
    out["nfw_speed"] = (v2 / (G * ms * (np.log(1 + r / rs) - r / rs / (1 + r / rs)) / r)).tolist()                                           # 1
    out["nfw_projected"] = p2 / (ms * (math.log(x / 2) + math.acosh(1 / x) / math.sqrt(1 - x * x)))                                          # 1
    flat = slit(np.array([8.0]), 0.3, 50.0, 0.05, 0.05) @ np.full(len(NODES), 200.0)
    out["slit_without_blur"] = float(flat[0] / 200)                                                                                           # 1
    L, d = observed(P["lenses"] + ["J0841"])
    out["mass_from_radius_over_published"] = {q.name: z["m_from_b"] / z["m"] for q, z in zip(L, d)}
    if os.path.exists(RES("loupes")):
        g = json.load(open(RES("loupes"), encoding="utf-8"))["main"]["galaxies"]["lambda_0"]
        out["stars_minus_published_dex"] = {n: g[n]["log_stars"] - v for n, v in PUBLISHED.items()}
    save(out, "controles")
    print(json.dumps(rnd(out), indent=1))


def _main_power():
    out = {"base": power()}
    print(json.dumps(out, indent=1), flush=True)
    for name, k in (("errors_8_percent", {"speed_floor": 0.08, "lens_floor": 0.08}), ("without_the_lens", {"use_lens": False})):
        out[name] = power(n=40, **k)
        print(name, json.dumps(out[name]), flush=True)
        save(out, "puissance")


def _main_power_real():
    out = json.load(open(RES("puissance"), encoding="utf-8"))
    out["real_radii_and_errors"] = power_real()
    save(out, "puissance")
    print(json.dumps(out["real_radii_and_errors"], indent=1))


if __name__ == "__main__":
    {"checks": checks, "puissance": _main_power, "puissance_reelle": _main_power_real, "ajuste": real, "apres_coup": after}[sys.argv[1]]()
