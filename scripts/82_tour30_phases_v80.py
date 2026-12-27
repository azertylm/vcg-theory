#!/usr/bin/env python3
"""Note V80, tour 30, étape 1 : la règle k = 141 appliquée à 57 naines, sans aucune dispersion observée.

    python scripts/82_tour30_phases_v80.py checks    # contrôles, sans aucune phase de naine
    python scripts/82_tour30_phases_v80.py           # environ 15 s
Sorties : results/tour30_controles_v80.json et results/tour30_phases_v80.json

phi = 1 si k g_bar^2 / (8 pi G) >= P, au rayon de lecture ; P : équation de Jeans isotrope de la poussière (script 76).
"""
import importlib.util
import json
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import brentq

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour30_phases_v80.json")
OUT_C = os.path.join(BASE, "results", "tour30_controles_v80.json")


def _load(name, file):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", file))
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


D = _load("duel54", "54_tour17_duel_v44.py")
E = _load("en76d", "76_tour27_energie_bulle_v44.py")
M, T, N, Q, M5, R17 = D.M, D.T, D.N, D.Q, D.M.M5, D.R17
R = M.LIT["round30"]
G, K0 = E.G, R["k"]
MH = {"m31": float(M5.R["m31_m200"]), "mw": float(R17["mw_m200"])}


# --- halo mass --------------------------------------------------------------------------------------------------------------------------

def behroozi(lms):
    q = R["behroozi2019"]

    def f(lm):
        x = lm - q["log10_M1"]
        return q["log10_M1"] + q["eps"] - math.log10(10 ** (-q["alpha"] * x) + 10 ** (-q["beta"] * x)) + 10 ** q["log10_gamma"] * math.exp(-0.5 * (x / q["delta"]) ** 2) - lms
    return brentq(f, 6, 16)


RELATIONS = {"moster": lambda x: E.C15.K.log_m200(x), "behroozi": behroozi}


# --- pressure ------------------------------------------------------------------------------------------------------------------------------

def dc14_pressure(ls, r, host=None, d=None, dc14=True):
    """Jeans pressure at r of the median DC14 halo of model A (round 17), after tides if a host is given."""
    lm = E.C15.K.log_m200(ls)
    c = 10 ** (M.K.DM["a"] + M.K.DM["b"] * (lm + math.log10(M.K.H0 / 100) - 12))
    rs = M5.r200(10**lm) / c
    yv = float(np.interp(math.log(c), np.log(M._c), M.YVIR))
    mv = 10**lm * float(M.fN(yv) / M.fN(c))
    x = min(max(ls - math.log10(mv), M.DC["x_min"]), M.DC["x_max"]) if dc14 else M.DC["x_min"]
    al, be, ga = M.dc14_shape(x)
    r2 = rs / (1 + M.DC["conc_amp"] * math.exp(M.DC["conc_slope"] * (x + M.DC["conc_shift"])) if x > M.DC["x_min"] else 1.0)
    rd = r2 / ((2 - ga) / (be - 2)) ** (1 / al)
    y = np.geomspace(1e-7, 1e7, 8001)

    def mass(a, b, g):
        q = y ** (3 - g) * (1 + y**a) ** (-(b - g) / a)
        m = np.r_[0, np.cumsum(0.5 * (q[1:] + q[:-1]) * np.diff(np.log(y)))] + q[0] / (3 - g)
        return m, int((m / y).argmax())
    m, i = mass(al, be, ga)
    vm2 = G * mv * m[i] / (np.interp(math.log(yv * rs / rd), np.log(y), m) * y[i] * rd)
    rm = y[i] * rd
    f = 1.0
    if host:
        lx, wx, _ = M5.bound_prior(d, host)
        f = float(np.exp(lx[int(np.searchsorted(np.cumsum(wx), 0.5))]))
        g = min(max(ga, 0), 1)
        t = [np.interp(g, R17["tracks_gamma"], [p[j] for p in R17[k]]) for k in ("tracks_vmax", "tracks_rmax") for j in (0, 1)]
        vm2 *= (2 ** t[0] * f ** t[1] / (1 + f) ** t[0]) ** 2
        rm *= 2 ** t[2] * f ** t[3] / (1 + f) ** t[2]
        if f <= M5.R["outer_slope_5_below"]:
            m, i = mass(al, 5.0, ga)
    s = rm / y[i]                                                                # scale radius of the remnant
    mr = vm2 * rm / G * m / m[i]
    rr = y * s
    h = G * mr * np.gradient(mr, np.log(rr)) / (4 * math.pi * rr**4)              # rho G M / r^2 * r, integrand in d ln r
    P = np.r_[np.cumsum((0.5 * (h[1:] + h[:-1]) * np.diff(np.log(rr)))[::-1])[::-1], 1e-300]
    return float(np.exp(np.interp(math.log(r), np.log(rr), np.log(P)))), f


# --- rule -----------------------------------------------------------------------------------------------------------------------------------

def exponential(x):
    return 1 - (1 + x) * math.exp(-x)


H = 1 / 1.67835                                                                # scale length over half-light radius of an exponential disc
READ = {"projected": (1.0, 8**-0.5, exponential(1 / (H * R["gas_scale_over_stars"]))), "3d": (4 / 3, 0.5, 0.25)}


