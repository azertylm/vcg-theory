#!/usr/bin/env python3
"""Note V97, tour 47 : la VCG à un seul champ (équation de Blanchet et Skordis 2024) face aux galaxies, aux amas et à la croissance des structures.

    python scripts/129_tour47_un_champ_v97.py checks    # cas connus, sans galaxie ni amas
    python scripts/129_tour47_un_champ_v97.py           # environ 5 min
Sorties : results/tour47_controles_v97.json et results/tour47_un_champ_v97.json

Unités : Mpc, km/s, Msun. s = Q - 1 ; f(s) = dK/dQ (1/Mpc^2). Dans l'Univers f = I0 / a^3 ; au repos s = q - Phi / c^2 et rho = c^2 f / (8 pi G).
Atmosphère au repos : intégrée du centre vers l'extérieur ; sa masse est la plus grande qui se raccorde à la densité cosmique avant R_out et ne dépasse
pas la réserve de poussière du halo. Si elle bute sur s_max avant, la poussière ne tient pas au repos : elle s'effondre (« wall »).
"""
import functools
import importlib.util
import json
import math
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour47_un_champ_v97.json")
OUT_C = os.path.join(BASE, "results", "tour47_controles_v97.json")
LIT = yaml.safe_load(open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8"))
CONST = yaml.safe_load(open(os.path.join(BASE, "constants.yaml"), encoding="utf-8"))
P, CRIT, GR = LIT["round47"], LIT["round47"]["criteria"], LIT["round47"]["growth"]
G, CL, MPC_M = 4.30091727e-9, 299792.458, 3.0856775814913673e22
H0 = CONST["v40_2"]["h0_km_s_mpc"]
OD, OL = LIT["round37"]["omega_dm"], LIT["round37"]["omega_lambda"]
OR = LIT["round37"]["radiation_h2"] / (H0 / 100) ** 2
OB = 1 - OD - OL - OR
OM = OB + OD
I0 = 3 * OD * (H0 / CL) ** 2                                         # 1/Mpc^2
RHO_D = CL**2 * I0 / (8 * math.pi * G)                               # Msun/Mpc^3, mean dust density today
A0_SI = CONST["fundamental_constants"]["a0_2d_si"]
A0 = A0_SI * MPC_M / 1e6                                             # (km/s)^2 / Mpc


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


# --- law of gravity ----------------------------------------------------------------------------------------------------------------------------

def mu2d(x):
    u = np.sqrt(2 * np.asarray(x, float))
    return np.where(u < 1e-3, u**2 / 2 - u**3 / 3, 1 - (1 + u) * np.exp(-u))


_X = np.geomspace(1e-7, 1e6, 6001)
_LY, _LV = np.log(_X * mu2d(_X)), -np.log(mu2d(_X))


def nu(y):
    """g = nu(gN / a0) gN."""
    ly = np.log(np.maximum(y, 1e-300))
    return np.exp(np.where(ly < _LY[0], _LV[0] - 0.5 * (ly - _LY[0]), np.interp(ly, _LY, _LV)))


# --- functions K(Q) ----------------------------------------------------------------------------------------------------------------------------

class DBI:
    """K = 2 mu^2 s_max^2 [1 - sqrt(1 - s^2 / s_max^2)] ; lambda_D = 1 / s_max^2."""

    def __init__(self, inv_mu, s_max):
        self.m2, self.wall = 1 / inv_mu**2, s_max
        self.s0 = float(self.s(I0))

    def f(self, s):
        x = np.clip(s / self.wall, -1, 1 - 1e-15)
        return 2 * self.m2 * s / np.sqrt((1 - x) * (1 + x))

    def s(self, f):
        return f / np.sqrt(4 * self.m2**2 + (f / self.wall) ** 2)

    def fp_of_f(self, f):
        return 2 * self.m2 * (1 + (f / (2 * self.m2 * self.wall)) ** 2) ** 1.5

    def k_of_f(self, f):
        x2 = (f / (2 * self.m2 * self.wall)) ** 2
        return 2 * self.m2 * self.wall**2 * (1 - 1 / np.sqrt(1 + x2)) if np.ndim(f) else float(2 * self.m2 * self.wall**2 * (1 - 1 / math.sqrt(1 + x2)))


class Table:
    """Any increasing f(s), given as s(f) on a grid ; f from I0 / 100 to I0 a^-3 at a = 1e-5."""

    def __init__(self, s_of_f, wall=np.inf, n=12001):
        self.lf = np.linspace(math.log(I0 / 100), math.log(I0 * 1e15), n)
        f = np.exp(self.lf)
        self.sv = np.asarray(s_of_f(f), float)
        self.sv = np.maximum.accumulate(self.sv + 1e-18 * np.arange(n))
        self.lfp = np.log(np.gradient(f, self.sv))
        self.kv = np.r_[0, np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(self.sv))]
        self.wall = min(wall, float(self.sv[-1]))
        self.s0 = float(self.s(I0))

    def f(self, s):
        return np.exp(np.interp(s, self.sv, self.lf))

    def s(self, f):
        return np.interp(np.log(f), self.lf, self.sv)

    def fp_of_f(self, f):
        return np.exp(np.interp(np.log(f), self.lf, self.lfp))

    def k_of_f(self, f):
        return np.interp(np.log(f), self.lf, self.kv)


