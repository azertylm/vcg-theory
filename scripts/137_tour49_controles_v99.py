#!/usr/bin/env python3
"""Note V99, tour 49 : contrôles. Prévus : deux fois plus de cellules, une surdensité sphérique isolée. Le reste est fait après coup.

    python scripts/137_tour49_controles_v99.py          # environ 20 min
Sortie : results/tour49_controles_v99.json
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
RES = lambda n: os.path.join(BASE, "results", f"tour49_{n}_v99.json")  # noqa: E731
_s = importlib.util.spec_from_file_location("t134", os.path.join(BASE, "scripts", "134_tour49_nappes_v99.py"))
S = importlib.util.module_from_spec(_s)
sys.modules["t134"] = S
_s.loader.exec_module(S)
M, SIM = S.M, S.SIM
SOFT = [3.0, 1.5, 0.8, 0.4, 0.2, 0.1, 0.05, 0.025]
_X = np.linspace(0, S.X_MAX, 200001)
_F = S.flux(_X)[0]


def x_of(f):
    """Inverse of the flux x (1 - mu), and the derivative dx/df."""
    x = np.where(f < S.F_MAX, np.interp(f, _F, _X), S.X_MAX + (f - S.F_MAX) / 1e-3)
    return x, 1 / np.maximum(S.flux(x)[1], 1e-3)


class Sphere:
    """Same equation as the sheets, in spherical symmetry: q on the faces, no flux through the outer face."""

    def __init__(self, arg, n, dr):
        x, d, w, z = arg
        self.w, self.meds = w, {q: S.Medium(x, d, q, z) for q in [v for v in SOFT if v > 1.5 * w] + [w]}
        f = np.arange(n + 1) * dr
        self.f, self.dr, self.area, self.vol = f, dr, f[1:-1] ** 2, np.diff(f**3) / 3

    def state(self, med, q, ni, c, acc):
        fl = np.r_[0, self.area * q, 0]
        s, sn = med.at(ni + np.diff(fl) / self.vol / c)
        x, xp = x_of(np.abs(q) / acc)
        gs = np.diff(s) / self.dr
        return np.sign(q) * x * acc - gs, gs, sn, xp

    def newton(self, med, q, ni, c, acc, scale, tol, nit):
        gr, gs, sn, xp = self.state(med, q, ni, c, acc)
        for _ in range(nit):
            err = np.max(np.abs(gr)) / scale
            if err < tol:
                break
            k = sn / self.vol / c
            ab = np.zeros((2, len(q)))
            ab[1] = xp * self.area * self.dr + self.area**2 * (k[:-1] + k[1:])
            ab[0, 1:] = -self.area[1:] * self.area[:-1] * k[1:-1]
            dq = solveh_banded(ab, -gr * self.area * self.dr)
            d0, lo, hi, t = np.sum(gr * self.area * dq), 0.0, 1.0, 1.0
            for _ in range(50):
                new = self.state(med, q + t * dq, ni, c, acc)
                d1 = np.sum(new[0] * self.area * dq)
                if d1 > -0.5 * d0:
                    hi = t
                elif d1 < 0.5 * d0 and t < 1:
                    lo = t
                else:
                    break
                t = 0.5 * (lo + hi)
            q, (gr, gs, sn, xp) = q + t * dq, new
        return q, gs, np.max(np.abs(gr)) / scale

    def solve(self, q, ni, a, scale, tol=1e-3):
        c, acc = 1.5 * M.H0**2 * M.OD * a**2, a * M.A0
        q, gs, err = self.newton(self.meds[self.w], q, ni, c, acc, scale, tol, 25)
        if not err < tol:
            q = np.zeros_like(q)
            for w, med in self.meds.items():
                q, gs, err = self.newton(med, q, ni, c, acc, scale, tol, 200)
        return q, gs, err


def sphere(arg, delta, radius, n=400, rmax=40.0, per=4, steps=1500):
    """Enclosed contrast of the total matter today, mean linear contrast delta exp(-(q/R)^2) inside q."""
    dr = rmax / n
    f = np.arange(n + 1) * dr
    ns = per * n
    e3 = (np.arange(ns + 1) * rmax / ns) ** 3
    q, m = (0.5 * (e3[1:] + e3[:-1])) ** (1 / 3), np.diff(e3)        # shells at the radius that halves their mass: no spurious contrast
    psi = -delta / 3 * np.exp(-((q / radius) ** 2)) * q
    d0, f0 = S.linear_growth(SIM["z_start"])
    a = 1 / (1 + SIM["z_start"])
    x = {k: q + d0 * psi for k in "db"}
    v = {k: a**2 * S.H(a) * f0 * d0 * psi for k in "db"}
    la = np.linspace(math.log(a), 0, steps + 1)
    sp = None if arg is None else Sphere(arg, n, dr)
    fl, worst = np.zeros(n - 1), 0.0

    def enclosed(r):
        i = np.argsort(r)
        c = np.cumsum(m[i])
        return np.interp(f**3, np.r_[0, r[i] ** 3, max(rmax, r.max()) ** 3 * (1 + 1e-9)], np.r_[0, c - 0.5 * m[i], c[-1]])

    def forces(a, fl):
        nonlocal worst
        md, mb = enclosed(x["d"]), enclosed(x["b"])
        md, mb = md * rmax**3 / md[-1], mb * rmax**3 / mb[-1]
        dd = ((M.OD * md + M.OB * mb) / M.OM - f**3) / 3
        g = np.r_[0, 1.5 * M.H0**2 * M.OM / a * dd[1:] / f[1:] ** 2]
        gs = np.zeros(n + 1)
        if sp is not None:
            fl, s1, err = sp.solve(fl, np.diff(md) / np.diff(f**3) / a**3, a, float(np.sqrt(np.mean(g**2))))
            gs[1:-1], worst = s1, max(worst, err)
        at = lambda y, r: np.interp(r, f, y)  # noqa: E731
        return -at(g + gs, x["d"]), -at(g, x["b"]), fl, dd

    fd, fb, fl, dd = forces(a, fl)
    for i in range(steps):
        h = la[i + 1] - la[i]
        a0, am, a1 = math.exp(la[i]), math.exp(la[i] + h / 2), math.exp(la[i + 1])
        dt = h / S.H(am) / am**2
        for k, u in (("d", fd), ("b", fb)):
            v[k] = v[k] + u * h / 2 / S.H(a0)
            x[k] = x[k] + v[k] * dt
            neg = x[k] < 0
            x[k], v[k] = np.abs(x[k]), np.where(neg, -v[k], v[k])
        fd, fb, fl, dd = forces(a1, fl)
        v["d"], v["b"] = v["d"] + fd * h / 2 / S.H(a1), v["b"] + fb * h / 2 / S.H(a1)
    c = 3 * dd[1:] / f[1:] ** 3
    return {"contrast": float(np.interp(radius, f[1:], c)), "contrast_half": float(np.interp(radius / 2, f[1:], c)), "worst": float(worst)}


def check_sphere():
    """Choose a density on several steps, build its source, recover the force ; then the exact collapse of one shell without pressure."""
    arg, n, dr, a = (2.0, 3e-5, 0.01, 2.0), 400, 0.1, 0.6
    sp = Sphere(arg, n, dr)
    med, r = sp.meds[0.01], (np.arange(n) + 0.5) * dr
    s = np.interp(np.exp(1.5 - 1.2 * r / 40 + 0.5 * np.exp(-((r / 8) ** 2))), med.n, med.s)
    s = np.interp(r, r[::20], s[::20])
    s = np.convolve(np.r_[np.full(40, s[0]), s, np.full(40, s[-1])], np.hanning(41) / np.hanning(41).sum(), "same")[40:-40]
    nn, g = np.interp(s, med.s, med.n), np.diff(s) / dr
    q = np.sign(g) * S.flux(np.abs(g) / (a * M.A0))[0] * a * M.A0
    ni = nn - np.diff(np.r_[0, sp.area * q, 0]) / sp.vol / (1.5 * M.H0**2 * M.OD * a**2)
    g2 = sp.solve(np.zeros(n - 1), ni, a, float(np.sqrt(np.mean(g**2))), 1e-8)[1]
    out = {"manufactured_error": float(np.max(np.abs(g2 - g)) / np.sqrt(np.mean(g**2)))}
    y0 = sphere(None, 1e-3, 10.0)["contrast"]
    out["linear"] = y0 / (1e-3 * math.exp(-1))
    out["zero_height"] = sphere((2.0, 0.0, 0.01, 2.0), 1.0, 10.0, steps=400)["contrast"] / sphere(None, 1.0, 10.0, steps=400)["contrast"]
    out["ok"] = bool(out["manufactured_error"] < 1e-3 and abs(out["linear"] - 1) < 0.02 and abs(out["zero_height"] - 1) < 0.01)
    return out


def filter_after():
    """After the fact: for which lengths do the four conditions hold, and where does 40 pc fail ?"""
    s = importlib.util.spec_from_file_location("t135", os.path.join(BASE, "scripts", "135_tour49_filtre_v99.py"))
    f = importlib.util.module_from_spec(s)
    s.loader.exec_module(f)
    q = f.Q
    lo, hi = 1.0, 40.0
    for _ in range(30):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if f.sparc(mid)["max"] < q["sparc_change"] else (lo, mid)
    small = (f.quadrupole(f.PC) / (1.8e-27 / q["q2_margin"])) ** (1 / 3)                # Q2 goes as length^-3
    ch, info = f.sparc(q["length_pc"], points=True)
    bad = ch > q["sparc_change"]
    dv = 0.5 * ch / info[:, 1]                                       # change of the velocity over its error
    a = f.G_EXT / f.A0_B
    par = float(f.psi_of_x(a)[1])
    per = float(f.psi_of_x(a)[0]) / a
    strength, mass = 2 / 3 * per / (1 - per) + par / (3 * (1 - par)), 2 * per                                   # deep in the galactic field ; smoothing length l sqrt(2 (1 - mu))
    x = 20e3 * 1.495978707e11 / f.PC / (lo * math.sqrt(mass))
    return {"max_length_pc": lo, "min_length_pc": small, "q2_at_max": f.quadrupole(lo * f.PC), "points_above": int(bad.sum()), "radius_max_above_kpc": float(info[bad, 0].max()), "radius_median_above_kpc": float(np.median(info[bad, 0])),
            "share_within_1_sigma": float(np.mean(dv[bad] < 1)), "worst_in_sigma": float(dv.max()), "binary_boost_unfiltered": strength, "binary_boost_20kau": strength * (1 - (1 + x) * math.exp(-x)),
            "dwarfs_at_max": [{"r_half_pc": h, "mass": m, "with_filter": f.plummer(h, m, lo)["with_filter"], "without_filter": f.plummer(h, m, lo)["without_filter"]} for h, m in ((20, 1e3), (40, 1e3), (100, 1e5))]}


def round47_again():
    """After the fact: the DBI versions of round 47 with J_Y read where it belongs (free-falling dust, J_Y = -1) instead of the mean cosmic gravity."""
    E = S.E
    g = json.load(open(os.path.join(BASE, "results", "tour47_un_champ_v97.json"), encoding="utf-8"))["grid"]
    c = M.CRIT
    E.set_grid()
    out, n_old, n_t = [], 0, 0
    for q in g:
        n_old += q["pass"]["galaxies"] and q["pass"]["large"]
        if q["drift"] > c["density_drift"]:
            continue
        kf = M.DBI(q["inverse_mu_mpc"], q["s_max"])
        t = [float(v) for v in E.transfer(kf, M.GR["k_per_mpc"], "mond")]
        t2 = dict(zip(map(str, M.GR["k_per_mpc"]), t))
        n_t += t2[str(c["k_large"])] >= c["t_large"]
        if t2[str(c["k_large"])] >= c["t_large"] and q["pass"]["galaxies"]:
            out.append({"inverse_mu_mpc": q["inverse_mu_mpc"], "s_max": q["s_max"], "t_large": t2[str(c["k_large"])], "t_small": t2[str(c["k_small"])], "clusters": q["clusters"]["n_ok"],
                        "galaxies": {str(z): E.galaxies(kf, z) for z in (0.0, 0.5, 1.0)}})
    full = [q for q in out if q["t_small"] >= c["t_small"] and q["clusters"] >= c["clusters_min"]]
    return {"n_grid": len(g), "n_growth": int(n_t), "n_growth_and_galaxies": len(out), "n_growth_and_galaxies_round47": int(n_old), "n_four_criteria": len(full), "rows": out}


def _job(a):
    kind, arg, p = a
    if kind == "sphere":
        return a, sphere(arg, *p)
    o = S.run(None if arg is None else S.Medium(*arg), **p)
    return a, {k: o[k] for k in ("pk", "pk_b", "k", "worst", "bad")}


def main():
    z = json.load(open(RES("nappes"), encoding="utf-8"))
    rows = sorted(z["rows"], key=lambda q: -q["t"])
    key = lambda q: (q["spacing"], q["height"], q["width"], q["z_top"])  # noqa: E731
    best = [key(q) for q in rows[:3]]
    fine = {"seed": 0, "n": 2 * SIM["cells"]}
    half = {"seed": 0, "steps": 2 * SIM["steps"]}
    cases = [(-1.0, 10.0), (0.3, 10.0), (0.6, 10.0), (1.0, 10.0), (1.0, 5.0)]
    jobs = [("sheets", b, p) for p in (fine, half) for b in [None] + best]
    jobs += [("sphere", b, c) for c in cases for b in [None] + [key(q) for q in rows]]
    with Pool(max(1, os.cpu_count() or 2)) as p:
        res = p.map(_job, jobs, chunksize=1)
    out = {"check": check_sphere(), "resolution": [], "sphere": []}
    get = lambda k, b, p: next(o for (kk, bb, pp), o in res if kk == k and bb == b and pp == p)  # noqa: E731
    for b in best:
        r = next(q for q in rows if key(q) == b)
        base = S.ratio([S.run(S.Medium(*b), seed=0)], [S.run(None, seed=0)], SIM["band"])[0]
        out["resolution"].append({"stairs": b, "t_official": r["t"], "seed_0": base, **{n: S.ratio([get("sheets", b, p)], [get("sheets", None, p)], SIM["band"])[0] for n, p in (("twice_the_cells", fine), ("twice_the_steps", half))}})
    for q in rows:
        out["sphere"].append({"stairs": key(q), "t": q["t"], "ratios": [{"delta": c[0], "radius": c[1], "cold": get("sphere", None, c)["contrast"], "cold_half": get("sphere", None, c)["contrast_half"], "ratio": get("sphere", key(q), c)["contrast"] / get("sphere", None, c)["contrast"],
                                                                         "ratio_half": get("sphere", key(q), c)["contrast_half"] / get("sphere", None, c)["contrast_half"],
                                                                         "worst": get("sphere", key(q), c)["worst"]} for c in cases]})
    out["sphere_best"] = [{"delta": c[0], "radius": c[1], **{f"{n}{k}": float(fn([q["ratios"][i]["ratio" + k] for q in out["sphere"]])) for k in ("", "_half") for n, fn in (("best", max), ("median", np.median), ("worst", min))}} for i, c in enumerate(cases)]
    out["filter"], out["round47_again"] = filter_after(), round47_again()
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["checks"]:
        print(json.dumps(M.rnd(check_sphere()), indent=1))
        sys.exit()
    if sys.argv[1:] in (["filtre"], ["tour47"]):
        print(json.dumps(M.rnd(filter_after() if sys.argv[1] == "filtre" else round47_again()), indent=1))
        sys.exit()
    res = M.rnd(main())
    json.dump(res, open(RES("controles_apres_coup"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(res, indent=1, ensure_ascii=False))
