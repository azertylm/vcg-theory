#!/usr/bin/env python3
"""Note V44, tour 27 : un bilan d'énergie pour la bulle phi = 1 (volet A), et la masse apparente négative (volet B, idée de Valentin) (section 56).

    python scripts/76_tour27_energie_bulle_v44.py checks    # contrôles, sans aucun score
    python scripts/76_tour27_energie_bulle_v44.py           # environ 1 min
Sorties : results/tour27_controles_v44.json et results/tour27_energie_bulle_v44.json

Volet A : eps = k g_bar^2 / (8 pi G) contre la pression P de la poussière (Jeans isotrope, NFW). La bulle va jusqu'au dernier rayon où eps >= P : chaque objet
a donc un k critique, le minimum de P / (g_bar^2 / 8 pi G) au-delà de son rayon de test. Unités : kpc, km/s, Msun.
Volet B : densité apparente rho = -div[(nu - 1) g_N] / (4 pi G), avec mu_2D en QUMOND, pour des masses ponctuelles (tenseur de marée analytique).
"""
import functools
import importlib.util
import json
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour27_energie_bulle_v44.json")
OUT_C = os.path.join(BASE, "results", "tour27_controles_v44.json")


def _load(name, file):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", file))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


C15 = _load("ca46", "46_tour15_regles_v44.py")
B = _load("bu74b", "74_tour26_bulle_v44.py")
K, S = B.S.K, B.S
R = B.T.LIT["round27"]
R15 = C15.R15
G, RHOC = K.G, S.RHOC
ACC = 1e6 / K.KPC                                                    # (km/s)^2/kpc in m/s^2
A0 = B.A0V
ERG = 1.98841e43
EPS_SI = 1.98841e30 * 1e6 / K.KPC**3                                 # Msun (km/s)^2 / kpc^3 in J/m^3
RR = np.geomspace(0.02, 1e5, 5001)

# --- NFW halo and its isotropic Jeans pressure -----------------------------------------------------------------------------------------

X = np.geomspace(1e-6, 1e7, 26001)


def mnfw(x):
    return np.log1p(x) - x / (1 + x)


_f = mnfw(X) / (X**2 * (1 + X) ** 2)                                 # integrand in d ln x
_I = np.r_[np.cumsum((0.5 * (_f[1:] + _f[:-1]) * np.diff(np.log(X)))[::-1])[::-1], 0.0]


def halo(m200):
    lm = math.log10(m200)
    r2 = (3 * m200 / (800 * math.pi * RHOC)) ** (1 / 3)
    c = 10 ** (K.DM["a"] + K.DM["b"] * (lm + math.log10(S.H) - 12))
    return {"m200": m200, "r200": r2, "c": c, "rs": r2 / c, "rhos": m200 / (4 * math.pi * (r2 / c) ** 3 * mnfw(c))}


def pressure(h, r):
    return 4 * math.pi * G * h["rhos"] ** 2 * h["rs"] ** 2 * np.exp(np.interp(np.log(r / h["rs"]), np.log(X[:-1]), np.log(_I[:-1])))


def pressure_with_baryons(h, r, g):
    x = r / h["rs"]
    f = h["rhos"] / (x * (1 + x) ** 2) * (G * h["m200"] * mnfw(x) / mnfw(h["c"]) / r**2 + g) * r
    return np.r_[np.cumsum((0.5 * (f[1:] + f[:-1]) * np.diff(np.log(r)))[::-1])[::-1], 1e-300]


# --- objects --------------------------------------------------------------------------------------------------------------------------------

def obj(name, cls, g, rtest, m200, mbar, **k):
    return {"name": name, "class": cls, "g": g, "rtest": rtest, "halo": halo(m200), "mbar": mbar, **k}


def sparc():
    out, u = [], R["upsilon"]
    for o in C15.sparc():
        d = np.loadtxt(os.path.join(BASE, "data", "sparc", o["name"] + "_rotmod.dat"), comments="#", ndmin=2)
        r, v2 = d[:, 0], d[:, 3] * np.abs(d[:, 3]) + u["disk"] * d[:, 4] ** 2 + u["bulge"] * d[:, 5] ** 2
        v2 = np.maximum(v2, 1e-3)
        g = np.where(RR > r[-1], v2[-1] * r[-1] / RR**2, np.where(RR < r[0], v2[0] / r[0] * (RR / r[0]), np.interp(RR, r, v2) / RR))
        out.append(obj(o["name"], "sparc", g, float(r[-1]), C15.m200(o["mstar"]), o["mbar"], mstar=o["mstar"], rfirst=float(r[0])))
    return out


