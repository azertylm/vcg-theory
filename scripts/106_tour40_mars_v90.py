#!/usr/bin/env python3
"""Note V90, tour 40, volets C et D : trous noirs du Big Bang dans le Système solaire, vus par la distance Terre-Mars.

    python scripts/106_tour40_mars_v90.py checks      # orbites et réponse linéaire contre une intégration directe
    python scripts/106_tour40_mars_v90.py             # environ 15 min
Sorties : results/tour40_mars_checks_v90.json et results/tour40_mars_v90.json

Orbites de Kepler autour du Soleil. Un trou noir ajoute à chaque planète GM [(R - r)/|R - r|^3 - R/|R|^3] (repère du Soleil). La réponse est
linéaire : delta(t) = Phi(t) int Phi^-1(s) a(s) ds, Phi = dérivées de l'orbite par rapport à ses conditions de départ. Unités : UA et jours.
Ensuite tout est réajusté : 12 conditions de départ, masse du Soleil, et une ceinture d'astéroïdes fictifs de masses connues à 30 pour cent.
"""
import json
import math
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour40_mars_v90.json")
OUT_C = os.path.join(BASE, "results", "tour40_mars_checks_v90.json")
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    Q = yaml.safe_load(fh)["round40"]
S, L, D = Q["mars"], Q["local_halo"], Q["loeb"]
GMS = 0.01720209895**2                                                       # Sun, AU^3 / day^2
AU_M, MSUN_G, YR = 1.495978707e11, 1.98841e33, 365.25
KMS = 86400e3 / AU_M                                                         # km/s -> AU/day
RHO = L["density_gev_cm3"] * 1.78266192e-24 * (AU_M * 100) ** 3              # g / AU^3
# a (AU), e, i, Omega, omega-bar, mean longitude at J2000 (degrees) : standard mean elements
EL = {"earth": (1.00000261, 0.01671123, 0.0, 0.0, 102.93768, 100.46457), "mars": (1.52371034, 0.0933941, 1.84969, 49.55954, -23.94363, -4.55343), "saturn": (9.53667594, 0.05386179, 2.48599, 113.66242, 92.59888, 49.95424)}


def kepler(el, t, gm=GMS):
    a, e, i, O, w, M = el
    i, O, w, M = (math.radians(x) for x in (i, O, w, M))
    n = math.sqrt(gm / a**3)
    m = M - w + n * t
    E = m + e * np.sin(m)
    for _ in range(12):
        E = E - (E - e * np.sin(E) - m) / (1 - e * np.cos(E))
    c, s = np.cos(E), np.sin(E)
    q = math.sqrt(1 - e * e)
    ed = n / (1 - e * c)
    P = np.array([a * (c - e), a * q * s])
    V = np.array([-a * s * ed, a * q * c * ed])
    o = w - O
    R = np.array([[math.cos(O) * math.cos(o) - math.sin(O) * math.sin(o) * math.cos(i), -math.cos(O) * math.sin(o) - math.sin(O) * math.cos(o) * math.cos(i)],
                  [math.sin(O) * math.cos(o) + math.cos(O) * math.sin(o) * math.cos(i), -math.sin(O) * math.sin(o) + math.cos(O) * math.cos(o) * math.cos(i)],
                  [math.sin(o) * math.sin(i), math.cos(o) * math.sin(i)]])
    return (R @ P).T, (R @ V).T


def transition(r, v, h, gm=GMS):
    """Phi(t, 0) on the fine grid by RK4 on the linear equation, orbit taken at half steps by the caller (r has 2 n + 1 points)."""
    n = (len(r) - 1) // 2
    d2 = np.sum(r * r, 1)
    d = np.sqrt(d2)
    U = gm * (3 * r[:, :, None] * r[:, None, :] / d2[:, None, None] - np.eye(3)) / d[:, None, None] ** 3
    F = np.zeros((n + 1, 6, 6))
    F[0] = np.eye(6)

    def g(j, X):
        return np.concatenate([X[3:], U[j] @ X[:3]])
    X = F[0]
    for k in range(n):
        a = g(2 * k, X)
        b = g(2 * k + 1, X + h / 2 * a)
        c = g(2 * k + 1, X + h / 2 * b)
        e = g(2 * k + 2, X + h * c)
        X = X + h / 6 * (a + 2 * b + 2 * c + e)
        F[k + 1] = X
    return F


