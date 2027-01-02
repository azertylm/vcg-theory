#!/usr/bin/env python3
"""Note V111, tour 61 : une répulsion qui s'éteint dans le froid garde-t-elle une entropie positive dans les cœurs des galaxies ?

    python scripts/174_tour61_entropie_v111.py checks    # quelques secondes : cas connus
    python scripts/174_tour61_entropie_v111.py sparc     # quelques secondes : balayage en p et en masse sur les galaxies SPARC
    python scripts/174_tour61_entropie_v111.py jeune     # quelques secondes : l'entropie dans l'Univers jeune
    python scripts/174_tour61_entropie_v111.py verdict   # applique les règles écrites d'avance
    python scripts/174_tour61_entropie_v111.py relecture # quelques secondes : points demandés par le second agent après le résultat
Sorties : results/tour61_{controles,sparc,jeune,verdict,relecture}_v111.json. Hors audit.

P = K rho^3 avec K proportionnel à (T/Tc)^(2p), et Tc proportionnel à rho^(2/3). Energie libre par particule f = P / (n (2 - 4p/3)), donc
s = 1,284 (T/Tc)^(3/2) - p / (1 - 2p/3) P / (rho sigma^2). Distances en kpc, vitesses en km/s, masses en Msun, masse des particules en eV.
"""
import glob
import json
import math
import os
import sys

import numpy as np
import yaml
from scipy.integrate import quad, solve_ivp
from scipy.special import zeta

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour61_{n}_v111.json")  # noqa: E731
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    P = yaml.safe_load(fh)["round61"]
G, C = 4.30091e-6, 299792.458
EV4 = 1.98892e30 / 3.0856776e19**3 * 5.609589e35 * 1.973269804e-7**3      # 1 Msun/kpc^3 in eV^4
S0 = 2.5 * zeta(2.5) / zeta(1.5)                                          # entropy per particle of an ideal Bose gas at Tc