def ellipticals():
    out = []
    for o in C15.calibration():
        if o["class"] == "elliptical":
            a = o["rh_kpc"] / 1.8153                                 # Hernquist 1990
            out.append(obj(o["name"], "elliptical", G * o["mstar"] / (RR + a) ** 2, o["rh_kpc"], C15.m200(o["mstar"]), o["mstar"], mstar=o["mstar"], rsoft=5 * o["rh_kpc"]))
    return out


def m200_of_m500(m5):
    lo, hi = m5, 4 * m5
    for _ in range(60):
        m = math.sqrt(lo * hi)
        h = halo(m)
        x = np.geomspace(0.1, 1, 400) * h["r200"]
        q = m * mnfw(x / h["rs"]) / mnfw(h["c"]) / (4 / 3 * math.pi * x**3 * RHOC)
        v = m * mnfw(np.interp(-500, -q, x) / h["rs"]) / mnfw(h["c"])
        lo, hi = (m, hi) if v < m5 else (lo, m)
    return m


def clusters():
    q, out = R["clusters"], []
    b = q["gas_core_over_r500"]
    gas = lambda x: x / b - np.arctan(x / b)  # noqa: E731               # beta = 2/3
    for n, (m5, f5, _, r5) in R15["clusters"]["objects"].items():
        m5 = m5 * 1e14
        m2 = m200_of_m500(m5)
        h = halo(m2)
        x = np.minimum(RR / r5, 3.0)
        mg = f5 * m5 * gas(x) / gas(1.0)
        ms = q["stars_over_total"] * m2 * mnfw(np.minimum(RR, 3 * r5) / h["rs"]) / mnfw(h["c"])
        out.append(obj(n, "cluster", G * (mg + ms) / RR**2, q["radius_over_r500"] * r5, m2, float((mg + ms)[-1]), rsoft=float(r5)))
    return out


def critical_k(o, r0=None, baryons=False):
    """Smallest k for which the bubble reaches the test radius."""
    e = o["g"] ** 2 / (8 * math.pi * G)
    p = pressure_with_baryons(o["halo"], RR, o["g"]) if baryons else pressure(o["halo"], RR)
    r0 = o["rtest"] if r0 is None else r0
    m = (RR >= r0) & (RR < 5e4)
    return float(np.min((p / e)[m]))


def radius(o, k):
    """Edge of the bubble: last radius where k g_bar^2 / 8 pi G >= P (0 if none)."""
    i = np.flatnonzero(k * o["g"] ** 2 / (8 * math.pi * G) >= pressure(o["halo"], RR))
    return float(RR[i[-1]]) if len(i) else 0.0


def score(k, c):
    return np.array([np.mean(c["sparc"] <= k), np.mean(c["elliptical"] > k), np.mean(c["cluster"] > k)])