class Pair:
    """Earth and one planet over T years : linear response of their distance."""

    def __init__(self, planet, years, step=0.25, t0=2.0 * YR):
        self.h, self.n = step, int(round(years * YR / step))
        self.t = t0 + np.arange(self.n + 1) * step
        half = t0 + np.arange(2 * self.n + 1) * step / 2
        self.r, self.F, self.I = [], [], []
        J = np.block([[np.zeros((3, 3)), np.eye(3)], [-np.eye(3), np.zeros((3, 3))]])
        for p in ("earth", planet):
            r, v = kepler(EL[p], half)
            F = transition(r, v, step)
            self.r.append(r[::2])
            self.F.append(F)
            self.I.append(-J @ np.transpose(F, (0, 2, 1)) @ J)               # symplectic inverse
        u = self.r[1] - self.r[0]
        self.u = u / np.linalg.norm(u, axis=1)[:, None]
        self.day = slice(0, None, max(1, int(round(1 / step))))
        self.partials = np.concatenate([np.einsum("ti,tij->tj", self.u, self.F[1][:, :3]), -np.einsum("ti,tij->tj", self.u, self.F[0][:, :3])], 1)[self.day]

    def response(self, acc):
        """Change of distance (AU) at each day for the accelerations acc = (on Earth, on the planet), arrays (n + 1, 3)."""
        out = 0
        for s, F, I, a in zip((-1, 1), self.F, self.I, acc):
            g = np.einsum("tij,tj->ti", I[:, :, 3:], a)
            c = np.zeros_like(g)
            c[1:] = np.cumsum((g[1:] + g[:-1]) * self.h / 2, 0)
            out = out + s * np.einsum("ti,tij,tj->t", self.u, F[:, :3], c)
        return out[self.day]

    def pull(self, R, gm, sel=slice(None)):
        """Heliocentric pull of a body at R(t) on the two planets."""
        d0 = np.sum(R * R, -1, keepdims=True) ** 1.5
        out = []
        for r in self.r:
            x = R - r[sel]
            out.append(gm * (x / np.maximum(np.sum(x * x, -1, keepdims=True), 1e-6) ** 1.5 - R / d0))
        return out

    def sun(self):
        """Partials for a constant change of the Sun's mass, and for a steady loss (per year), relative to its mass."""
        a = [-GMS * r / np.linalg.norm(r, axis=1)[:, None] ** 3 for r in self.r]
        t = ((self.t - self.t[self.n // 2]) / YR)[:, None]
        return self.response(a), self.response([x * t for x in a])

    def belt(self, seed=3):
        """Synthetic main belt : partial of the distance for each asteroid, scaled to its mass."""
        q = S["asteroids"]
        g = np.random.default_rng(seed)
        m = q["largest_msun"] * np.arange(1, q["n"] + 1) ** (-1.0 / q["slope"])
        P = []
        for x in m:
            el = (g.uniform(*q["a_au"]), min(g.rayleigh(q["ecc"] / 1.2533), 0.4), g.rayleigh(q["incl_deg"] / 1.2533), *g.uniform(0, 360, 3))
            P.append(self.response(self.pull(kepler(el, self.t)[0], GMS * x)))
        return np.array(P).T, m


def passages(rng, mass_g, T_days, rmax):
    """Straight lines through a sphere of radius rmax : closest approach b, time, direction, speed (halo seen from the moving Sun)."""
    vc, vs, ve = L["v_circ_km_s"], L["v_sun_km_s"], L["v_escape_km_s"]
    n0 = RHO / mass_g
    pool = rng.normal(0, vc / math.sqrt(2), (60000, 3))
    pool = pool[np.linalg.norm(pool, axis=1) < ve] - np.array([0, vs, 0])
    # galactic to ecliptic axes : only the direction of the Sun's motion matters, taken at ecliptic latitude 60 degrees
    c, s = math.cos(math.radians(60)), math.sin(math.radians(60))
    pool = pool @ np.array([[1, 0, 0], [0, c, s], [0, -s, c]])
    sp = np.linalg.norm(pool, axis=1)
    span = T_days + 2 * rmax / (60 * KMS)
    N = rng.poisson(n0 * math.pi * rmax**2 * sp.mean() * KMS * span)
    k = rng.choice(len(pool), N, p=sp / sp.sum())                            # flux weighting
    v = pool[k] * KMS
    e = v / np.linalg.norm(v, axis=1)[:, None]
    a = np.cross(e, np.array([0.3, 0.4, math.sqrt(0.75)]))
    a /= np.linalg.norm(a, axis=1)[:, None]
    b = np.cross(e, a)
    rr, ph = rmax * np.sqrt(rng.uniform(0, 1, N)), rng.uniform(0, 2 * math.pi, N)
    p = rr[:, None] * (np.cos(ph)[:, None] * a + np.sin(ph)[:, None] * b)
    return p, v, rng.uniform(-(span - T_days) / 2, T_days + (span - T_days) / 2, N)


RMAX = {1e17: 8.0, 1e18: 15.0, 1e19: 30.0, 1e20: 60.0, 1e21: 100.0, 1e22: 150.0}


def signal(pair, rng, mass_g, rmax):
    gm = GMS * mass_g / MSUN_G
    acc = [np.zeros((pair.n + 1, 3)), np.zeros((pair.n + 1, 3))]
    p, v, tc = passages(rng, mass_g, pair.n * pair.h, rmax)
    t = pair.t - pair.t[0]
    for x, w, c in zip(p, v, tc):
        s = np.linalg.norm(w)
        dt = math.sqrt(max(rmax**2 - x @ x, 0)) / s
        i, j = np.searchsorted(t, (c - dt, c + dt))
        if j - i < 2:
            continue
        R = x + w * (t[i:j] - c)[:, None]
        for k, a in enumerate(pair.pull(R, gm, slice(i, j))):
            acc[k][i:j] += a
    return pair.response(acc), len(p)


def design(pair, belt=True):
    """Columns that the ephemeris refits, with priors ; distances in metres."""
    c0, c1 = pair.sun()
    A = np.column_stack([pair.partials, c0]) * AU_M
    A /= np.linalg.norm(A, axis=0)
    U, s, _ = np.linalg.svd(A, full_matrices=False)
    U = U[:, s > 1e-9 * s[0]]
    B, m = (pair.belt() if belt else (np.zeros((len(A), 0)), None))
    return U, B * AU_M * S["asteroids"]["mass_error"], c1 * AU_M


_W = {}


def setup(planet, years, sigma_day):
    p = Pair(planet, years)
    U, B, c1 = design(p)
    clean = lambda y, U=U: y - U @ (U.T @ y)                                 # noqa: E731
    Bc = clean(B)
    # covariance of the refitted residual : white noise + asteroid masses
    K = np.linalg.inv(np.eye(B.shape[1]) + Bc.T @ Bc / sigma_day**2)
    iv = lambda y: y / sigma_day**2 - Bc @ (K @ (Bc.T @ y)) / sigma_day**4   # noqa: E731
    g = clean(c1)
    gi = iv(g)
    return {"pair": p, "clean": clean, "iv": iv, "gdot": gi / (g @ gi), "gdot_err": 1 / math.sqrt(g @ gi), "gdot_white": g / (g @ g), "gdot_white_err": sigma_day / math.sqrt(g @ g), "belt_rms_m": float(np.sqrt(np.mean(np.sum(Bc**2, 1)))), "sigma_day": sigma_day}


def init(cfg):
    for k, a in cfg.items():
        _W[k] = setup(*a)


def one(arg):
    key, mass, seed = arg
    w = _W[key]
    y, n = signal(w["pair"], np.random.default_rng(seed), mass, RMAX[mass])
    y = y * AU_M
    r = w["clean"](y)
    return key, mass, float(np.sqrt(np.mean((y - y.mean()) ** 2)) * 100), float(np.sqrt(np.mean(r**2)) * 100), float(np.abs(r).max() * 100), float(math.sqrt(max(r @ r, 0)) / w["sigma_day"]), float(math.sqrt(max(r @ w["iv"](r), 0))), float(r @ w["gdot"]), n, float(r @ w["gdot_white"])


def checks():
    o = {"script": "scripts/106_tour40_mars_v90.py"}
    p = Pair("mars", 10.0)
    r, v = kepler(EL["mars"], p.t[:2])
    o["mars_distance_range_au"] = [float(np.linalg.norm(p.r[1], axis=1).min()), float(np.linalg.norm(p.r[1], axis=1).max())]
    J = np.block([[np.zeros((3, 3)), np.eye(3)], [-np.eye(3), np.zeros((3, 3))]])
    o["symplectic_error"] = float(np.abs(p.F[1][-1].T @ J @ p.F[1][-1] - J).max())
    # direct integration of Sun-Earth-Mars with one heavy passing body, against the linear response
    gm = GMS * 1e24 / MSUN_G
    x, w, tc = np.array([2.0, 1.5, 1.0]), np.array([-0.07, 0.10, -0.01]), 1200.0
    w = w * 250 * KMS / np.linalg.norm(w)
    x = x - w * (x @ w) / (w @ w)
    t = p.t - p.t[0]
    lin = p.response(p.pull(x + w * (t - tc)[:, None], gm)) * AU_M

    def run(on):
        h, res = 0.25, []
        s = [np.concatenate([kepler(EL[k], p.t[:1])[0][0], kepler(EL[k], p.t[:1])[1][0]]) for k in ("earth", "mars")]
        y = np.array(s)

        def f(tt, y):
            R = x + w * (tt - tc)
            d = np.zeros_like(y)
            d[:, :3] = y[:, 3:]
            q = y[:, :3]
            d[:, 3:] = -GMS * q / np.linalg.norm(q, axis=1)[:, None] ** 3
            if on:
                z = R - q
                d[:, 3:] += gm * (z / np.linalg.norm(z, axis=1)[:, None] ** 3 - R / np.linalg.norm(R) ** 3)
            return d
        for k in range(p.n + 1):
            if k % 4 == 0:
                res.append(np.linalg.norm(y[1, :3] - y[0, :3]))
            a = f(t[k], y)
            b = f(t[k] + h / 2, y + h / 2 * a)
            c = f(t[k] + h / 2, y + h / 2 * b)
            e = f(t[k] + h, y + h * c)
            y = y + h / 6 * (a + 2 * b + 2 * c + e)
        return np.array(res)
    dire = (run(True) - run(False)) * AU_M
    o["linear_against_direct_1e24_g"] = {"rms_direct_m": float(np.sqrt(np.mean(dire**2))), "rms_difference_m": float(np.sqrt(np.mean((dire - lin[: len(dire)]) ** 2)))}
    rng = np.random.default_rng(1)
    n = [len(passages(rng, 1e20, 3652.5, 30.0)[0]) for _ in range(300)]
    o["passages_1e20_30_au_10_years"] = {"mean": float(np.mean(n)), "expected_flux_estimate": RHO / 1e20 * math.pi * 900 * 300 * KMS * (3652.5 + 60 / (60 * KMS))}
    return o


def main(nr=120):
    sd = S["rms_m"] / math.sqrt(S["points"] / (S["span_years"] * YR))        # metres, one day of tracking
    cas = D["cassini_rms_m"] / math.sqrt(D["cassini_points"] / (D["cassini_years"] * YR))
    cfg = {"mars_10": ("mars", 10.0, sd), "mars_20": ("mars", 20.0, sd), "saturn_13": ("saturn", D["cassini_years"], cas)}
    o = {"script": "scripts/106_tour40_mars_v90.py", "noise_one_day_m": {"mars": sd, "saturn": cas}, "draws": nr}
    jobs = [(k, m, 1000 * i + int(math.log10(m))) for k in cfg for m in S["masses_g"] for i in range(nr if m >= 1e19 else nr // 3)]
    with mp.get_context("fork").Pool(2, init, (cfg,)) as p:
        r = p.map(one, sorted(jobs, key=lambda j: j[1]), chunksize=2)
    init(cfg)
    q = lambda x: dict(zip(("p16", "median", "p84", "p95"), np.percentile(x, (16, 50, 84, 95)).tolist()))   # noqa: E731
    for k in cfg:
        o[k] = {"asteroid_mass_noise_rms_m": _W[k]["belt_rms_m"], "sun_mass_loss_error_msun_per_year": _W[k]["gdot_err"], "sun_mass_loss_error_asteroids_known": _W[k]["gdot_white_err"], "masses": {}}
        for m in S["masses_g"]:
            z = np.array([x[2:] for x in r if x[0] == k and x[1] == m])
            o[k]["masses"][f"{m:.0e}"] = {"draws": len(z), "passages": float(z[:, 6].mean()), "raw_rms_cm": q(z[:, 0]), "refitted_rms_cm": q(z[:, 1]), "refitted_peak_cm": q(z[:, 2]), "snr_white_noise_only": q(z[:, 3]), "snr_with_asteroids": q(z[:, 4]), "share_detected": float(np.mean(z[:, 4] >= S["snr_min"])), "share_detected_without_asteroids": float(np.mean(z[:, 3] >= S["snr_min"])), "false_sun_loss_std_msun_per_year": float(max(z[:, 5].std(), z[:, 7].std())), "false_sun_loss_p95_abs": float(np.percentile(np.maximum(abs(z[:, 5]), abs(z[:, 7])), 95))}
    o["detectable_masses"] = [m for m, x in o["mars_20"]["masses"].items() if x["share_detected"] >= 0.5] + [m for m, x in o["mars_10"]["masses"].items() if x["share_detected"] >= 0.5]
    w = max(x["false_sun_loss_std_msun_per_year"] for k in cfg for m, x in o[k]["masses"].items() if float(m) >= 1e19)
    o["loeb"] = {"limit_msun_per_year": D["limit_msun_per_year"], "largest_false_loss_1e19_to_1e22": w, "confirmed": bool(all(any(o[k]["masses"][m]["false_sun_loss_std_msun_per_year"] > D["limit_msun_per_year"] for k in cfg) for m in ("1e+19", "1e+20", "1e+21"))), "his_own_estimate_1e20": 1.9e-13}
    return o


if __name__ == "__main__":
    res, fn = (checks(), OUT_C) if sys.argv[1:] == ["checks"] else (main(), OUT)
    with open(fn, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))
