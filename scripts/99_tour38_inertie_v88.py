#!/usr/bin/env python3
"""Note V88, tour 38 : le poids de l'inertie, de la gravité et des trous noirs ; l'inertie modifiée, a0 suit-il H(z) ?

    python scripts/99_tour38_inertie_v88.py convert l.zip    # copie compacte de RC100 et KROSS (Zenodo 23375018, CC BY 4.0)
    python scripts/99_tour38_inertie_v88.py checks           # univers fictifs : la méthode retrouve-t-elle la bonne loi ? Aucune donnée lue
    python scripts/99_tour38_inertie_v88.py                  # environ 1 min
Sorties : results/tour38_controles_v88.json et results/tour38_inertie_v88.json

Loi de McGaugh écrite avec l'accélération observée : g_bar / g_obs = h(g_obs / a0), h = 1 - exp(-sqrt(y)), g_obs / a0 = y / h.
"""
import importlib.util
import json
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import yaml
from scipy.optimize import minimize
from scipy.special import i0e, i1e, k0e, k1e

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour38_inertie_v88.json")
OUT_C = os.path.join(BASE, "results", "tour38_controles_v88.json")
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    LIT = yaml.safe_load(fh)
Q, Q7 = LIT["round38"], LIT["round37"]
Z = Q["a0_z"]
FD = os.path.join(BASE, Z["copies"]["file"])
C, G = 299792.458, 4.30091e-6                                        # km/s ; kpc (km/s)^2 / Msun
CONV = 1e6 / 3.0857e19 / 1e-10                                       # (km/s)^2/kpc -> 1e-10 m/s^2
LN10 = math.log(10)
OL = Q7["omega_lambda"]
_y = np.geomspace(1e-6, 1e5, 40001)
_h = -np.expm1(-np.sqrt(_y))
_lu, _lh = np.log(_y / _h), np.log(_h)


def E(z):
    return np.sqrt((1 - OL) * (1 + np.asarray(z, float)) ** 3 + OL)


def lnh(lu):
    return np.interp(lu, _lu, _lh)


def dlnh(lu):
    return (lnh(lu + 0.01) - lnh(lu - 0.01)) / 0.02


def convert(path):
    import csv
    import io
    import zipfile
    z = zipfile.ZipFile(path)
    r = list(csv.DictReader(io.StringIO(z.read("inputs/rc100_tableB1.csv").decode())))
    rc = np.array([[float(x[k]) if x[k] else np.nan for k in ("z", "logmbar", "re", "re_err", "fdm", "fdm_err", "vc", "vc_err")] for x in r])
    cols = dict(z=(28, 35), Re=(45, 52), eRe=(54, 61), Ve=(63, 71), eVe=(73, 82), Ms=(126, 137), H2=(152, 163), HI=(178, 189), lRg=(214, 221))
    k, flags = [], []
    for ln in z.read("inputs/catalog1.dat").decode().split("\n"):
        if ln.strip():
            ln = ln.ljust(242)
            k.append([float(ln[a - 1:b]) if ln[a - 1:b].strip() else np.nan for a, b in cols.values()])
            flags.append([ln[237:239].strip() == "F", ln[240:242].strip() == "F"])
    np.savez_compressed(FD, rc100=rc, kross=np.array(k), kross_flags=np.array(flags))


# --- A to C : the weighing -----------------------------------------------------------------------------------------------------------