def rnd(x, n=5):
    if isinstance(x, dict):
        return {k: rnd(v, n) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [rnd(v, n) for v in x]
    return float(f"{x:.{n}g}") if isinstance(x, float) else x


def save(r, what):
    r = json.loads(json.dumps(r, default=float))
    json.dump(rnd(r), open(RES(what), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(rnd(r, 4), indent=1)[:3500])


def warmth(m, s2, rho):
    """T / Tc of an ideal Bose gas: k T = m sigma^2, k Tc = 2 pi / m (n / zeta(3/2))^(2/3)."""
    return s2 / C**2 * m ** (8 / 3) * zeta(1.5) ** (2 / 3) / (2 * math.pi * (rho * EV4) ** (2 / 3))


def repulsion_entropy(p):
    """Minus the entropy per particle of the repulsion, in units of P / (n T)."""
    return p / (1 - 2 * p / 3)


def galaxies():
    """Dark mass inside the last measured point, its radius and speed (stars at 0.5 and 0.7 solar units)."""
    q, out = P["stars"], []
    for f in sorted(glob.glob(os.path.join(BASE, "data", "sparc", "*_rotmod.dat"))):
        d = np.atleast_2d(np.loadtxt(f))
        r, v = d[-1, 0], float(np.mean(d[-3:, 1]))
        vb2 = d[-1, 3] * abs(d[-1, 3]) + q["disk"] * d[-1, 4] ** 2 + q["bulge"] * d[-1, 5] ** 2
        if v**2 > vb2:
            out.append([r, v, (v**2 - vb2) * r / G])
    return np.array(out).T


def factor(p, local):
    """Weight of P / (rho sigma^2) in the entropy: Tc follows the local density, or is that of the whole halo."""
    return repulsion_entropy(p) if local else p


def table(p, m, local, warmest=None):
    """For every galaxy: T/Tc at the mean density of the core, and entropy per particle averaged over the core (a ball in equilibrium that ends at the last point).
    The temperature is the highest allowed: that of the halo, or the one that leaves half of the core condensed."""
    r, v, md = galaxies()
    n = 1 / (2 - 4 * p / 3) if local else 0.5                             # polytropic index
    mean = md / (4 / 3 * math.pi * r**3)
    s2 = np.minimum(v**2 / 2, (warmest or P["warmest"]) / warmth(m, 1.0, mean))
    x = warmth(m, s2, mean)
    return x, S0 * x**1.5 - factor(p, local) * G * md / (r * (5 - n)) / s2


def checks():
    # the formula of the entropy against a numerical derivative of the free energy
    p, a = 0.343, 3 - 4 * 0.343 / 3
    f = lambda n, t: t ** (2 * p) * n ** (a - 1) / (a - 1)                # free energy per particle for P = t^(2p) n^a
    h = 1e-5
    num = -(f(1, 1 + h) - f(1, 1 - h)) / (2 * h)
    # ideal Bose gas at Tc: entropy from its energy, s = 5/3 e / T
    g = lambda s: quad(lambda y: y ** (s - 1) / math.expm1(y), 0, 60)[0] / math.gamma(s)  # noqa: E731
    # virial theorem of a polytrope: integral of P dV = G M^2 / (R (5 - n)), here n = 1/2
    ev = lambda x, y: y[0]  # noqa: E731
    ev.terminal = True
    s = solve_ivp(lambda x, y: [y[1], -max(y[0], 0) ** 0.5 - 2 * y[1] / x, x**2 * max(y[0], 0) ** 1.5], (1e-6, 10), [1, 0, 0], events=ev, rtol=1e-11, atol=1e-13)
    xi, d, i = s.t[-1], -s.y[1][-1], s.y[2][-1]
    w = i / 1.5 / (xi**2 * d) / (xi * d)                                  # (P/rho averaged over the mass) / (G M / R) ; P/rho = 4 pi G a^2 rho_c^... / (n+1)
    save({"entropy_formula": [num, -repulsion_entropy(p)], "bose_at_Tc": [2.5 * g(2.5) / g(1.5), S0], "virial_half_index": [w, 1 / 4.5],
          "warmth_of_a_1e12_halo_at_1_eV": warmth(1.0, (10 * G * 0.07 * 1e12) ** (2 / 3) / 2, 200 * 136.0), "galaxies": int(galaxies().shape[1])}, "controles")


def sparc():
    q = P["scan"]
    ms = np.geomspace(*q["m_ev"], q["steps"])
    out = {}
    for p in q["p"]:
        row = {}
        for local in (True, False):
            sh = np.array([np.mean(table(p, m, local)[1] >= 0) for m in ms])
            i = int(np.argmax(sh))
            row["local_Tc" if local else "halo_Tc"] = {"best_share": float(sh[i]), "at_m_ev": float(ms[i]), "share_by_mass": {f"{m:g}": float(np.interp(math.log(m), np.log(ms), sh)) for m in q["show_m_ev"]}}
        out[str(p)] = row
    save(out, "sparc")
    return out


def young():
    """Entropy per particle of dark matter in the young Universe, T/Tc = 1e-28 (m/eV)^(5/3), with the weakest repulsion that still covers SPARC."""
    q = P["young"]
    with open(os.path.join(BASE, "results", "tour60_controles_v110.json"), encoding="utf-8") as fh:
        k = P["weakest_K_over_round57"] * json.load(fh)["K"]["cube_round57"]
    with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
        xc1 = yaml.safe_load(fh)["round60"]["law"]["x_cosmos"]

    def s(p, m, z, local=False):
        rho = 0.12 * 277.5366 * (1 + z) ** 3
        xg, xc = warmth(m, (10 * G * 0.07 * 1e12) ** (2 / 3) / 2, 200 * 136.0), xc1 * m ** (5 / 3)
        return S0 * xc**1.5 - factor(p, local) * k * (xc / xg) ** (2 * p) * rho**2 / (xc / warmth(m, 1.0, rho))
    best = lambda p, z, local=False: max(s(p, m, z, local) for m in q["m_ev"])  # noqa: E731
    lo, hi = 0.25, 1.24
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if best(mid, q["z"]) < q["limit"] else (lo, mid)
    out = {"p_limit": lo, "entropy": {str(p): {f"z{z:g}": best(p, z) for z in (24.0, q["z"], 15000.0)} for p in P["scan"]["p"]}}
    save(out, "jeune")
    return out


def verdict():
    with open(RES("jeune"), encoding="utf-8") as fh:
        y = json.load(fh)
    with open(RES("sparc"), encoding="utf-8") as fh:
        g = json.load(fh)
    out = {}
    for p in P["scan"]["p"]:
        e1 = y["entropy"][str(p)][f"z{P['young']['z']:g}"] < P["young"]["limit"]
        e2 = max(v["best_share"] for v in g[str(p)].values())
        out[str(p)] = {"fails_young_universe": e1, "best_share_sparc": e2, "closed": bool(e1 or e2 < P["pass_share"])}
    out["published_law"] = "impossible" if out[str(P["p_published"])]["fails_young_universe"] else "possible"
    out["verdict"] = "fermée" if all(v["closed"] for k, v in out.items() if k[0].isdigit() and float(k) >= P["p_young"]) else "ouverte"
    save(out, "verdict")
    return out


def review():
    """Asked by the second agent after the result: the same tolerance in galaxies, the pressure of the gas that is not condensed, a bound for any law that vanishes when cold, and the time needed to reach equilibrium."""
    q, r = P["scan"], galaxies()
    ms = np.geomspace(*q["m_ev"], q["steps"])
    rad, v, md = r
    mean, e0 = md / (4 / 3 * math.pi * rad**3), zeta(2.5) / zeta(1.5)      # e0 x^(3/2): pressure of the ideal gas below Tc, in units of n T
    out = {"share_by_p": {}}
    for p in q["p"]:
        row = {"tolerance_-1": 0.0, "strict_with_gas_pressure": 0.0}
        for local in (True, False):
            n = 1 / (2 - 4 * p / 3) if local else 0.5
            for m in ms:
                x, s = table(p, m, local)
                s2 = np.minimum(v**2 / 2, P["warmest"] / warmth(m, 1.0, mean))
                w = np.maximum(G * md / (rad * (5 - n)) / s2 - e0 * x**1.5, 0)
                row["tolerance_-1"] = max(row["tolerance_-1"], float(np.mean(s >= -1)))
                row["strict_with_gas_pressure"] = max(row["strict_with_gas_pressure"], float(np.mean(S0 * x**1.5 >= factor(p, local) * w)))
        out["share_by_p"][str(p)] = row
    best = {"any_law_zero_when_cold": 0.0, "any_law_zero_when_cold_with_gas_pressure": 0.0}
    for m in ms:                                                          # F(T) <= F(0): P / (2 n) <= e0 x^(3/2) T for P ~ rho^3
        s2 = np.minimum(v**2 / 2, P["warmest"] / warmth(m, 1.0, mean))
        x = warmth(m, s2, mean)
        w = G * md / (rad * 4.5) / s2
        best["any_law_zero_when_cold"] = max(best["any_law_zero_when_cold"], float(np.mean(w <= 2 * e0 * x**1.5)))
        best["any_law_zero_when_cold_with_gas_pressure"] = max(best["any_law_zero_when_cold_with_gas_pressure"], float(np.mean(w - e0 * x**1.5 <= 2 * e0 * x**1.5)))
    out.update(best)
    rho = 0.12 * 277.5366 * (1 + P["young"]["z"]) ** 3                     # time hbar / k T at z = 3400 for a particle of 1 eV, against the age of the Universe then
    kt = 1e-28 * 2 * math.pi * (rho * EV4 / zeta(1.5)) ** (2 / 3)
    age = quad(lambda a: 1 / (a * 67.36 / 977.8 * math.sqrt(0.315 * a**-3 + 9.2e-5 * a**-4 + 0.685)), 1e-9, 1 / (1 + P["young"]["z"]))[0] * 1e9
    out["young_universe_clock"] = {"kT_eV": kt, "hbar_over_kT_years": 6.582e-16 / kt / 3.156e7, "age_years": age}
    save(out, "relecture")
    return out


if __name__ == "__main__":
    {"relecture": review, "checks": checks, "sparc": sparc, "jeune": young, "verdict": verdict}[sys.argv[1]]()
