#!/usr/bin/env python3
"""Note V86, tour 36 : contrôles ajoutés après coup, une fois le résultat connu.

    python scripts/96_tour36_controles_v86.py    # environ 2 min (gcc)
Sortie : results/tour36_controles_apres_coup_v86.json

La constante Pi trie bien les objets au rayon de test. 1. Et ailleurs dans les mêmes objets ? 2. Que devient une bulle une fois sortie du halo ?
3. Bilan d'énergie total, à comparer aux chiffres de la synthèse V38.3. 4. La poussière est-elle vraiment repoussée ? 5. Résolution de la simulation du balayage.
"""
import importlib.util
import json
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour36_controles_apres_coup_v86.json")
_s = importlib.util.spec_from_file_location("ra95", os.path.join(BASE, "scripts", "95_tour36_regle_action_v86.py"))
A = importlib.util.module_from_spec(_s)
sys.modules["ra95"] = A
_s.loader.exec_module(A)
E, G, RR = A.E, A.G, A.RR
MPC, YR = 3.0857e22, 3.15576e7
RHO_M = 0.315 * 1.878e-26 * 0.674**2                                 # mean matter density today, kg/m^3
RHO_D = RHO_M * 0.84


def curve(o):
    return E.pressure_with_baryons(o["halo"], RR, o["g"]) - A.push(o["g"])


def at(o, r):
    return float(np.interp(np.log(r), np.log(RR), curve(o)))


def elsewhere(pi):
    """Same objects, same Pi, other radii."""
    s, e, c = E.sparc(), E.ellipticals(), E.clusters()
    k = pi / E.EPS_SI
    z = lambda o: float(np.max(curve(o)[(RR >= o["rfirst"]) & (RR <= o["rtest"])]))  # noqa: E731
    return {"sparc_phi1_last_point": float(np.mean([at(o, o["rtest"]) <= k for o in s])), "sparc_phi1_whole_curve": float(np.mean([z(o) <= k for o in s])),
            "sparc_phi1_median_of_points": float(np.median([np.mean([at(o, r) <= k for r in np.geomspace(o["rfirst"], o["rtest"], 12)]) for o in s])),
            "elliptical_phi0": {f"{n:g}Re": float(np.mean([at(o, n * o["rh_kpc_"]) > k for o in e])) for n in (1, 3, 5, 10)},
            "cluster_phi0": {f"{x:g}R500": float(np.mean([at(o, x * o["rsoft"]) > k for o in c])) for x in (0.1, 0.2, 0.5, 1.0)}}


def whole_zone():
    """Best Pi when phi = 1 is required on the whole SPARC curve and phi = 0 up to 5 Re and R500."""
    s, e, c = E.sparc(), E.ellipticals(), E.clusters()
    q = {"sparc": np.array([float(np.max(curve(o)[(RR >= o["rfirst"]) & (RR <= o["rtest"])])) for o in s]), "elliptical": np.array([at(o, 5 * o["rh_kpc_"]) for o in e]), "cluster": np.array([at(o, o["rsoft"]) for o in c])}
    return A.best(q)


def runaway(pi, r0=1.0):
    """Shell that sweeps the mean cosmic dust from r0 (Mpc) under the constant pressure Pi, its own gravity included: time to reach 5 and 20 Mpc."""
    out, r, v, t = {}, r0 * MPC, 0.0, 0.0
    m = 4 / 3 * math.pi * RHO_D * r**3
    for goal in (5.0, 20.0):
        while r < goal * MPC and t < 14e9 * YR:
            a = 4 * math.pi * r * r * (pi - RHO_D * v * v) / m - 6.6743e-11 * m / (2 * r * r)
            dt = min(0.002 * r / max(v, 1e3), 1e-3 * 14e9 * YR, 0.02 * math.sqrt(2 * r / max(abs(a), 1e-30)))
            v = max(v + a * dt, 0.0)
            r += v * dt
            m = 4 / 3 * math.pi * RHO_D * r**3
            t += dt
        out[f"{goal:g}Mpc_Myr"] = t / YR / 1e6 if r >= goal * MPC else None
    out["speed_km_s"] = math.sqrt(pi / RHO_D) / 1e3
    out["speed_over_c"] = out["speed_km_s"] / 299792.458
    return out


def energy():
    """Milky Way of constants.yaml: total gain, integral of W dV, against the polarisation energy a0^2 H / 8 pi G and the published cost."""
    import yaml
    with open(os.path.join(BASE, "constants.yaml"), encoding="utf-8") as fh:
        k = yaml.safe_load(fh)["reference_systems"]["milky_way"]
    r = np.geomspace(0.1, 285, 4000)
    gn = G * A.baryons(k["m_baryon_msun"], 4.0, r) / r**2
    s = 4 * math.pi * r**3
    tr = lambda f: float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(np.log(r)))) * E.ERG * 1e-7  # noqa: E731
    x = A.gmond(gn) / A.LAWS["mu2D"][0]
    h = np.array([A.H("mu2D", v) for v in x]) * A.LAWS["mu2D"][0] ** 2 / (8 * math.pi * G)
    out = {"gain_J": tr(A.push(gn) * s), "gain_beyond_8_kpc_J": tr(np.where(r > 8, A.push(gn), 0) * s), "polarisation_energy_J": tr(h * s), "e_pol_of_constants_yaml_J": float(k["e_pol_j"]), "published_cost_J": [1.4e52, 5.4e52]}
    out["gain_over_cost"] = [out["gain_J"] / c for c in out["published_cost_J"]]
    return out