def weighing():
    h = Q7["h_reference"]
    mpc3 = 1 / (2.77536627e11 * h * h)                                   # Msun/Mpc^3 -> Omega
    w, v = Q["omega"], Q["velocities_km_s"]
    bh, s = Q7["black_holes"], Q["max_spin_energy_share"]
    with open(os.path.join(BASE, "results", "tour37_elan_v87.json"), encoding="utf-8") as fh:
        e7 = json.load(fh)["energies"]["omega"]
    o = {"motions_of_matter": 0.5 * (v["matter_3d_generous"] / C) ** 2 * w["matter"], "rotation_of_galaxies": 0.5 * (v["galaxy_rotation"] / C) ** 2 * w["stars_and_cold_gas"],
         "stellar_black_holes_all_mass": Q["stellar_black_holes"]["density_msun_mpc3"] * mpc3, "giant_black_holes_all_mass_max": bh["density_max"] * mpc3}
    o["spin_of_all_black_holes_max"] = s * (o["stellar_black_holes_all_mass"] + o["giant_black_holes_all_mass_max"])
    o["supernovae"] = e7["supernova_kinetic"] + e7["supernova_neutrinos"]
    o["black_hole_accretion_max"] = e7["black_hole_accretion_max"]
    t = sum(v for k, v in o.items() if k != "spin_of_all_black_holes_max")  # the spin is already part of the mass
    r = {"omega": o, "total": t, "total_over_dark_matter": t / w["dark_matter"], "light_today": w["cmb"], "neutrinos_min": w["neutrinos_min"], "total_with_light_and_neutrinos_over_dark_matter": (t + w["cmb"] + w["neutrinos_min"]) / w["dark_matter"]}
    k, n = Q["curvature"], Q["neff"]
    r["momentum_of_expansion"] = {"over_total_energy": 1.0, "balance_err_95": 2 * k["err"], "omega_k": k["omega_k"]}
    f = 7 / 8 * (4 / 11) ** (4 / 3)
    r["early_universe_total_energy_err_95"] = 2 * n["err"] * f / (1 + f * n["value"])
    p, m, q = Q["proton"], Q["milky_way"], Q["rotation"]
    r["proton_share_from_motion_and_binding"] = 1 - p["quark_masses_mev"] / p["mass_mev"]
    inside = m["sun_speed_km_s"] ** 2 * m["sun_radius_kpc"] / G
    r["milky_way"] = {"mass_inside_sun_orbit": inside, "black_hole_share": m["black_hole_msun"] / inside, "black_hole_influence_pc": 1e3 * G * m["black_hole_msun"] / m["sigma_centre_km_s"] ** 2}
    r["giant_black_holes_over_all_matter"] = bh["density_msun_mpc3"] * mpc3 / w["matter"]
    H0 = 100 * h / 977.792                                                 # per Gyr
    need = math.sqrt(OL) * H0
    r["cosmic_rotation"] = {"needed_per_gyr": need, "claimed_per_gyr": q["claimed_per_gyr"], "claimed_push_over_dark_energy": (q["claimed_per_gyr"] / need) ** 2}
    return r


def sparc_weight():
    u, a, b, k = LIT["round27"]["upsilon"], [], [], []
    d0 = os.path.join(BASE, "data", "sparc")
    for f in sorted(os.listdir(d0)):
        if f.endswith("_rotmod.dat"):
            d = np.loadtxt(os.path.join(d0, f), comments="#", ndmin=2)[-1]
            v2 = d[3] * abs(d[3]) + u["disk"] * d[4] ** 2 + u["bulge"] * d[5] ** 2
            D = d[1] ** 2 / max(v2, 1e-3)
            if D > 1:
                a.append(4 * (d[1] / C) ** 2 / (D - 1))
                b.append(D)
                k.append(d[1])
    q = lambda x: dict(zip(("p10", "median", "p90"), np.percentile(x, (10, 50, 90)).tolist()))  # noqa: E731
    return {"n": len(a), "extra_weight_over_needed": q(a), "largest": float(np.max(a)), "needed_factor": q(b), "speed_needed_over_c": q(np.sqrt(1 - 1 / np.array(b) ** 2)), "speed_km_s": q(k)}


# --- D : a0(z) --------------------------------------------------------------------------------------------------------------------------------

def disc(M, Rd, R):
    y = R / (2 * Rd)
    return 2 * G * M / Rd * y * y * (i0e(y) * k0e(y) - i1e(y) * k1e(y)) / R * CONV


def rc100():
    z, _, re, ere, f, ef, v, ev = np.load(FD)["rc100"].T
    m = np.isfinite(z * re * f * ef * v) & (ef > 0)
    s = np.hypot(2 * np.nan_to_num(ev / v, nan=0.1), np.nan_to_num(ere / re, nan=0.1))
    return {"kind": "f", "z": z[m], "lg": np.log(v * v / re * CONV)[m], "sg": s[m], "y": 1 - f[m], "sy": ef[m]}


def kross():
    d = np.load(FD)
    z, re, ere, v, ev, ms, h2, hi, lrg = d["kross"].T
    fl = d["kross_flags"]
    rg = np.where(fl[:, 1] | ~np.isfinite(lrg), 2 * re, 10 ** np.nan_to_num(lrg))
    gs, g2, g1 = disc(ms, re / 1.678, re), disc(np.maximum(h2, 0), rg, re), disc(np.maximum(hi, 0), Z["hi_radius_over_h2"] * rg, re)
    gb = gs + g2 + g1
    k = Z["kross_errors_dex"]
    sb = np.sqrt((gs * k["stars"]) ** 2 + ((g2 + g1) * k["gas"]) ** 2) / gb * LN10
    sg = np.hypot(2 * np.where(np.isfinite(ev / v) & (ev > 0), ev / v, 0.2), np.where(np.isfinite(ere / re) & (ere > 0), ere / re, 0.2))
    m = ~fl[:, 0] & np.isfinite(gb * v * re) & (gb > 0) & (v > 0)
    lg = np.log(v * v / re * CONV)
    return {"kind": "ln", "z": z[m], "lg": lg[m], "sg": sg[m], "y": np.log(gb)[m] - lg[m], "sy": sb[m]}


