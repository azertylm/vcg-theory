#!/usr/bin/env python3
"""Note V99, tour 49, contrôle après coup : les deux exemples publiés par Blanchet et Skordis (2024) sans linéariser.

    python scripts/138_tour49_exemples_publies_v99.py          # environ 15 min
Sortie : results/tour49_exemples_publies_v99.json

L'équation 4.31 de leur article ne vaut qu'à l'ordre linéaire autour d'un Univers uniforme, à grande échelle. Au tour 47, je l'avais poussée jusqu'à
aujourd'hui à k = 0,2 par Mpc. Ici : (1) la même équation à grande échelle, où elle est valable ; (2) la simulation à nappes du script 134, avec J complet.
"""
import importlib.util
import json
import math
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.linalg import solveh_banded

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour49_exemples_publies_v99.json")
_s = importlib.util.spec_from_file_location("t137", os.path.join(BASE, "scripts", "137_tour49_controles_v99.py"))
C = importlib.util.module_from_spec(_s)
sys.modules["t137"] = C
_s.loader.exec_module(C)
S, M, SIM = C.S, C.M, C.SIM
E = S.E
STAIRS_SOLVER = S.solve_s
K_LINEAR = [0.01, 0.02, 0.05, 0.1, 0.2]
CASES = {"published_22.3_1": (22.3, 1.0), "published_0.223_30": (0.223, 30**-0.5), "round47_best": (30.0, 1.77828e-05)}


class Smooth:
    """S as a function of the dust density for a smooth K ; linear to zero below 1 % of the mean density."""

    def __init__(self, a):
        kf = M.DBI(*a)
        self.y = np.linspace(math.log(1e-2), math.log(1e9), 400001)
        n = np.exp(self.y)
        self.n, self.s = n, np.asarray(kf.s(M.I0 * n)) * M.CL**2
        self.sn, self.it = np.gradient(self.s, n), 0

    def at(self, n):
        m = np.clip(n, self.n[0], self.n[-1])
        i = np.clip(((np.log(m) - self.y[0]) / (self.y[1] - self.y[0])).astype(int), 0, len(self.n) - 2)
        t = (m - self.n[i]) / (self.n[i + 1] - self.n[i])
        sl = (self.s[i + 1] - self.s[i]) / (self.n[i + 1] - self.n[i])
        s, low = self.s[i] + t * (self.s[i + 1] - self.s[i]), n < self.n[0]
        k0 = self.s[0] / self.n[0]
        neg = np.minimum(n, 0)
        return np.where(low, k0 * n + 1e8 * neg, s), np.where(low, k0 + 1e8 * (n < 0), sl)


def solve_smooth(med, q, ni, a, dx, scale, tol=1e-3):
    """Periodic Newton for the flux q ; same equation and same return values as the C solver."""
    c, acc = 1.5 * M.H0**2 * M.OD * a**2, a * M.A0

    def state(q):
        n = ni + (q - np.roll(q, 1)) / dx / c
        s, sn = med.at(n)
        x, xp = C.x_of(np.abs(q) / acc)
        gs = (np.roll(s, -1) - s) / dx
        return np.sign(q) * x * acc - gs, gs, n, sn, xp

    st, cc = state(q), 1 / (c * dx * dx)
    for _ in range(200):
        if np.max(np.abs(st[0])) / scale < tol:
            break
        med.it += 1
        sn = st[3]
        di, off = st[4] + (sn + np.roll(sn, -1)) * cc, -sn * cc                                    # off[i] couples q[i - 1] and q[i]
        ga, al = -di[0], off[0]
        d2 = di.copy()
        d2[0] -= ga
        d2[-1] -= al * al / ga
        ab = np.array([np.r_[0, off[1:]], d2])
        u = np.zeros((len(q), 2))
        u[:, 0], u[0, 1], u[-1, 1] = -st[0], ga, al
        w = solveh_banded(ab, u)
        dq = w[:, 0] - w[:, 1] * (w[0, 0] + al / ga * w[-1, 0]) / (1 + w[0, 1] + al / ga * w[-1, 1])
        d0, lo, hi, t = np.sum(st[0] * dq), 0.0, 1.0, 1.0
        for _ in range(50):
            new = state(q + t * dq)
            d1 = np.sum(new[0] * dq)
            if d1 > -0.5 * d0:
                hi = t
            elif d1 < 0.5 * d0 and t < 1:
                lo = t
            else:
                break
            t = 0.5 * (lo + hi)
        q, st = q + t * dq, new
    return q, st[1], st[2], float(np.max(np.abs(st[0])) / scale)


S.solve_s = lambda med, *a, **k: (solve_smooth if isinstance(med, Smooth) else STAIRS_SOLVER)(med, *a, **k)