def power(n, d0):
    """rho / mean = (1 + d / d0)^n."""
    return Table(lambda f: d0 * (np.maximum(f / I0, 1e-2) ** (1 / n) - 1))


def step(ratio, depth, sharp=40.0):
    """Stiff dust, except a plateau of density ratio x mean over a range `depth` of potential depth."""
    return Table(lambda f: 1e-9 * (f / I0) ** (1 / 3) + depth / (1 + (ratio * I0 / f) ** sharp))


# --- growth of structure --------------------------------------------------------------------------------------------------------------------------

@functools.lru_cache(None)
def displacement():
    """rms displacement (Mpc) of linear theory today, BBKS spectrum normalised to sigma8."""
    h = H0 / 100
    k = np.geomspace(1e-4, 50, 4000)                                 # h/Mpc
    q = k / (OM * h * math.exp(-OB * (1 + math.sqrt(2 * h) / OM)))
    t = np.log(1 + 2.34 * q) / (2.34 * q) * (1 + 3.89 * q + (16.1 * q) ** 2 + (5.46 * q) ** 3 + (6.71 * q) ** 4) ** -0.25
    pk = k ** GR["n_s"] * t**2
    x = 8 * k
    w = 3 * (np.sin(x) - x * np.cos(x)) / x**3
    s8 = np.trapezoid(k**2 * pk * w**2, k) / (2 * math.pi**2)
    return math.sqrt(np.trapezoid(pk, k) / (2 * math.pi**2) * GR["sigma8"] ** 2 / s8) / h


def g_rms(a, d):
    """rms cosmic acceleration (m/s^2) at scale factor a ; d = growth factor normalised to 1 today."""
    return 1.5 * (H0 * 1e3 / MPC_M) ** 2 * OM * d / a**2 * displacement() * MPC_M


N_A = 1600
LNA = np.linspace(math.log(GR["a_start"]), 0, 2 * N_A + 1)           # half steps for RK4
AA = np.exp(LNA)


def background(kf):
    f = I0 / AA**3
    if kf is None:
        rd = f
    else:
        s, k = kf.s(f), kf.k_of_f(f)
        rd = (1 + s) * f - k
    e2 = OR / AA**4 + OB / AA**3 + OL + rd * CL**2 / (3 * H0**2)
    return f, rd, e2, np.gradient(0.5 * np.log(e2), LNA)


def pressure_ratio(kf, k, jy):
    """Pressure over self-gravity of the dust, from eq. 4.31 of Blanchet and Skordis ; jy = |J_Y|, 1 in their linear regime."""
    f = I0 / AA**3
    s, fp = kf.s(f), kf.fp_of_f(f)
    q, rd = 1 + s, (1 + s) * f - kf.k_of_f(f)
    cad2 = f / (q * fp)
    cs2 = cad2 / (1 + jy * cad2 * 2 * k**2 / (AA**2 * q * f))
    return cs2 * k**2 / AA**2 / (rd / 2)