def best(c, classes=(0, 1, 2)):
    """k of highest mean success; middle (log) of the best interval; k -> 0 is allowed and reported."""
    t = np.unique(np.concatenate(list(c.values())))
    e = np.r_[t[0] / 1e3, t]                                         # success is constant on [e_i, e_i+1)
    s = np.array([score(x, c)[list(classes)].mean() for x in e])
    m = s.max()
    i = np.flatnonzero(s >= m - 1e-12)
    j = i[len(i) // 2]
    hi = e[j + 1] if j + 1 < len(e) else e[j] * 10
    k = math.sqrt(e[j] * hi)
    f = score(k, c)
    return {"k": k, "score": float(m), "sparc_phi1": float(f[0]), "elliptical_phi0": float(f[1]), "cluster_phi0": float(f[2]), "trivial": bool(0 in i), "n_best_intervals": int(len(i)),
            "interval": [float(e[i[0]]), float(e[i[-1] + 1] if i[-1] + 1 < len(e) else np.inf)]}


def reference():
    """Reference galaxy: exponential distribution of 6e10 Msun, scale 4 kpc (adopted, only matters below 15 kpc)."""
    mb = B.R["reference_baryons_msun"]
    ms = 10 ** float(S.lms_of_mgal(math.log10(mb)))
    x = RR / 4.0
    return obj("reference", "sparc", G * mb * (1 - (1 + x) * np.exp(-x)) / RR**2, 20.0, C15.m200(ms), mb, mstar=ms)


def energy_balance(o, k):
    rb = radius(o, k)
    if rb < 0.5:
        return {"rb_kpc": rb, "gain_erg": 0.0, "cost_erg": 0.0, "enough": None}
    m = RR <= rb
    f = k * o["g"][m] ** 2 / (8 * math.pi * G) * 4 * math.pi * RR[m] ** 3
    gain = float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(np.log(RR[m]))))
    mh, r2 = B.halo(math.log10(o["halo"]["m200"]), 0.0)
    cost = B.energy(B.dust(mh, r2, min(rb, 1.5e4)), o["mbar"]) - B.energy(mh, o["mbar"])
    return {"rb_kpc": rb, "gain_erg": gain * ERG, "cost_erg": cost * ERG, "enough": bool(gain >= cost)}


def exponent(objs, k):
    lo, hi = R["mbar_range_exponent"]
    q = [(math.log10(o["mbar"]), math.log10(r)) for o in objs if lo <= o["mbar"] <= hi for r in [radius(o, k)] if r > 0.05]
    if len(q) < 10:
        return {"beta": None, "n": len(q)}
    x, y = np.array(q).T
    return {"beta": float(np.polyfit(x, y, 1)[0]), "n": len(q)}


def part_a():
    O = sparc() + ellipticals() + clusters()
    cls = ("sparc", "elliptical", "cluster")
    crit = lambda f: {c: np.array([f(o) for o in O if o["class"] == c]) for c in cls}  # noqa: E731
    c = crit(critical_k)
    o = {"counts": {x: int(len(c[x])) for x in cls}, "critical_k": {x: dict(zip(("p10", "median", "p90"), np.percentile(c[x], (10, 50, 90)).tolist())) for x in cls},
         "by_object": {q["name"]: critical_k(q) for q in O if q["class"] != "sparc"}, "official": best(c), "trivial_score": 2 / 3}
    k = o["official"]["k"]
    ref = reference()
    kk = {"best": k, "gemini_18": 18.0, "sparc_90": float(np.sort(c["sparc"])[math.ceil(0.9 * len(c["sparc"])) - 1]), "sparc_vs_clusters": best(c, (0, 2))["k"]}
    o["k_for_90_percent_sparc"] = kk["sparc_90"]
    o["sparc_vs_clusters"] = {"mean_of_two": best(c, (0, 2))["score"], **{a: b for a, b in best(c, (0, 2)).items() if a != "score"}}
    o["at_k"] = {n: {"k": v, "score": float(score(v, c).mean()), "sparc_phi1": float(score(v, c)[0]), "elliptical_phi0": float(score(v, c)[1]), "cluster_phi0": float(score(v, c)[2]),
                     "reference": energy_balance(ref, v), "exponent": exponent(O, v)} for n, v in kk.items()}
    r = np.array([radius(ref, x) for x in np.geomspace(1, 1e5, 400)])
    i = int(np.argmin(np.abs(r - 100)))
    kg = np.geomspace(1, 1e5, 400)
    o["dlnR_dlnk_near_100kpc"] = float(np.log(r[i + 8] / r[i - 8]) / np.log(kg[i + 8] / kg[i - 8]))
    soft = {x: np.array([critical_k(q, q.get("rsoft")) for q in O if q["class"] == x]) for x in cls}
    typed = []
    for q in O:
        if q["class"] != "cluster" and math.log10(q["mstar"]) > S.XM[0]:
            q = {**q, "halo": halo(10 ** float(S.m200("red" if q["class"] == "elliptical" else "blue", np.array([math.log10(q["mstar"])]))[0]))}
        typed.append(q)
    o["controls"] = {"baryons_in_pressure": best(crit(lambda q: critical_k(q, None, True))), "softer_radii": best(soft),
                     "halos_by_type": best({x: np.array([critical_k(q) for q in typed if q["class"] == x]) for x in cls})}
    # constant epsilon: phi = 1 where the pressure is below epsilon
    p = {x: np.array([pressure(q["halo"], np.array([q["rtest"]]))[0] for q in O if q["class"] == x]) for x in cls}
    pf = {**p, "sparc": np.array([pressure(q["halo"], np.array([q["rfirst"]]))[0] for q in O if q["class"] == "sparc"])}
    o["constant_epsilon"] = {}
    for n, q in (("at_last_point", p), ("whole_measured_zone", pf)):
        z = best(q)
        z["epsilon_J_m3"] = z.pop("k") * EPS_SI
        z["epsilon_over_a0sq_8piG"] = z["epsilon_J_m3"] / ((A0 * ACC) ** 2 / (8 * math.pi * 6.6743e-11))
        z.pop("interval")
        o["constant_epsilon"][n] = z
    o["pressure_J_m3"] = {x: dict(zip(("p10", "median", "p90"), (np.percentile(p[x], (10, 50, 90)) * EPS_SI).tolist())) for x in cls}
    a, b = o["official"], R["success"]
    s = [a["sparc_phi1"], a["elliptical_phi0"], a["cluster_phi0"]]
    o["case"] = 1 if min(s) >= b["min_class"] and o["at_k"]["best"]["reference"]["enough"] else 2 if a["score"] >= b["partial_mean"] and min(s) >= b["partial_min"] else 3
    return o


