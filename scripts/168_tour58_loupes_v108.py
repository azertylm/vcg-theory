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

def residuals(p, lenses, data, c, lam):
    """data: (speeds, errors, mass in the critical curve, relative error, log bulge, log disc from the colours with a Chabrier mass function, log halo)."""
    n = len(lenses)
    q, ab, ad = p[: 5 * n].reshape(n, 5), p[5 * n], p[5 * n + 1]
    la, r = p[5 * n + 2] if lam is None else lam, []
    for L, d, (lb, ld, lm, lc, g) in zip(lenses, data, q):
        v, m = L.see(lb, ld, lm, lc, g, la, c["a0"])
        r += [*((v - d["v"]) / d["ev"])]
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
    if lam is None:
        lo, hi = lo + [-1.5], hi + [3.0]
    lo, hi = np.array(lo), np.array(hi)
    first = [[q for d in data for q in (d["sps"][0] + a, d["sps"][1] + a, d["sps"][2], conc(d["sps"][2]), g)] + [a, a] + ([la] if lam is None else []) for a, g, la in starts]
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


def _main_power():
    out = {"base": power()}
    print(json.dumps(out, indent=1), flush=True)
    for name, k in (("errors_8_percent", {"speed_floor": 0.08, "lens_floor": 0.08}), ("without_the_lens", {"use_lens": False})):
        out[name] = power(n=40, **k)
        print(name, json.dumps(out[name]), flush=True)
        save(out, "puissance")


if __name__ == "__main__":
    {"puissance": _main_power}[sys.argv[1]]()