def grow(kf, ks, regime="cosmic", ob=None):
    """Matter contrast today for each k. regime: 'cosmic' (J_Y follows the mean acceleration), 'mond' (J_Y = -1), 'newton' (J_Y = 0)."""
    f, rd, e2, dlnh = background(kf)
    od, obb = rd * CL**2 / (3 * H0**2) / e2, (OB if ob is None else ob) / AA**3 / e2
    ks = np.atleast_1d(np.asarray(ks, float))
    if kf is None:
        r = np.zeros((len(ks), len(AA)))
    else:
        jy = {"mond": np.ones(len(AA)), "newton": np.zeros(len(AA))}.get(regime)
        if jy is None:
            jy = 1 - mu2d(g_rms(AA, cdm_growth()) / A0_SI)
        r = np.minimum(np.array([pressure_ratio(kf, k, jy) for k in ks]), 1e4)
    free = (AA >= GR["a_drag"]).astype(float)

    def rhs(i, y):
        dd, vd, db, vb = y
        src_b = obb[i] * db
        fr = 2 + dlnh[i]
        return np.array([vd, -fr * vd + 1.5 * (od[i] * dd * (1 - r[:, i]) + src_b), vb * free[i], (-fr * vb + 1.5 * (od[i] * dd + src_b)) * free[i]])

    y = np.zeros((4, len(ks)))
    y[0], y[1] = 1.0, 0.3
    h = LNA[2] - LNA[0]
    keep = []
    for n in range(N_A):
        i = 2 * n
        k1 = rhs(i, y)
        k2 = rhs(i + 1, y + h / 2 * k1)
        k3 = rhs(i + 1, y + h / 2 * k2)
        k4 = rhs(i + 2, y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        keep.append((OD * y[0] + (OB if ob is None else ob) * y[2]) / OM)
    return np.array(keep)                                            # (time, k)


@functools.lru_cache(None)
def cdm_growth():
    d = grow(None, [1.0])[:, 0]
    return np.interp(LNA, LNA[2::2], d / d[-1])


def transfer(kf, ks, regime="cosmic"):
    return np.abs(grow(kf, ks, regime)[-1]) / grow(None, [1.0])[-1, 0]


def drift(kf):
    """Largest departure of the dust density from a^-3 since a_background."""
    f, rd, _, _ = background(kf)
    m = AA >= GR["a_background"]
    x = rd * AA**3
    return float(np.max(np.abs(x[m] / x[-1] - 1)))


# --- atmosphere at rest ----------------------------------------------------------------------------------------------------------------------------

def atmosphere(kf, r, gb, supply, gext, s_c, newton=False):
    """Outward integration for a set of objects. r, gb: (n_obj, n_r), Mpc and (km/s)^2/Mpc. Returns dust mass and depth profiles, and whether the edge is reached."""
    n, nr = r.shape
    s, m = np.array(s_c, float), np.zeros(n)
    ms, ss = np.zeros((n, nr)), np.zeros((n, nr))
    alive = np.ones(n, bool)
    c0 = CL**2 / (8 * math.pi * G)
    gne = gext * mu2d(gext / A0) if gext > 0 else 0.0

    def field(ri, gbi, mi):
        gn = gbi + G * mi / ri**2
        return gn if newton else gn * nu(np.sqrt(gn**2 + gne**2) / A0)

    def rho(si, live):
        return np.where(live, c0 * np.maximum(kf.f(np.minimum(si, kf.wall * (1 - 1e-12))) - I0, 0), 0)

    ss[:, 0] = s
    m = 4 / 3 * math.pi * r[:, 0] ** 3 * rho(s, alive)
    ms[:, 0] = m
    for j in range(nr - 1):
        dr = r[:, j + 1] - r[:, j]
        g1 = field(r[:, j], gb[:, j], m)
        rm = np.sqrt(r[:, j] * r[:, j + 1])
        gbm = np.sqrt(gb[:, j] * gb[:, j + 1])
        sm = s - g1 / CL**2 * (rm - r[:, j])
        mm = m + 4 / 3 * math.pi * (rm**3 - r[:, j] ** 3) * rho(0.5 * (s + sm), alive)
        g2 = field(rm, gbm, mm)
        sn = s - g2 / CL**2 * dr
        m = m + 4 / 3 * math.pi * (r[:, j + 1] ** 3 - r[:, j] ** 3) * rho(sm, alive)
        s = sn
        alive &= s > kf.s0
        ms[:, j + 1], ss[:, j + 1] = m, s
    return ms, ss, ~alive


def settle(kf, r, gb, supply, gext, newton=False, n_bis=44):
    """Largest atmosphere that joins the cosmic density before the outer radius and does not exceed the supply."""
    n = len(r)
    lo = np.full(n, kf.s0)
    hi = np.full(n, min(kf.wall, kf.s0 + 1e-2))
    top = hi.copy()
    for _ in range(n_bis):
        mid = np.where(lo - kf.s0 > 0, np.sqrt((lo - kf.s0) * (hi - kf.s0)), (hi - kf.s0) * 1e-6) + kf.s0
        ms, _, edge = atmosphere(kf, r, gb, supply, gext, mid, newton)
        ok = edge & (ms[:, -1] <= supply)
        lo, hi = np.where(ok, mid, lo), np.where(ok, hi, mid)
    ms, ss, edge = atmosphere(kf, r, gb, supply, gext, lo, newton)
    return {"m": ms, "s": ss, "wall": (top - lo) < 1e-6 * (top - kf.s0), "s_c": lo, "full": ms[:, -1] > 0.98 * supply}


# --- objects ---------------------------------------------------------------------------------------------------------------------------------------------

N_R = 360


@functools.lru_cache(None)
def objects():
    """SPARC galaxies and X-COP clusters of round 27, on their own radial grids (Mpc)."""
    t = _load("t76_v97", "76_tour27_energie_bulle_v44.py")
    out = {}
    for name, objs in (("galaxies", t.sparc()), ("clusters", t.clusters())):
        r, gb, sup, rt, extra = [], [], [], [], []
        for o in objs:
            rout = P["outer_radius_r200"] * o["halo"]["r200"]
            x = np.geomspace(0.05 if name == "galaxies" else 1.0, rout, N_R)
            g = np.exp(np.interp(np.log(x), np.log(t.RR), np.log(np.maximum(o["g"], 1e-30))))
            r.append(x / 1e3)
            gb.append(g * 1e3)
            sup.append(o["halo"]["m200"] * OD / OM)
            rt.append(o["rtest"] / 1e3)
            extra.append(o)
        out[name] = {"r": np.array(r), "gb": np.array(gb), "supply": np.array(sup), "rtest": np.array(rt), "obj": extra}
    c = out["clusters"]
    need, rad = [], []
    for o, rr, gg in zip(c["obj"], c["r"], c["gb"]):
        h, r5 = o["halo"], o["rsoft"] / 1e3
        row = []
        for x in (0.2, 1.0):
            q = x * r5
            mt = h["m200"] * t.mnfw(q * 1e3 / h["rs"]) / t.mnfw(h["c"])
            go = G * mt / q**2
            row.append(go * mu2d(go / A0) * q**2 / G - np.interp(q, rr, gg) * q**2 / G)
        need.append(row)
        rad.append(r5)
    c["need"], c["r500"] = np.array(need), np.array(rad)
    return out


def at(r, y, x):
    return np.array([np.interp(q, a, b) for q, a, b in zip(x, r, y)])


def galaxies(kf, gext=None):
    o = objects()["galaxies"]
    ge = (P["external_field"]["value"] if gext is None else gext) * P["external_field"]["unit_si"] * MPC_M / 1e6
    z = settle(kf, o["r"], o["gb"], o["supply"], ge)
    gb, md = at(o["r"], o["gb"], o["rtest"]), at(o["r"], z["m"], o["rtest"])
    gn = gb + G * md / o["rtest"] ** 2
    eff = gn * nu(gn / A0) / (gb * nu(gb / A0)) - 1
    ok = (eff <= CRIT["galaxy_effect"]) & ~z["wall"]
    return {"share_ok": float(ok.mean()), "median_effect": float(np.median(eff)), "p90_effect": float(np.quantile(eff, 0.9)), "collapsed": float(z["wall"].mean()),
            "full": float(z["full"].mean()), "median_mass_over_supply": float(np.median(z["m"][:, -1] / o["supply"]))}


def clusters(kf, gext=None):
    o = objects()["clusters"]
    ge = (P["external_field"]["value"] if gext is None else gext) * P["external_field"]["unit_si"] * MPC_M / 1e6
    z = settle(kf, o["r"], o["gb"], o["supply"], ge)
    q = np.array([at(o["r"], z["m"], x * o["r500"]) for x in (0.2, 1.0)]).T / o["need"]
    lo, hi = CRIT["cluster_range"]
    ok = (q[:, 1] >= lo) & (q[:, 1] <= hi) & ~z["wall"]
    return {"n_ok": int(ok.sum()), "median_r500": float(np.median(q[:, 1])), "median_02r500": float(np.median(q[:, 0])), "collapsed": int(z["wall"].sum()), "full": int(z["full"].sum())}


def score(kf, controls=False):
    t = transfer(kf, GR["k_per_mpc"])
    o = {"t": dict(zip(map(str, GR["k_per_mpc"]), map(float, t))), "drift": drift(kf), "galaxies": galaxies(kf), "clusters": clusters(kf)}
    if controls:
        for reg in ("mond", "newton"):
            o["t_" + reg] = dict(zip(map(str, GR["k_per_mpc"]), map(float, transfer(kf, GR["k_per_mpc"], reg))))
    o["pass"] = {"galaxies": o["galaxies"]["share_ok"] >= CRIT["galaxy_share"],
                 "large": o["t"][str(CRIT["k_large"])] >= CRIT["t_large"] and o["drift"] <= CRIT["density_drift"],
                 "small": o["t"][str(CRIT["k_small"])] >= CRIT["t_small"], "clusters": o["clusters"]["n_ok"] >= CRIT["clusters_min"]}
    return o


# --- runs ----------------------------------------------------------------------------------------------------------------------------------------------------

def checks():
    pub, r = P["published"], {}
    r["i0_per_mpc2"], r["dust_density_msun_mpc3"] = I0, RHO_D
    r["w0"] = {str(x): I0 * (x / 1e3) ** 2 / 4 for x in pub["inverse_mu_kpc"]}
    # eq. 4.31 against k^2 / (a^2 mu_eff^2 + k^2), quadratic K at small s
    kf = DBI(1.0, 1.0)
    i = np.searchsorted(AA, 0.5)
    r["pressure_ratio_formula"] = float(pressure_ratio(kf, 3.0, np.ones(len(AA)))[i] / (9.0 / (AA[i] ** 2 + 9.0)))
    # quadratic K, Newtonian gravity, no baryons: n = 1 polytrope, radius pi / mu, mass 4 pi^2 rho_c / mu^3
    kf = DBI(0.5, 1.0)
    rr = np.geomspace(1e-4, 3.0, 1500)[None, :]
    ms, ss, edge = atmosphere(kf, rr, np.full_like(rr, 1e-12), np.array([1e30]), 0.0, np.array([kf.s0 + 1e-5]), newton=True)
    e = np.argmax(ss[0] < kf.s0)
    rhoc = CL**2 * 2 * kf.m2 * 1e-5 / (8 * math.pi * G)
    r["polytrope_radius"] = float(rr[0, e] / (math.pi * 0.5))
    r["polytrope_mass"] = float(ms[0, -1] / (4 * math.pi**2 * rhoc * 0.5**3))
    # growth: matter era index with a constant share of pressure
    t = Table(lambda f: 1e-12 * (f / I0) ** (1 / 3))
    r["cdm_limit"] = float(transfer(t, [1.0])[0])
    d = grow(None, [1.0])[:, 0]
    a = AA[2::2]
    m = (a > 0.05) & (a < 0.15)
    r["cdm_index_matter_era"] = float(np.polyfit(np.log(a[m]), np.log(d[m]), 1)[0])
    x = transfer(power(3, 1.5 * 0.1 * I0 / 1.0), [1.0], "newton")[0]                                                      # pressure / gravity = 0.1 at every epoch for k = 1
    r["power3_constant_ratio"] = [float(v) for v in pressure_ratio(power(3, 1.5 * 0.1 * I0 / 1.0), 1.0, np.zeros(len(AA)))[[1200, 2000, 2800]]]
    r["power3_transfer"] = float(x)
    r["displacement_mpc"] = displacement()
    r["g_rms_over_a0"] = {str(z): float(g_rms(1 / (1 + z), np.interp(-math.log(1 + z), LNA, cdm_growth())) / A0_SI) for z in (0, 10, 100, 1000)}
    kf = DBI(0.2, 1e-5)
    s = np.array([1e-7, 5e-6, 9.9e-6])
    r["dbi_inverse"] = float(np.max(np.abs(kf.s(kf.f(s)) / s - 1)))
    ok = (abs(r["w0"]["0.22"] / pub["w0"][0] - 1) < 0.1 and abs(r["w0"]["100.0"] / pub["w0"][1] - 1) < 0.1 and abs(r["pressure_ratio_formula"] - 1) < 1e-3
          and abs(r["polytrope_radius"] - 1) < 0.01 and abs(r["polytrope_mass"] - 1) < 0.02 and abs(r["cdm_limit"] - 1) < 1e-3 and abs(r["cdm_index_matter_era"] - 0.99) < 0.03
          and all(abs(v - 0.1) < 0.005 for v in r["power3_constant_ratio"]) and r["dbi_inverse"] < 1e-6)
    r["ok"] = bool(ok)
    return r


def _job(a):
    return a, score(DBI(*a))


def main():
    g = P["grid"]
    xs = np.geomspace(*g["inverse_mu_mpc"][:2], g["inverse_mu_mpc"][2])
    ys = np.geomspace(*g["s_max"][:2], g["s_max"][2])
    objects(), cdm_growth(), displacement()
    with Pool(max(1, (os.cpu_count() or 2))) as p:
        res = p.map(_job, [(float(x), float(y)) for x in xs for y in ys], chunksize=4)
    grid = [{"inverse_mu_mpc": a[0], "s_max": a[1], **v} for a, v in res]
    both = [q for q in grid if q["pass"]["galaxies"] and q["pass"]["large"]]
    full = {(i, j) for i, x in enumerate(xs) for j, y in enumerate(ys) if all(grid[i * len(ys) + j]["pass"].values())}
    # largest set of neighbouring points that pass the four criteria
    best_set, todo = 0, set(full)
    while todo:
        st, n = [todo.pop()], 0
        while st:
            i, j = st.pop()
            n += 1
            for q in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if q in todo:
                    todo.remove(q)
                    st.append(q)
        best_set = max(best_set, n)
    verdict = "large" if best_set >= CRIT["large_window_points"] else "narrow" if both else "none"
    gal = [q for q in grid if q["pass"]["galaxies"]]
    best = max(gal, key=lambda q: q["t"][str(CRIT["k_large"])]) if gal else None
    out = {"n_grid": len(grid), "verdict": verdict, "odds": P["odds"][verdict], "n_galaxies_ok": len(gal), "n_large_ok": sum(q["pass"]["large"] for q in grid), "n_small_ok": sum(q["pass"]["small"] for q in grid),
           "n_clusters_ok": sum(q["pass"]["clusters"] for q in grid), "n_both": len(both), "n_galaxies_small": sum(q["pass"]["galaxies"] and q["pass"]["small"] for q in grid),
           "n_galaxies_clusters": sum(q["pass"]["galaxies"] and q["pass"]["clusters"] for q in grid), "largest_full_set": best_set, "best": best,
           "best_controls": score(DBI(best["inverse_mu_mpc"], best["s_max"]), True) if best else None}
    out["published_examples"] = []
    for inv, lam in P["published"]["examples"]:
        out["published_examples"].append({"inverse_mu_mpc": inv, "lambda": lam, **score(DBI(inv, lam**-0.5), True)})
    # numbers of Gemini: 1/mu = 1 Mpc, point mass with a flat velocity of 150 km/s
    ge = P["gemini"]
    mb = ge["v_km_s"] ** 4 / (G * A0)
    r = np.geomspace(1e-4, 1.5, 700)[None, :]
    z = settle(DBI(ge["inverse_mu_mpc"], 1.0), r, G * mb / r**2, np.array([1e14]), P["external_field"]["value"] * P["external_field"]["unit_si"] * MPC_M / 1e6)
    out["gemini"] = {"baryons_msun": mb, "dust_over_baryons": {str(x): float(np.interp(x / 1e3, r[0], z["m"][0]) / mb) for x in ge["radii_kpc"]}}
    out["grid"] = grid
    return out


def rnd(o):
    if isinstance(o, dict):
        return {k: rnd(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [rnd(v) for v in o]
    if isinstance(o, (float, np.floating)):
        return float(f"{o:.6g}")
    if isinstance(o, np.bool_):
        return bool(o)
    return int(o) if isinstance(o, np.integer) else o


if __name__ == "__main__":
    chk = sys.argv[1:] == ["checks"]
    res = rnd(checks() if chk else main())
    with open(OUT_C if chk else OUT, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in res.items() if k != "grid"}, indent=1, ensure_ascii=False))
    if chk and not res["ok"]:
        sys.exit("contrôles en échec")