# --- volet B: negative apparent mass ------------------------------------------------------------------------------------------------------

_x = np.logspace(-14, 8, 44001)
_s = np.sqrt(2 * _x)
_mu = -(np.expm1(-_s) + _s * np.exp(-_s))
_ly, _lx = np.log(_x * _mu), np.log(_x)


def nu(y):
    """nu(y) and d nu / d y for mu_2D ; nu = 1 above y = 1e4, where nu - 1 is below 1e-58 (first run: table left near the Sun, see section 57)."""
    far = np.asarray(y) > 1e4
    y = np.where(far, 1e4, y)
    x = np.exp(np.interp(np.log(y), _ly, _lx))
    s = np.sqrt(2 * x)
    m = -(np.expm1(-s) + s * np.exp(-s))
    return np.where(far, 1.0, x / y), np.where(far, 0.0, (1 / (m + x * np.exp(-s)) - x / y) / y)


@functools.lru_cache(None)
def _gauss(n):
    return np.polynomial.legendre.leggauss(n)


def flux_mass(r, masses, centres, ge, centre=(0, 0, 0), nt=600):
    """Phantom mass inside a sphere, from the flux of (nu - 1) g_N through its surface (Gauss), field along the axis."""
    t, w = _gauss(nt)
    u = np.stack([np.sqrt(1 - t**2), 0 * t, t], -1)
    p = r * u + np.asarray(centre, float)
    g = np.broadcast_to(np.asarray(ge, float), p.shape).copy()
    for m, c in zip(masses, centres):
        d = p - np.asarray(c, float)
        g -= G * m * d / np.sum(d * d, -1)[:, None] ** 1.5
    n = nu(np.sqrt(np.sum(g * g, -1)) / A0)[0]
    return -float(np.sum(w * (n - 1) * np.sum(g * u, -1))) * r * r / (2 * G)


def density(pos, masses, centres, ge):
    """Apparent density (Msun/kpc^3) at pos (..., 3) for point masses in a uniform Newtonian external field ge."""
    g = np.broadcast_to(np.asarray(ge, float), pos.shape).copy()
    J = np.zeros(pos.shape + (3,))
    for m, c in zip(masses, centres):
        d = pos - np.asarray(c, float)
        r = np.sqrt(np.sum(d * d, -1))[..., None]
        g -= G * m * d / r**3
        J += G * m * (3 * d[..., :, None] * d[..., None, :] / r[..., None] ** 5 - np.eye(3) / r[..., None] ** 3)
    a = np.sqrt(np.sum(g * g, -1))
    n, dn = nu(a / A0)
    return -dn / (4 * math.pi * G * A0) * np.einsum("...i,...ij,...j", g, J, g) / a, n