def muse():
    q = Z["muse"]
    a, e = np.array(q["a0"]), np.array(q["err"])
    return {"kind": "a0", "z": np.array(q["z"]), "y": np.log(a), "sy": e / a, "lev": q["leverage"], "sys": Z["mass_dex"] * LN10}


def sparc():
    q = Z["sparc"]
    return {"kind": "a0", "z": np.array([0.0]), "y": np.log([q["a0"]]), "sy": np.array([q["err"] / q["a0"]]), "lev": 1.0, "sys": q["mass_dex"] * LN10}


def m2lnl(d, la, delta, s):
    """-2 ln L of one survey for ln a0(z) = la, common mass offset delta (ln) and intrinsic scatter s."""
    if d["kind"] == "a0":
        r = d["y"] - la + d["lev"] * delta
        return float(np.sum((r / d["sy"]) ** 2))
    lu = d["lg"] - la
    if d["kind"] == "f":
        p = np.exp(lnh(lu) - delta)
        r, sl = d["y"] - p, p * dlnh(lu)
    else:
        r, sl = d["y"] - (lnh(lu) - delta), dlnh(lu) + 0.5                # + 0.5: radius enters g_obs and g_bar together
    v = d["sy"] ** 2 + (sl * d["sg"]) ** 2 + s * s
    return float(np.sum(r * r / v + np.log(v)))


LAWS = {"constant": lambda z, g: 0 * z, "hubble": lambda z, g: np.log(E(z)), "matter": lambda z, g: 1.5 * np.log1p(z), "power": lambda z, g: g * np.log1p(z)}


def fit(surveys, law, gamma=None):
    """Profile over a0 today, one mass offset per survey (Gaussian prior) and one scatter per galaxy survey."""
    n = len(surveys)
    free = law == "power" and gamma is None
    gal = [i for i, d in enumerate(surveys) if d["kind"] != "a0"]

    def split(p):
        dl = p[1:1 + n]
        s = np.zeros(n)
        s[gal] = np.exp(np.clip(p[1 + n:1 + n + len(gal)], -7, 1))
        return p[0], dl, s, (p[-1] if free else gamma)

    def f(p):
        a, dl, s, g = split(p)
        return sum(m2lnl(d, a + LAWS[law](d["z"], g), x * d.get("sys", Z["mass_dex"] * LN10), t) + x * x for d, x, t in zip(surveys, dl, s))
    best = None
    for a in (0.0, 0.5):
        for t in (-3.0, -1.0):
            p = np.r_[a, np.zeros(n), np.full(len(gal), t), [0.5] if free else []]
            for _ in range(3):
                r = minimize(f, p, method="Powell", options={"xtol": 1e-6, "ftol": 1e-10, "maxiter": 20000})
                p = r.x
            if best is None or r.fun < best.fun:
                best = r
    a, dl, s, g = split(best.x)
    return {"m2lnL": float(best.fun), "a0_today": float(np.exp(a)), "mass_offsets_dex": [float(x * d.get("sys", Z["mass_dex"] * LN10) / LN10) for x, d in zip(dl, surveys)], "scatter": s.tolist(), "gamma": g}


def compare(surveys):
    o = {k: fit(surveys, k) for k in LAWS}
    g0, m = o["power"]["gamma"], o["power"]["m2lnL"]
    s = []
    for sg in (-1, 1):                                                     # 68 percent interval of gamma by profile
        lo, hi = 0.0, 0.3
        while fit(surveys, "power", g0 + sg * hi)["m2lnL"] - m < 1 and hi < 5:
            lo, hi = hi, hi * 2
        for _ in range(9):
            c = 0.5 * (lo + hi)
            lo, hi = (c, hi) if fit(surveys, "power", g0 + sg * c)["m2lnL"] - m < 1 else (lo, c)
        s.append(g0 + sg * 0.5 * (lo + hi))
    o["gamma_68"] = s
    o["delta_constant_minus_hubble"] = o["constant"]["m2lnL"] - o["hubble"]["m2lnL"]
    o["delta_constant_minus_matter"] = o["constant"]["m2lnL"] - o["matter"]["m2lnL"]
    return o


