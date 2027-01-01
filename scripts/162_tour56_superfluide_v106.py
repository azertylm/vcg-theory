#!/usr/bin/env python3
"""Note V106, tour 56 : la matière noire superfluide de Berezhiani et Khoury. Se condense-t-elle toute seule, et que sentent les étoiles et la lumière ?

    python scripts/162_tour56_superfluide_v106.py checks   # environ 1 min : cas connus
    python scripts/162_tour56_superfluide_v106.py calme    # environ 1 min, volet A : collisions, amas, Amas du Boulet, condensation
    python scripts/162_tour56_superfluide_v106.py coeurs   # environ 10 min, volet B : 175 galaxies, balayage de m^2/alpha et de a0
Sorties : results/tour56_{controles,calme,coeurs}_v106.json. Hors audit.

Coeur superfluide : psi = mu_chapeau / m (en c^2), dpsi/dr = -g ; x et y : carré du gradient des phonons et potentiel chimique, en unités de alpha M_Pl a_b (équations 30 à 32 de arXiv:1711.05748).
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np
from scipy.optimize import brentq

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour56_{n}_v106.json")  # noqa: E731


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


T = _load("t150", "150_tour52_coquilles_v102.py")
M = T.M
K76 = _load("t76_v106", "76_tour27_energie_bulle_v44.py")
P = M.LIT["round56"]
PUB = P["published"]
C, G, FDM = 299792.458, M.G, M.OD / M.OM                             # km/s ; Mpc (km/s)^2 / Msun ; share of dark matter
MSUN_G, MPC_CM, EV_G, HBARC = 1.98841e33, 3.0856776e24, 1.78266192e-33, 1.973269804e-5          # g, cm, g per eV, eV cm
MPL = 2.435323e27                                                    # reduced Planck mass, eV
RHO_EV = MSUN_G / MPC_CM**3 / EV_G * HBARC**3                        # Msun/Mpc^3 -> eV^4
ACC_EV = 1e10 / MPC_CM / (C * 1e5) ** 2 * HBARC                      # (km/s)^2/Mpc -> eV
A_SI = 1e-10 * M.MPC_M / 1e6                                         # 1e-10 m/s^2 in (km/s)^2/Mpc
GYR = 977.792


def save(r, what):
    json.dump(M.rnd(json.loads(json.dumps(r, default=float))), open(RES(what), "w", encoding="utf-8"), indent=1, ensure_ascii=False)


# --- ordinary haloes -----------------------------------------------------------------------------------------------------------------------------------------

class Halo:
    """NFW dark matter with its baryons: density (Msun/Mpc^3), mass, one-dimensional dispersion. r in Mpc."""
    def __init__(self, h, rb=None, mb=None, share=FDM):
        self.r200, self.rs, self.m = h["r200"] / 1e3, h["rs"] / 1e3, h["m200"] * share
        self.r = np.geomspace(1e-5, 30 * self.r200, 3000)
        self.mu = lambda q: self.m * K76.mnfw(np.asarray(q) / self.rs) / K76.mnfw(self.r200 / self.rs)
        self.rho = lambda q: self.m / K76.mnfw(self.r200 / self.rs) / (4 * math.pi * np.asarray(q) * (np.asarray(q) + self.rs) ** 2)
        self.mb = np.zeros_like(self.r) if rb is None else np.exp(np.interp(np.log(self.r), np.log(rb), np.log(np.maximum(mb, 1e-9))))
        if rb is not None:
            self.mb = np.where(self.r < rb[0], self.mb * (self.r / rb[0]) ** 3, self.mb)
        g = G * (self.mu(self.r) + self.mb) / self.r**2
        self.p = tail(self.r, self.rho(self.r) * g)
        self.s2 = self.p / self.rho(self.r)

    def sigma(self, q):
        return np.sqrt(np.exp(np.interp(np.log(q), np.log(self.r), np.log(self.s2))))


def tail(r, f):
    """Integral of f from r to the end of the grid."""
    c = np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(r))
    return np.r_[c[-1] - np.r_[0, c[:-1]], 1e-3 * (c[-1] - c[-2])]


def galaxies():
    t, o = T.galaxy_table(), M.objects()["galaxies"]["obj"]
    return [(q["name"], q["halo"], t[q["name"]]) for q in o]


def rate(rho, v, s):
    """Collision rate (1/Gyr) with Bose enhancement ; s = (sigma/m) / (m/eV)^4 in cm^2/g, v in km/s."""
    n = rho * RHO_EV * (2 * math.pi / (v / C)) ** 3
    return s * n * rho * MSUN_G / MPC_CM**3 * v * 1e5 * GYR * 1e9 * 3.15576e7 / 977.792


def m_max(rho, sig):
    """Largest mass (eV) whose waves overlap: n lambda^3 = 2.612."""
    return (rho * RHO_EV * (2 * math.pi) ** 1.5 / (2.612 * (sig / C) ** 3)) ** 0.25


def calm_radius(h, s, gyr=None, v=None):
    """Radius where the rate times 10 Gyr (or the free-fall time 1/sqrt(G rho)) is one, Mpc."""
    r = np.geomspace(1e-4, 10 * h.r200, 800)
    rho, vel = h.rho(r), (math.sqrt(3) * h.sigma(r) if v is None else v(r))
    t = gyr if gyr else GYR / np.sqrt(G * rho)
    q = np.log(rate(rho, vel, s) * t)
    return float(np.exp(np.interp(0, -q, np.log(r))))


def calm():
    Q = P["calm"]
    gal, clu, out = galaxies(), M.objects()["clusters"]["obj"], {}
    need, mg, names = [], [], []
    for n, h, t in gal:
        k = Halo(h, t["gal"][0] / 1e3, t["gal"][1])
        r = t["r"][-1] / 1e3
        need.append(1 / (rate(k.rho(r), math.sqrt(3) * k.sigma(r), 1.0) * Q["gyr"]))
        mg.append(m_max(k.rho(r), k.sigma(r)))
        names.append(n)
    cap, mc, cap5 = [], [], []
    for q in clu:
        k = Halo(q["halo"])
        r, r5 = Q["cluster_r200"] * k.r200, q["rsoft"] / 1e3
        cap.append(1 / (rate(k.rho(r), math.sqrt(3) * k.sigma(r), 1.0) * Q["gyr"]))
        mc.append(m_max(k.rho(r5), k.sigma(r5)))
    sh = Q["share"]
    s_low, s_high = float(np.quantile(need, sh, method="higher")), float(np.quantile(cap, 1 - sh, method="lower"))
    b = Q["bullet"]
    win = [[max(s_low, 0), min(s_high, b[0])], [max(s_low, b[1]), s_high]]
    win = [w for w in win if w[0] <= w[1]]
    m_hi, m_lo = float(np.quantile(mg, 1 - sh, method="lower")), float(np.quantile(mc, sh, method="higher"))
    best = {}
    for name, s in (("bullet_limit", b[0]), ("clusters_limit", s_high)):
        best[name] = {"S": s, "galaxies_calm": float(np.mean(np.array(need) <= s)), "clusters_normal": float(np.mean(np.array(cap) >= s))}
    out = {"S_needed_by_galaxies": s_low, "S_allowed_by_clusters": s_high, "bullet_band": b, "window": win, "pass": bool(win), "shares": best, "S_galaxy_quantiles": np.quantile(need, (0.1, 0.5, 0.9)).tolist(), "S_cluster_quantiles": np.quantile(cap, (0.1, 0.5, 0.9)).tolist(),
           "overlap": {"m_max_galaxies": m_hi, "m_min_clusters": m_lo, "pass": bool(m_lo <= m_hi), "m_galaxies_quantiles": np.quantile(mg, (0.1, 0.5, 0.9)).tolist(), "m_clusters_quantiles": np.quantile(mc, (0.1, 0.5, 0.9)).tolist()}}
    # the same with the free-fall time, as in the article of 2018
    f = lambda k, r: 1 / (rate(k.rho(r), math.sqrt(3) * k.sigma(r), 1.0) * GYR / math.sqrt(G * k.rho(r)))  # noqa: E731
    a = [f(Halo(h, t["gal"][0] / 1e3, t["gal"][1]), t["r"][-1] / 1e3) for _, h, t in gal]
    c = [f(k, Q["cluster_r200"] * k.r200) for k in (Halo(q["halo"]) for q in clu)]
    out["free_fall_definition"] = {"S_needed_by_galaxies": float(np.quantile(a, sh, method="higher")), "S_allowed_by_clusters": float(np.quantile(c, 1 - sh, method="lower"))}
    i = np.argsort(need)[::-1][:12]
    out["hardest_galaxies"] = {names[j]: need[j] for j in i}
    save(out, "calme")
    print(json.dumps(out, indent=1, default=float))
    return out


# --- superfluid core, many galaxies and many central values at once ------------------------------------------------------------------------------------------

def phonon_table(beta):
    """x(y): (x + (2 beta/3 - 1) y) sqrt(x) = sqrt(x + (beta - 1) y)."""
    b, e = 2 * beta / 3 - 1, beta - 1
    # the density vanishes at x = -3 (beta - 1) y / (3 - beta): end of the core, at a slightly negative potential
    ye = brentq(lambda q: (-3 * e * q / (3 - beta) + b * q) ** 2 * (-3 * e * q / (3 - beta)) - (-3 * e * q / (3 - beta) + e * q), -5, -1e-6) if beta < 3 else 0.0
    yn = np.linspace(ye, 0, 400)
    f = lambda x, q: (x + b * q) ** 2 * x - (x + e * q)  # noqa: E731
    xn = np.array([brentq(f, max(-3 * e * q / (3 - beta) * 0.999, 1e-6), 3, args=(q,), xtol=1e-13) for q in yn])
    y = np.geomspace(1e-8, 1e14, 4401)
    x = np.array([brentq(lambda u: 2 * math.log(math.exp(u) + b * q) + u - math.log(math.exp(u) + e * q), -45, 60, xtol=1e-13) for q in y])
    return yn, xn, np.log(y), x


_TAB = {}


def phonons(y, beta):
    if beta not in _TAB:
        _TAB[beta] = phonon_table(beta)
    yn, xn, ly, lx = _TAB[beta]
    return np.where(y > 0, np.exp(np.interp(np.log(np.maximum(y, 1e-9)), ly, lx)), np.interp(y, yn, xn))


def edge(beta):
    """Potential (units of y) where the density of the core vanishes."""
    phonons(np.zeros(1), beta)
    return _TAB[beta][0][0]


class Model:
    def __init__(self, m2a, a0, beta=PUB["beta"]):
        """m2a in eV^2, a0 in units of 1e-10 m/s^2."""
        self.m2a, self.a0, self.beta = m2a, a0 * A_SI, beta
        self.ky = 2 * m2a / (MPL * ACC_EV)                           # y = ky psi / a_b
        self.kr = (2 / 3) * m2a * MPL * ACC_EV / RHO_EV              # density, times sqrt(a0 a_b)
        self.kp = (2 / 3) * MPL**2 * ACC_EV**2 / RHO_EV * C**2       # pressure in Msun/Mpc^3 (km/s)^2, times sqrt(a0) a_b^1.5

    def state(self, psi, ab):
        y = np.maximum(self.ky * psi / ab, edge(self.beta))
        x = phonons(y, self.beta)
        d = np.sqrt((self.beta - 1) * y + x)
        rho = self.kr * np.sqrt(self.a0 * ab) * (3 * (self.beta - 1) * y + (3 - self.beta) * x) / d
        return x, y, np.where(y > edge(self.beta) * (1 - 1e-9), np.maximum(rho, 0), 0)

    def pressure(self, x, y, ab):
        d = np.sqrt((self.beta - 1) * y + x)
        return self.kp * np.sqrt(self.a0) * ab**1.5 * ((y - x) * d + 2 * x * (d - (y - x) / (2 * d)))


class Sample:
    """All the galaxies on grids of r / r200."""
    NR = 420

    def __init__(self, items):
        self.h = [Halo(h, t["gal"][0] / 1e3, t["gal"][1]) for _, h, t in items]
        self.items, n = items, len(items)
        self.r200 = np.array([k.r200 for k in self.h])
        u = np.geomspace(1e-4, 1.0, self.NR)
        self.r = self.r200[:, None] * u
        self.mb = np.array([np.exp(np.interp(np.log(r), np.log(k.r), np.log(np.maximum(k.mb, 1e-9)))) for r, k in zip(self.r, self.h)])
        self.ab = np.maximum(G * self.mb / self.r**2, 1e-6)
        self.rn, self.mn = (np.array([getattr(k, f)(r) for r, k in zip(self.r, self.h)]) for f in ("rho", "mu"))
        self.m = np.array([k.m for k in self.h])
        at = lambda f: np.array([np.interp(r, k.r, tail(k.r, f(k))) for r, k in zip(self.r, self.h)])  # noqa: E731
        self.ib, self.i2, self.i3 = at(lambda k: k.rho(k.r) * G * k.mb / k.r**2), at(lambda k: k.rho(k.r) * G * k.mu(k.r) / k.r**2), at(lambda k: k.rho(k.r) * G / k.r**2)
        self.pn = self.ib + self.i2
        self.n = n

    def integrate(self, mod, psi0):
        """Cores for an array psi0 (galaxies, values): psi, mass, density, pressure on the radial grid."""
        ng, nv = psi0.shape
        psi, mass = np.empty((self.NR, ng, nv)), np.empty((self.NR, ng, nv))
        rho, pre = np.empty_like(psi), np.empty_like(psi)
        r0, ab0 = self.r[:, :1], self.ab[:, :1]
        x, y, d = mod.state(psi0, ab0)
        p, m = psi0.copy(), 4 * math.pi / 3 * r0**3 * d
        for i in range(self.NR):
            r, ab = self.r[:, i : i + 1], self.ab[:, i : i + 1]
            x, y, d = mod.state(p, ab)
            psi[i], mass[i], rho[i], pre[i] = p, m, d, np.where(d > 0, mod.pressure(x, y, ab), 0)
            if i == self.NR - 1:
                break
            r1, ab1, mb = self.r[:, i + 1 : i + 2], self.ab[:, i + 1 : i + 2], self.mb[:, i : i + 1]
            h, rm, abm, mbm = r1 - r, 0.5 * (r1 + r), np.sqrt(ab * ab1), np.sqrt(mb * self.mb[:, i + 1 : i + 2])
            pm, mm = p - 0.5 * h * G * (m + mb) / r**2 / C**2, m + 0.5 * h * 4 * math.pi * r**2 * d
            _, _, dm = mod.state(pm, abm)
            p = p - h * G * (mm + mbm) / rm**2 / C**2
            m = m + h * 4 * math.pi * rm**2 * dm
        return psi, mass, rho, pre

    def match(self, psi, mass, rho, pre, branch):
        """Junction with the envelope k x NFW: same density and same pressure. Two solutions in general: a small core (branch 0, the pressure of the core falls below that of the envelope) and a large one (branch 1).
        Returns the index of the junction (float), k, the total mass inside r200, whether the core goes beyond r200, whether a junction exists."""
        t = lambda a: a.T[:, :, None]  # noqa: E731
        with np.errstate(divide="ignore", invalid="ignore"):
            k = rho / t(self.rn)
            pe = k * (t(self.ib) + (mass - k * t(self.mn)) * t(self.i3)) + k**2 * t(self.i2)
            q = np.where(rho > 0, pre / np.maximum(pe, 1e-300) - 1, np.nan)
            up = ((q[:-1] > 0) & (q[1:] <= 0)) if branch == 0 else ((q[:-1] <= 0) & (q[1:] > 0))
        nr = self.NR
        last = nr - 2 - np.argmax(up[::-1], 0)                       # outermost crossing
        has = up.any(0)
        inside = (rho[-1] > 0) & ~has & (branch == 1)                # the core goes beyond r200
        j = np.where(inside, nr - 1, np.where(has, last, 0))
        take = lambda a, i: np.take_along_axis(a, i[None], 0)[0]  # noqa: E731
        j1 = np.minimum(j + 1, nr - 1)
        qa, qb = take(q, j), take(q, j1)
        w = np.where(has, qa / np.where(has, qa - qb, 1.0), 0.0)
        lin = lambda a: (1 - w) * take(a, j) + w * take(a, j1)  # noqa: E731
        kk, mc = lin(np.nan_to_num(k)), lin(mass)
        mn = (1 - w) * np.take_along_axis(self.mn, j, 1) + w * np.take_along_axis(self.mn, j1, 1)
        tot = np.where(inside, mc, np.where(has, mc + kk * (self.m[:, None] - mn), np.nan))
        return j + w, kk, tot, inside, has

    def solve(self, mod, branch=0, coarse=90, fine=40):
        """Central value that gives the mass of the ordinary halo."""
        grid = np.tile(np.geomspace(1e-9, 1e-2, coarse), (self.n, 1))
        a, b = np.empty(self.n), np.empty(self.n)
        for step in range(3):
            tot = self.match(*self.integrate(mod, grid), branch)[2]
            e = np.log(tot) - np.log(self.m)[:, None]
            for i in range(self.n):
                c = np.flatnonzero(e[i] > 0)
                c = max(int(c[0]), 1) if len(c) else 1               # first value with too much mass ; the one before has less, or no junction
                a[i], b[i] = grid[i, c - 1], grid[i, c]
            if step < 2:
                grid = np.geomspace(a, b, fine, axis=1)
        v, ok = np.full(self.n, 1e-9), np.zeros(self.n, bool)
        for i in range(self.n):
            c = np.flatnonzero((e[i][:-1] <= 0) & (e[i][1:] > 0))
            if len(c):
                c = c[0]
                v[i], ok[i] = math.exp(np.interp(0, e[i][c : c + 2], np.log(grid[i][c : c + 2]))), True
        o = self.integrate(mod, v[:, None])
        j, k, tot, ins, has = self.match(*o, branch)
        return {"ok": ok & (ins | has)[:, 0], "psi0": v, "j": j[:, 0], "k": k[:, 0], "total": np.nan_to_num(tot[:, 0]), "inside": ins[:, 0], "core": [q[:, :, 0].T for q in o]}

    def both(self, mod):
        """Small core when it exists, as in the article ; large core otherwise."""
        s, l = self.solve(mod, 0), self.solve(mod, 1)
        u = ~s["ok"]
        r = {k: np.where(u, l[k], s[k]) for k in ("ok", "psi0", "j", "k", "total", "inside")}
        r["core"] = [np.where(u[:, None], a, b) for a, b in zip(l["core"], s["core"])]
        r["large"] = u & l["ok"]
        return r, s, l

    def observe(self, mod, s):
        """Dark mass, phonon force and energies of the joined halo."""
        psi, mass, rho, pre = s["core"]
        idx = np.arange(self.NR)[None]
        core = idx <= s["j"][:, None]
        rc = np.array([np.interp(j, np.arange(self.NR), r) for j, r in zip(s["j"], self.r)])
        mc = np.array([np.interp(j, np.arange(self.NR), m) for j, m in zip(s["j"], mass)])
        mnc = np.array([np.interp(j, np.arange(self.NR), m) for j, m in zip(s["j"], self.mn)])
        dark = np.where(core, mass, mc[:, None] + s["k"][:, None] * (self.mn - mnc[:, None]))
        x, _, _ = mod.state(psi, self.ab)
        ph = np.where(core, np.sqrt(mod.a0 * self.ab * x), 0)
        k = s["k"][:, None]
        pe = k * (self.ib + (mc[:, None] - k * mnc[:, None]) * self.i3) + k**2 * self.i2
        return dark, ph, rc, pe, core

    def energy(self, dark, core=None, psi=None, pe=None):
        """Gravity of the dark mass on itself and with the baryons, motion of the envelope, compression of the core ; inside r200, per galaxy (Msun (km/s)^2)."""
        dm = np.diff(dark, axis=1, prepend=0)
        r = self.r
        vb = tailm(G * np.diff(self.mb, axis=1, prepend=0) / r) + G * self.mb / r
        w = -(G * dark / r * dm).sum(1) - (vb * dm).sum(1)
        vol = 4 * math.pi * r**3 * np.gradient(np.log(r), axis=1)
        if core is None:
            return w + 1.5 * (self.pn * vol).sum(1)
        return w + np.where(core, 0, 1.5 * pe * vol).sum(1) + np.where(core, np.maximum(psi, 0) * C**2 / 3 * dm, 0).sum(1)


def tailm(a):
    """Sum of the elements strictly outside."""
    c = np.cumsum(a[:, ::-1], 1)[:, ::-1]
    return c - a


def score(S, mod, s):
    dark, ph, rc, pe, core = S.observe(mod, s)
    L = P["light"]
    rows = []
    e0, e1 = S.energy(S.mn), S.energy(dark, core, s["core"][0], pe)
    for i, (name, h, t) in enumerate(S.items):
        r = t["r"] / 1e3
        gb = G * np.interp(t["r"], *t["gal"]) / r**2
        gm = M.nu(gb / M.A0) * gb
        gd, gp = np.interp(r, S.r[i], dark[i]) * G / r**2, np.where(r <= rc[i], np.interp(r, S.r[i], ph[i]), 0)
        q = np.array(L["kpc"]) / 1e3
        b = np.interp(q, S.h[i].r, S.h[i].mb)
        q = np.minimum(q, S.r200[i])
        li = np.log10((np.interp(q, S.r[i], dark[i]) + b) / (np.interp(q, S.r[i], S.mn[i]) + b))
        rows.append({"name": name, "ok": bool(s["ok"][i]), "star": float(np.mean(np.log10((gb + gd + gp) / gm))), "star_last": float(np.log10((gb + gd + gp) / gm)[-1]), "star_obs": float(np.mean(np.log10((gb + gd + gp) / t["gobs"]))),
                     "no_phonon": float(np.mean(np.log10((gb + gd) / gm))), "mass_over_phonon": float(np.median(gd / np.maximum(gp, 1e-3 * gd))), "core_kpc": float(rc[i] * 1e3), "core_over_last": float(rc[i] / r[-1]), "light": li.tolist(),
                     "energy": float((e1[i] - e0[i]) / abs(e0[i])), "mass_error": float(s["total"][i] / S.m[i] - 1), "core_mass": float(np.interp(rc[i], S.r[i], dark[i]) / S.m[i]), "k": float(s["k"][i]), "large": bool(s["large"][i]) if "large" in s else None})
    return rows


def digest(rows):
    ok = [q for q in rows if q["ok"]]
    f = lambda k: np.array([q[k] for q in ok])  # noqa: E731
    d = np.percentile(f("star"), (16, 50, 84))
    half = float((d[2] - d[0]) / 2)
    li = np.median(np.array([q["light"] for q in ok]), 0)
    en = float(np.mean(f("energy") <= 0))
    r = {"n": len(ok), "large_cores": int(sum(bool(q["large"]) for q in ok)), "median": float(d[1]), "scatter": half, "last": float(np.median(f("star_last"))), "obs": [float(np.median(f("star_obs"))), float(np.std(f("star_obs")))], "no_phonon": float(np.median(f("no_phonon"))), "mass_over_phonon": float(np.median(f("mass_over_phonon"))),
         "core_kpc": np.percentile(f("core_kpc"), (16, 50, 84)).tolist(), "core_covers": float(np.mean(f("core_over_last") >= 1)), "light": li.tolist(), "energy_share": en, "energy_median": float(np.median(f("energy")))}
    r["B1"] = bool(abs(d[1]) <= P["stars"]["median"] and half <= P["stars"]["scatter"] and len(ok) >= 0.9 * len(rows))
    r["B2"] = bool(np.all(np.abs(li) <= P["light"]["dex"]))
    r["B3"] = bool(en >= P["energy_share"])
    return r


def cores():
    S = Sample(galaxies())
    out = {"published": {}, "scan": []}
    mod = Model(PUB["m2_over_alpha"], PUB["a0"] / 1e-10)
    rows = score(S, mod, S.both(mod)[0])
    out["published"] = {**digest(rows), "rows": rows}
    print({k: v for k, v in out["published"].items() if k != "rows"}, flush=True)
    for a0 in np.linspace(P["scan"]["a0"][0], P["scan"]["a0"][1], 8) / 1e-10:
        for q in np.geomspace(*P["scan"]["m2_over_alpha"], 26):
            m = Model(q, a0)
            d = digest(score(S, m, S.both(m)[0]))
            out["scan"].append({"m2_over_alpha": float(q), "a0": float(a0), **d})
        save(out, "coeurs")
        print(f"a0 = {a0:.2f}", [(round(d["m2_over_alpha"], 3), round(d["median"], 3), round(d["scatter"], 3), d["B1"], d["B2"], d["B3"]) for d in out["scan"][-26::3]], flush=True)
    out["counts"] = {k: int(sum(all(d[b] for b in k.split("+")) for d in out["scan"])) for k in ("B1", "B2", "B3", "B1+B2", "B1+B2+B3")}
    save(out, "coeurs")
    print(out["counts"])
    return out


# --- known cases ---------------------------------------------------------------------------------------------------------------------------------------------

def checks():
    r = {}
    h = Halo(K76.halo(PUB["cluster_msun"]), share=1.0)
    s = PUB["sigma_over_m"] / PUB["m_ev"] ** 4
    vc = lambda q: np.sqrt(G * h.mu(q) / q)  # noqa: E731
    rt = {"dispersion": calm_radius(h, s) * 1e3, "circular": calm_radius(h, s, v=vc) * 1e3, "virial": calm_radius(h, s, v=lambda q: np.full_like(q, math.sqrt(G * h.m / h.r200))) * 1e3}
    r["cluster_core_kpc"] = {**rt, "published": PUB["cluster_rt_kpc"], "ok": bool(abs(rt["dispersion"] / PUB["cluster_rt_kpc"] - 1) <= PUB["tolerance"])}
    r["overlap_mass"] = {"ours": m_max(1e-25 / (MSUN_G / MPC_CM**3), 100.0), "gemini": 16.3}
    mod = Model(1e-6, 0.87)
    ab = np.array([0.1, 1.0, 10.0]) * A_SI
    x, _, _ = mod.state(np.full(3, 1e-7), ab)
    r["phonon_limit"] = {"force_over_sqrt": np.sqrt(x).tolist(), "ok": bool(np.allclose(x, 1, atol=0.02))}
    # density against the derivative of the Lagrangian, and hydrostatic balance of a core without baryons
    mod = Model(0.18, 0.87)
    psi = np.array([1e-7, 1e-6, 1e-5])
    tiny = np.full(3, 1e-9)
    f = lambda q: mod.pressure(*mod.state(q, tiny)[:2], tiny)  # noqa: E731
    e = 1e-4
    r["pressure_gives_density"] = {"ratio": ((f(psi * (1 + e)) - f(psi * (1 - e))) / (2 * e * psi) / C**2 / mod.state(psi, tiny)[2]).tolist()}
    r["pressure_gives_density"]["ok"] = bool(np.allclose(r["pressure_gives_density"]["ratio"], 1, atol=0.01))
    # the two galaxies of the article, with ten times their baryons in dark matter
    gal = {q[0]: q for q in galaxies()}
    it = []
    for n, c in PUB["galaxies"].items():
        t = dict(gal[n][2])
        t["gal"] = (t["gal"][0], t["gal"][1] / t["gal"][1][-1] * c["baryons"])
        it.append((n, {"r200": c["r200"], "rs": c["rs"], "m200": 10 * c["baryons"] / FDM}, t))
    S = Sample(it)
    o = [score(S, mod, S.solve(mod, b)) for b in (0, 1)]
    r["published_galaxies"] = {n: {"small_core_kpc": o[0][i]["core_kpc"] if o[0][i]["ok"] else None, "small_core_mass": o[0][i]["core_mass"], "small_k": o[0][i]["k"], "large_core_kpc": o[1][i]["core_kpc"] if o[1][i]["ok"] else None, "large_core_mass": o[1][i]["core_mass"], "published_kpc": c["core"], "published_mass": c["share"]} for i, (n, c) in enumerate(PUB["galaxies"].items())}
    S = Sample(galaxies()[::12])
    o = S.both(mod)[0]
    q = score(S, mod, o)
    r["mass_kept"] = {"worst": max(abs(u["mass_error"]) for u in q if u["ok"]), "solved": [int(sum(u["ok"] for u in q)), len(q)]}
    r["mass_kept"]["ok"] = r["mass_kept"]["worst"] <= 0.01
    big = Model(300.0, 0.87)
    o = S.both(big)[0]
    q = score(S, big, o)
    r["no_core_limit"] = {"core_kpc": float(np.median([u["core_kpc"] for u in q if u["ok"]])) if any(u["ok"] for u in q) else None, "light": np.median([u["light"] for u in q if u["ok"]], 0).tolist() if any(u["ok"] for u in q) else None, "solved": [int(sum(u["ok"] for u in q)), len(q)]}
    r["ok"] = all(v.get("ok", True) for v in r.values())
    save(r, "controles")
    print(json.dumps(r, indent=1, default=float))
    return r


if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "checks"
    {"checks": checks, "calme": calm, "coeurs": cores}[w]()