def ball(centre, r0, r1, nr=500, nt=300, nphi=1):
    """Points and volumes of a ball in spherical coordinates (axis z), logarithmic in radius."""
    t, wt = np.polynomial.legendre.leggauss(nt)
    e = np.geomspace(r0, r1, nr + 1)
    r, dv = np.sqrt(e[1:] * e[:-1]), (e[1:] ** 3 - e[:-1] ** 3) / 3
    f = (np.arange(nphi) + 0.5) / nphi * math.pi if nphi > 1 else np.array([0.0])
    Rg, Tg, Fg = np.meshgrid(r, t, f, indexing="ij")
    s = np.sqrt(1 - Tg**2)
    p = np.stack([Rg * s * np.cos(Fg), Rg * s * np.sin(Fg), Rg * Tg], -1) + np.asarray(centre, float)
    return p, dv[:, None, None] * wt[None, :, None] * np.full(len(f), 2 * math.pi / len(f))[None, None, :]


def y_ext(g_si):
    """Newtonian external field that gives the total field g_si (m/s^2) alone."""
    x = g_si / ACC / A0
    s = math.sqrt(2 * x)
    return x * -(math.expm1(-s) + s * math.exp(-s)) * A0


def pair(d, m=None, e=0.0, perpendicular=False, rb=None, **k):
    """Negative mass in the ball of radius d/2 centred between two equal masses; e in units of 1.2e-10 m/s^2."""
    m = R["negative_mass"]["galaxy_msun"] if m is None else m
    ge = y_ext(e * 1.2e-10) if e else 0.0
    p, v = ball((0, 0, 0), 1e-4 * d, 0.5 * d * 0.999, nphi=16 if perpendicular else 1, **k)
    rho, n = density(p, (m, m), ((0, 0, -0.5 * d), (0, 0, 0.5 * d)), (ge, 0, 0) if perpendicular else (0, 0, ge))
    neg = rho < 0
    o = {"negative": float(np.sum((rho * v)[neg])) / (2 * m), "positive": float(np.sum((rho * v)[~neg])) / (2 * m), "volume_fraction": float(v[neg].sum() / v.sum())}
    if rb:
        phi = 1.0
        for z in (-0.5 * d, 0.5 * d):
            r = np.sqrt(p[..., 0] ** 2 + p[..., 1] ** 2 + (p[..., 2] - z) ** 2)
            phi = phi * (1 - 0.5 * (1 - np.tanh((r - rb) / (B.R["wall_over_rb"]["official"] * rb))))
        o["negative_inside_bubble"] = float(np.sum((rho * (1 - phi) * v)[neg])) / (2 * m)
    return o


def sun():
    q = R["negative_mass"]
    pc = 1e-3
    p, v = ball((0, 0, 0), 1e-6 * pc, q["sun_radius_pc"] * pc, nr=1600, nt=800)
    rho, _ = density(p, (1.0,), ((0, 0, 0),), (0, 0, y_ext(q["sun_field_m_s2"])))
    neg = rho < 0
    r = np.sqrt(np.sum(p * p, -1))
    in10 = r < 10 * 4.8481e-3 * pc                                   # 10 000 au
    return {"negative_msun_1pc": float(np.sum((rho * v)[neg])), "positive_msun_1pc": float(np.sum((rho * v)[~neg])), "negative_msun_10kau": float(np.sum((rho * v)[neg & in10])),
            "positive_msun_10kau": float(np.sum((rho * v)[~neg & in10])), "x_ext": q["sun_field_m_s2"] / ACC / A0}


def part_b():
    q = R["negative_mass"]
    rb = B.edge(q["galaxy_msun"], None, 0.01, "density", 50.0)
    o = {"sun_without_filter": sun(), "pairs": {}, "bubble_radius_kpc": rb}
    for d in q["separations_kpc"]:
        o["pairs"][str(d)] = {"isolated": pair(d, rb=rb), "field_along_axis": pair(d, e=q["external_field"]), "field_across_axis": pair(d, e=q["external_field"], perpendicular=True, nr=250, nt=160)}
    return o


# --- runs --------------------------------------------------------------------------------------------------------------------------------------