def since_start(a, ks):
    """Equation 4.31 (J_Y = -1) from the start of the simulation only, cold initial conditions as in the sheets."""
    E.set_grid()
    kf = M.DBI(*a)
    _, f0 = S.linear_growth(SIM["z_start"])
    i0 = int(np.searchsorted(M.LNA, -math.log(1 + SIM["z_start"])))
    i0 += i0 % 2
    e2 = M.OM / M.AA**3 + M.OR / M.AA**4 + M.OL
    dh = np.gradient(0.5 * np.log(e2), M.LNA)
    od, ob = 1.5 * M.OD / M.AA**3 / e2, 1.5 * M.OB / M.AA**3 / e2
    out = []
    for k in ks:
        r, end = M.pressure_ratio(kf, k, np.ones(len(M.AA))), []
        for p in (r, 0 * r):
            y = np.array([1.0, f0, 1.0, f0])

            def rhs(i, y):
                return np.array([y[1], -(2 + dh[i]) * y[1] + od[i] * y[0] * (1 - p[i]) + ob[i] * y[2], y[3], -(2 + dh[i]) * y[3] + od[i] * y[0] + ob[i] * y[2]])
            for i in range(i0, len(M.LNA) - 2, 2):
                h = M.LNA[i + 2] - M.LNA[i]                          # the grid is finer at late times
                k1 = rhs(i, y)
                k2 = rhs(i + 1, y + h / 2 * k1)
                k3 = rhs(i + 1, y + h / 2 * k2)
                y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + rhs(i + 2, y + h * k3))
            end.append((M.OD * y[0] + M.OB * y[2]) / M.OM)
        out.append(end[0] / end[1])
    return out


def pressure_peak(a):
    """Largest w = P / rho of the dust and its epoch: the sheets assume w << 1."""
    E.set_grid()
    kf = M.DBI(*a)
    f = M.I0 / M.AA**3
    w = kf.k_of_f(f) / ((1 + kf.s(f)) * f - kf.k_of_f(f))
    i = int(np.argmax(w))
    return {"w_max": float(w[i]), "z": float(1 / M.AA[i] - 1), "w_after_z49": float(np.max(w[M.AA >= 1 / (1 + SIM["z_start"])]))}


def linear(a, regime="mond"):
    E.set_grid()
    return dict(zip(map(str, K_LINEAR), map(float, E.transfer(M.DBI(*a), K_LINEAR, regime))))


def checks():
    """The smooth solver on a staircase-free table, against the C solver, then tiny waves against equation 4.31."""
    r, box, n = {}, 200.0, 512
    for name, a in CASES.items():
        k = 2 * math.pi / box * 6
        c = S.run(Smooth(a), single=(k, 1e-4), box=box, n=n, steps=2000)
        z = S.run(None, single=(k, 1e-4), box=box, n=n, steps=2000)
        i = int(np.argmax(z["pk"]))
        r[name] = {"k": k, "sheets": math.sqrt(c["pk"][i] / z["pk"][i]), "equation_4_31": since_start(a, [k])[0], "worst": c["worst"], **pressure_peak(a)}
    r["ok"] = bool(all(abs(q["sheets"] / q["equation_4_31"] - 1) < 0.01 for q in r.values() if q["w_after_z49"] < 1e-3))
    return r


def _job(a):
    name, seed = a
    o = S.run(None if name is None else Smooth(CASES[name]), seed=seed)
    return name, seed, {k: o[k] for k in ("pk", "pk_b", "k", "worst", "bad")}


def main():
    out = {"checks": checks()}
    if not out["checks"]["ok"]:
        print(json.dumps(M.rnd(out), indent=1))
        sys.exit("contrôles en échec")
    seeds = range(SIM["seeds"])
    with Pool(max(1, os.cpu_count() or 2)) as p:
        res = p.map(_job, [(n, s) for n in [None] + list(CASES) for s in seeds], chunksize=1)
    ref = [o for n, _, o in res if n is None]
    out["cases"] = {}
    for name, a in CASES.items():
        v = [o for n, _, o in res if n == name]
        out["cases"][name] = {"inverse_mu_mpc": a[0], "s_max": a[1], "equation_4_31": linear(a), "equation_4_31_newton": linear(a, "newton"),
                              "equation_4_31_since_z49": dict(zip(("0.05", "0.2", "1.0"), since_start(a, [0.05, 0.2, 1.0]))),
                              "sheets": {k: S.ratio(v, ref, SIM[b])[0] for k, b in (("0.03-0.07", "band_large"), ("0.15-0.25", "band"), ("0.8-1.2", "band_small"))},
                              "sheets_err": S.ratio(v, ref, SIM["band"])[1], "baryons": S.ratio(v, ref, SIM["band"], "pk_b")[0], "worst": max(o["worst"] for o in v)}
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["checks"]:
        print(json.dumps(M.rnd(checks()), indent=1))
        sys.exit()
    res = M.rnd(main())
    json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(res, indent=1, ensure_ascii=False))