def critical_k(o, read="projected", relation="moster", halo="nfw", gas="extended", shift=0.0):
    """k above which the dwarf is in phi = 1. shift: deviate (dex) added to log M* in the halo relation."""
    x, fs, fg = READ[read]
    r = x * o["re"]
    m = fs * o["mstar"] + (fs if gas == "as_stars" else fg) * R["helium"] * o["mhi"]
    ls = math.log10(o["mstar"]) + shift
    if halo == "nfw":
        P = float(E.pressure(E.halo(10 ** RELATIONS[relation](ls)), np.array([r]))[0])
    else:
        P = dc14_pressure(ls, r, MH.get(o["set"]), o["d"])[0]
    return P / ((G * m / r**2) ** 2 / (8 * math.pi * G))


VARIANTS = {"official": {}, "radius_3d": {"read": "3d"}, "gas_as_stars": {"gas": "as_stars"}, "behroozi": {"relation": "behroozi"}, "dc14_tides": {"halo": "dc14"}}


def objects():
    """The 57 dwarfs, plus nothing else; observed dispersions are dropped at once."""
    out = []
    W, _ = T.satellites()
    for k, w in W.items():
        out.append({"key": k, "name": w["name"], "set": "m31", "L": w["L"], "re": w["a"] / N.KPC, "mhi": w["mhi"], "d": w["d"]})
    for k, w in M.satellites(R17["blind_file"], R17["log_lv_main"]).items():
        out.append({"key": k, "name": w["name"], "set": "mw", "L": w["L"], "re": w["a"] / N.KPC, "mhi": 0.0, "d": w["d"]})
    I = Q.dwarfs(Q.I16["blind_file"])  # noqa: E741
    for k in Q.samples(I)["main"]:
        if k != R["counted_with_m31"]:
            out.append({"key": k, "name": k, "set": "isolated", "L": I[k]["L"], "re": I[k]["a"] / N.KPC, "mhi": I[k]["mhi"], "d": None})
    for o in out:
        o["mstar"] = R["upsilon_v"] * o["L"]
    return out


def probability(o):
    """Share of halo-mass draws that put the dwarf in phi = 1."""
    s = R["scatter_dex"]["below_1e7" if o["mstar"] < 1e7 else "above_1e7"]
    t = np.linspace(-4, 4, 161)
    w = np.exp(-0.5 * t * t)
    return float(np.sum(w * [critical_k(o, shift=s * x) <= K0 for x in t]) / w.sum())


def ellipticals(k=K0):
    r = np.array([E.radius(o, k) for o in E.ellipticals()])
    return {"n": len(r), "median_kpc": float(np.median(r)), "share_below_60_kpc": float(np.mean(r < 60)), "range_kpc": [float(r.min()), float(r.max())]}


def checks():
    h = 10 ** E.C15.K.log_m200(7.0)
    o = {"nfw_limit_of_dc14_over_script_76": [dc14_pressure(7.0, r, dc14=False)[0] / float(E.pressure(E.halo(h), np.array([r]))[0]) for r in (0.1, 0.5, 2.0)]}
    c = {}
    for cls, f in (("sparc", E.sparc), ("cluster", E.clusters)):
        q = []
        for x in f():
            i = int(np.argmin(np.abs(np.log(E.RR / x["rtest"]))))
            q.append(float(E.pressure(x["halo"], E.RR[i:i + 1])[0] / (x["g"][i] ** 2 / (8 * math.pi * G))) <= K0)
        c[cls] = float(np.mean(q))
    o["round27_share_phi1_at_k141"] = c
    o["behroozi_at_1e12.035"] = behroozi(R["behroozi2019"]["log10_M1"] + R["behroozi2019"]["eps"] - math.log10(2) + 10 ** R["behroozi2019"]["log10_gamma"])
    o["fractions"] = {k: list(v) for k, v in READ.items()}
    o["log10_m200_at_1e5_1e7_1e9"] = {k: [f(x) for x in (5.0, 7.0, 9.0)] for k, f in RELATIONS.items()}
    return o


def main():
    if "checks" in sys.argv:
        o, f = checks(), OUT_C
    else:
        O, f = objects(), OUT
        o = {"script": "scripts/82_tour30_phases_v80.py", "k": K0, "n": {s: sum(x["set"] == s for x in O) for s in ("m31", "mw", "isolated")}, "dwarfs": {}}
        for x in O:
            kc = {v: critical_k(x, **a) for v, a in VARIANTS.items()}
            o["dwarfs"][f"{x['set']}/{x['key']}"] = {"name": x["name"], "gas": x["mhi"] > 0, "mstar": x["mstar"], "re_kpc": x["re"], "k_critical": kc, "phase": {v: int(q <= K0) for v, q in kc.items()}, "probability_phi1": probability(x)}
        W = o["dwarfs"]
        o["phi1"] = {v: {s: [w["name"] for q, w in W.items() if q.startswith(s + "/") and w["phase"][v]] for s in ("m31", "mw", "isolated")} for v in VARIANTS}
        o["ellipticals"] = ellipticals()
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in o.items() if k != "dwarfs"}, indent=1, ensure_ascii=False))
    for w in o.get("dwarfs", {}).values():
        print(f"{w['name'][:20]:20s} M* {w['mstar']:.1e} Re {w['re_kpc']:.2f} gaz {int(w['gas'])} p {w['probability_phi1']:.2f}", {a: float(f"{b:.3g}") for a, b in w["k_critical"].items()})


if __name__ == "__main__":
    main()