def checks():
    h = halo(1e12)
    r = np.array([1.0, 10.0, 100.0, 1000.0])
    P = pressure(h, r)
    e = 1e-3
    dp = (pressure(h, r * (1 + e)) - pressure(h, r * (1 - e))) / (2 * e * r)
    x = r / h["rs"]
    o = {"hydrostatic_equation": (dp / (-h["rhos"] / (x * (1 + x) ** 2) * G * h["m200"] * mnfw(x) / mnfw(h["c"]) / r**2)).tolist(),
         "sigma2_over_v200sq_at_r200": float(pressure(h, np.array([h["r200"]]))[0] / (h["rhos"] / (h["c"] * (1 + h["c"]) ** 2)) / (G * 1e12 / h["r200"])),
         "pressure_slope_at": {str(a): float(np.log(pressure(h, np.array([a * 1.01 * h["rs"]])) / pressure(h, np.array([a / 1.01 * h["rs"]])))[0] / (2 * math.log(1.01))) for a in (0.1, 1, 5, 20, 100, 1000)}}
    o["counts"] = {"sparc": len(sparc()), "ellipticals": len(ellipticals()), "clusters": len(clusters())}
    c = clusters()[0]
    o["cluster_gas_check"] = {q["name"]: float(np.interp(R15["clusters"]["objects"][q["name"]][3], RR, q["g"] * RR**2 / G) / (R15["clusters"]["objects"][q["name"]][0] * 1e14)) for q in clusters()[:3]}
    o["cluster_baryon_fraction_at_0.2_r500"] = float(np.interp(c["rtest"], RR, c["g"] * RR**2 / G) / (c["halo"]["m200"] * mnfw(c["rtest"] / c["halo"]["rs"]) / mnfw(c["halo"]["c"])))
    # volet B: finite differences, edge of the negative disc at d / (2 sqrt 2), total apparent mass of a point mass
    p0 = np.array([30.0, 20.0, 40.0])
    M2, Z = (6e10, 6e10), ((0, 0, -250.0), (0, 0, 250.0))

    def field(p):
        g = np.zeros(3)
        for m, z in zip(M2, Z):
            d = p - np.array(z)
            g -= G * m * d / np.dot(d, d) ** 1.5
        return (nu(np.linalg.norm(g) / A0)[0] - 1) * g
    dv = sum((field(p0 + 0.05 * np.eye(3)[i])[i] - field(p0 - 0.05 * np.eye(3)[i])[i]) / 0.1 for i in range(3))
    o["density_vs_finite_differences"] = float(density(p0[None], M2, Z, (0, 0, 0))[0][0] / (-dv / (4 * math.pi * G)))
    x = np.linspace(1, 400, 4000)
    q = density(np.stack([x, 0 * x, 0 * x], -1), M2, Z, (0, 0, 0))[0]
    o["negative_disc_edge_over_expected"] = float(x[np.flatnonzero(q < 0)[-1]] / (500 / (2 * math.sqrt(2))))
    p, v = ball((0, 0, 0), 1e-3, 300.0)
    o["point_mass_phantom_ratio"] = float(np.sum(density(p, (6e10,), ((0, 0, 0),), (0, 0, 0))[0] * v) / (6e10 * (nu(np.array([G * 6e10 / 300.0**2 / A0]))[0][0] - nu(np.array([G * 6e10 / 1e-6 / A0]))[0][0])))
    q = sun()
    o["sun_net_mass_over_flux"] = (q["negative_msun_1pc"] + q["positive_msun_1pc"]) / flux_mass(1e-3, (1.0,), ((0, 0, 0),), (0, 0, y_ext(R["negative_mass"]["sun_field_m_s2"])))
    p, v = ball((0, 0, 0), 0.05, 150.0)
    o["pair_net_mass_over_flux"] = float(np.sum(density(p, M2, Z, (0, 0, 0))[0] * v)) / flux_mass(150.0, M2, Z, (0, 0, 0))
    a, b = pair(500.0), pair(500.0, nr=900, nt=500)
    o["pair_convergence"] = a["negative"] / b["negative"]
    return o


def main():
    if sys.argv[1:] == ["checks"]:
        c = checks()
        with open(OUT_C, "w", encoding="utf-8") as fh:
            json.dump(c, fh, indent=1)
        print(json.dumps(c, indent=1))
        return
    o = {"script": "scripts/76_tour27_energie_bulle_v44.py", "A": part_a(), "B": part_b()}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    print(json.dumps(o, indent=1))


if __name__ == "__main__":
    main()