def alone(d, lo=0, hi=9):
    """a0 of one survey in a redshift range, no mass offset (statistical error only)."""
    m = (d["z"] >= lo) & (d["z"] < hi)
    q = {k: (v[m] if isinstance(v, np.ndarray) else v) for k, v in d.items()}
    g, t = np.linspace(-2, 3, 401), np.geomspace(0.003, 1.5, 60)
    c = np.array([[m2lnl(q, a, 0.0, s) for s in t] for a in g]).min(1)
    i = int(np.argmin(c))
    k = g[c <= c[i] + 1]
    return {"n": int(m.sum()), "z_median": float(np.median(q["z"])), "a0": float(np.exp(g[i])), "range_68": [float(np.exp(k[0])), float(np.exp(k[-1]))]}


def fake(rng, law):
    """Synthetic surveys with typical errors, no real value used."""
    q = []
    for n, lo, hi, kind in ((100, 0.6, 2.5, "f"), (220, 0.75, 1.05, "ln")):
        z = rng.uniform(lo, hi, n)
        lg = rng.uniform(math.log(0.8), math.log(6), n)
        la, dl = math.log(1.2) + LAWS[law](z, None), rng.normal(0, Z["mass_dex"] * LN10)
        sg = np.full(n, 0.2)
        if kind == "f":
            y = np.exp(lnh(lg - la) - dl) + rng.normal(0, 0.15, n)
            sy = np.full(n, 0.13)
        else:
            y, sy = lnh(lg - la) - dl + rng.normal(0, 0.55, n), np.full(n, 0.5)
        q.append({"kind": kind, "z": z, "lg": lg + rng.normal(0, 1, n) * sg, "sg": sg, "y": y, "sy": sy})
    m = muse()
    la = math.log(1.2) + LAWS[law](m["z"], None)
    m["y"] = la - m["lev"] * rng.normal(0, m["sys"]) + rng.normal(0, 1, 4) * m["sy"]
    s = sparc()
    s["y"] = np.array([math.log(1.2) + rng.normal(0, s["sys"])])
    return [s, m, *q]


def one(a):
    law, seed = a
    s = fake(np.random.default_rng(seed), law)
    f = {k: fit(s, k) for k in ("constant", "hubble", "power")}
    return law, f["constant"]["m2lnL"] - f["hubble"]["m2lnL"], f["power"]["gamma"]


def checks():
    import multiprocessing as mp
    with mp.get_context("fork").Pool(2) as p:
        r = p.map(one, [(law, 100 * i + j) for i, law in enumerate(("constant", "hubble")) for j in range(16)], chunksize=1)
    o = {"script": "scripts/99_tour38_inertie_v88.py", "sun_check_h_at_y1": float(np.exp(lnh(math.log(1 / (1 - math.exp(-1)))))), "expected": 1 - math.exp(-1)}
    for law in ("constant", "hubble"):
        d, g = np.array([x[1] for x in r if x[0] == law]), np.array([x[2] for x in r if x[0] == law])
        o[f"truth_{law}"] = {"delta": dict(zip(("min", "median", "max"), np.percentile(d, (0, 50, 100)).tolist())), "gamma_mean": float(g.mean()), "gamma_std": float(g.std(ddof=1)), "right_verdict_share": float(np.mean(d <= -9 if law == "constant" else d >= 9)), "wrong_verdict_share": float(np.mean(d >= 9 if law == "constant" else d <= -9))}
    return o


def main():
    s = {"sparc": sparc(), "muse": muse(), "rc100": rc100(), "kross": kross()}
    o = {"script": "scripts/99_tour38_inertie_v88.py", "weighing": weighing(), "sparc_weight": sparc_weight(), "n": {k: len(v["z"]) for k, v in s.items()}}
    o["official"] = compare(list(s.values()))
    o["rc100_alone"] = compare([s["rc100"]])
    o["muse_alone"] = compare([s["muse"]])
    o["without_rc100"], o["without_muse"] = compare([s["sparc"], s["muse"], s["kross"]]), compare([s["sparc"], s["rc100"], s["kross"]])
    o["single"] = {"rc100_low_z": alone(s["rc100"], 0, 1.2), "rc100_high_z": alone(s["rc100"], 1.2, 9), "rc100": alone(s["rc100"]), "kross": alone(s["kross"])}
    d, r = o["official"]["delta_constant_minus_hubble"], o["rc100_alone"]["delta_constant_minus_hubble"]
    o["verdict"] = "hubble" if d >= 9 and r > -4 else "constant" if d <= -9 else "undecided"
    return o


if __name__ == "__main__":
    if sys.argv[1:2] == ["convert"]:
        convert(sys.argv[2])
        sys.exit()
    res, fn = (checks(), OUT_C) if sys.argv[1:] == ["checks"] else (main(), OUT)
    with open(fn, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))