def coexistence():
    """Is the dust really kept out? Dust Lagrangian multiplied by s = 1 - phi: at fixed mass density its self-energy is P0 / s, so the energy is lowest at s = sqrt(P0 / A)
    with A = a0^2 H / 8 pi G, and the dust stays. A wall reflects it only if it is thinner than the reduced de Broglie length. Then gravity is MOND of baryons plus dust."""
    d = A.dust_lagrangian()
    hbar_over_m = 1.973269804e-7 / 2.3e-20 / E.K.KPC * 299792.458           # kpc km/s, lightest boson of constants.yaml
    o = {"P0_J_m3": d["L0_J_m3"], "residual_s": {}, "self_energy_over_dust_pressure": None, "wall_must_be_thinner_than_pc": {str(v): 1e3 * hbar_over_m / v for v in (50, 150)}}
    h = E.halo(1.1e12)
    p = float(E.pressure(h, np.array([10.0]))[0]) * E.EPS_SI
    for x in (0.1, 1.0):
        o["residual_s"][str(x)] = math.sqrt(d["L0_J_m3"] / (d["a0sq_8piG_J_m3"] * A.H("mu2D", x)))
    o["self_energy_over_dust_pressure"] = d["L0_J_m3"] / o["residual_s"]["1.0"] / p
    q, n = [], []
    for g in E.sparc():
        t = np.loadtxt(os.path.join(BASE, "data", "sparc", g["name"] + "_rotmod.dat"), comments="#", ndmin=2)
        r, go = t[-1, 0], t[-1, 1] ** 2 / t[-1, 0]
        gb = float(np.interp(r, RR, g["g"]))
        hh = g["halo"]
        gd = G * hh["m200"] * E.mnfw(r / hh["rs"]) / E.mnfw(hh["c"]) / r**2
        q.append(float(A.gmond(gb + gd)) / go)
        n.append((gb + gd) / go)
    o["sparc_last_point"] = {"mond_of_baryons_plus_dust_over_observed": dict(zip(("p10", "median", "p90"), np.percentile(q, (10, 50, 90)).tolist())), "newton_of_baryons_plus_dust_over_observed_median": float(np.median(n)), "n": len(q)}
    return o


def resolution():
    """Same sweep with four times more shells, for the Milky-Way-like and the heaviest galaxy."""
    A.compile_c()
    o = {}
    for ms in (5e10, 1.5e11):
        h = E.halo(E.C15.m200(ms))
        for n in (100000, 400000):
            s = A.sweep(ms, 30.0, 0.35 * h["r200"], n=n)
            t = s["table"][s["table"][:, 0] > 0]
            r, p = t.T
            q = A.push(G * A.baryons(s["mb"], s["rd"], r) / r**2) / np.maximum(np.exp(np.convolve(np.pad(np.log(np.maximum(p, 1e-9)), 4, "edge"), np.ones(9) / 9, "valid")), 1e-30)
            o[f"{ms:.1e}|{n}"] = {"shells_inside_3kpc": int(np.sum(s["r_initial"] < 3)), "push_over_pressure": {str(x): float(np.interp(math.log(x), np.log(r), q)) for x in (3, 5, 10, 30, 60)}}
    os.remove(A._EXE)
    return o


def main():
    for f in ("ellipticals",):                                           # keep the half-light radius under one name
        g = getattr(E, f)
        setattr(E, f, lambda g=g: [{**o, "rh_kpc_": o["rtest"]} for o in g()])
    with open(A.OUT, encoding="utf-8") as fh:
        st = json.load(fh)["static"]
    pi = st["best_pi"]["pi_J_m3"]
    a2 = (A.LAWS["mu2D"][0] * E.ACC) ** 2 / (8 * math.pi * 6.6743e-11)
    base = np.array([at(o, o["rtest"]) for o in E.sparc()]) * E.EPS_SI
    o = {"script": "scripts/96_tour36_controles_v86.py", "pi_best_J_m3": pi, "pi_over_a0sq_8piG": pi / a2, "elsewhere_with_best_pi": elsewhere(pi), "best_pi_whole_zone": whole_zone(),
         "pi_for_half_of_sparc_J_m3": float(np.median(base)), "runaway": {"best_pi": runaway(pi), "half_of_sparc": runaway(float(np.median(base)))}, "energy_milky_way": energy(), "coexistence": coexistence(), "resolution": resolution()}
    v = 1e5                                                               # 100 km/s: about 1 Mpc in 10 billion years
    o["pi_max_without_runaway_J_m3"] = RHO_D * v * v
    o["pi_needed_over_allowed"] = {"best": pi / o["pi_max_without_runaway_J_m3"], "half_of_sparc": o["pi_for_half_of_sparc_J_m3"] / o["pi_max_without_runaway_J_m3"]}
    with open(A.OUT, encoding="utf-8") as fh:
        ps = json.load(fh)["piston"]
    o["max_push_over_pressure"] = {k: float(max(w / p for r, w, p in zip(v["profile"]["r"], v["profile"]["W"], v["profile"]["P_sim"]) if r > 3)) for k, v in ps.items()}
    return o


if __name__ == "__main__":
    r = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(r, fh, indent=1)
    print(json.dumps(r, indent=1))
