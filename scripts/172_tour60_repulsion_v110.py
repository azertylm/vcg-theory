#!/usr/bin/env python3
"""Note V110, tour 60 : la répulsion qui tient un grand cœur superfluide laisse-t-elle naître les petites galaxies ?

    python scripts/172_tour60_repulsion_v110.py checks     # environ 20 s : cas connus
    python scripts/172_tour60_repulsion_v110.py jeune      # environ 3 min, épreuve A : petites structures à z = 3, répulsion constante, allumée tard, ou réglée par la température
    python scripts/172_tour60_repulsion_v110.py draco      # quelques secondes, épreuve B (pour information) : les galaxies naines
    python scripts/172_tour60_repulsion_v110.py pente      # environ 20 s, épreuve C : a0 dépend-il de la vitesse dans SPARC ?
Sorties : results/tour60_{controles,jeune,draco,pente}_v110.json.

Distances en kpc, vitesses en km/s, masses en Msun. Un champ complexe qui tourne, V = m^2 A^2 / 2 + g A^n / n, charge conservée : n = 4 donne P = K rho^2, n = 6 donne P = K rho^3.
"""
import json
import math
import os
import sys

import numpy as np
import yaml
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour60_{n}_v110.json")  # noqa: E731
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    _L = yaml.safe_load(fh)
P, LY = _L["round60"], _L["round50"]["lyman"]
G, C = 4.30091e-6, 299792.458                                            # kpc (km/s)^2 / Msun ; km/s
H100 = 100 / C                                                           # 1/Mpc, for h = 1 and c = 1
RHO = 277.5366                                                           # critical density for h = 1, Msun/kpc^3
OB, OC, OR, HH = 0.02237, 0.1200, 4.183e-5, 0.6736                       # Planck 2018, as in round 50
OL = HH**2 - OB - OC - OR
ZDEC, ZEQ = 1090.0, 3400.0
KSILK = 0.14                                                             # 1/Mpc, photons leak out of smaller waves before decoupling (Planck 2018: 0.1409)
OPAC = 4.52e-7                                                           # Thomson opacity today if all atoms were ionised, 1/Mpc ; it grows as a^-2


def rnd(x, n=5):
    if isinstance(x, dict):
        return {k: rnd(v, n) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [rnd(v, n) for v in x]
    return float(f"{x:.{n}g}") if isinstance(x, float) else x


def save(r, what):
    json.dump(rnd(json.loads(json.dumps(r, default=float))), open(RES(what), "w", encoding="utf-8"), indent=1, ensure_ascii=False)


# --- the repulsion ------------------------------------------------------------------------------------------------------------------------------------------------

def k_of_radius(r):
    """P = K rho^2: every ball in equilibrium has the same radius r = pi sqrt(K / (2 pi G)), whatever its mass."""
    return 2 * G * r**2 / math.pi


def k3_phonons(m2_alpha, a0):
    """P = K rho^3 of the one-field superfluid, K = 1 / (12 a0 Mpl (m^2/alpha)^3), a0 in 1e-10 m/s^2, as in round 57. Units (km/s)^2 / (Msun/kpc^3)^2."""
    hc, mpl, kpc, ms = 1.973269804e-7, 2.435e27, 3.0856776e19, 1.98892e30
    ev4 = ms / kpc**3 * 5.609589e35 * hc**3                              # 1 Msun/kpc^3 in eV^4
    return ev4**2 * C**2 / (12 * (a0 * 1e-10 * hc / 299792458.0**2) * mpl * m2_alpha**3)


SETTINGS = {"square_needed": (2, k_of_radius(P["square"]["needed_kpc"])), "square_mistele": (2, k_of_radius(P["square"]["mistele_kpc"])),
            "cube_round57": (3, k3_phonons(*P["cube"]["round57"])), "cube_authors": (3, k3_phonons(*P["cube"]["authors"]))}


class Dark:
    """Dark matter with a repulsion, acting only after z_on. Densities in units of h^2, c = 1."""
    def __init__(s, gamma, K, z_on=np.inf):
        s.g, s.a_on = gamma, 1 / (1 + z_on)
        s.K = K * RHO ** (gamma - 1) / C**2                               # P / c^2 = K rho^gamma

    def state(s, a):
        """rest density, energy density, pressure, squared sound speed."""
        n = OC / a**3
        if s.K == 0 or a < s.a_on:
            return n, n, 0.0, 0.0
        q = (4 if s.g == 2 else 3) * s.K                                  # the conserved charge is rho sqrt(1 + q rho^(gamma-1))
        if q * n ** (s.g - 1) < 1e-10:
            r = n
        elif s.g == 3:
            x = 4 * q * n * n
            r = math.sqrt(x / (1 + math.sqrt(1 + x)) / (2 * q))
        else:
            u = min(n, (n * n / q) ** (1 / 3))
            r = u * brentq(lambda v: 2 * math.log(v * u / n) + math.log1p(q * u * v), 0.5, 1.0000001, xtol=1e-14)
        w = s.K * r ** (s.g - 1)
        return r, r * (1 + (3 if s.g == 2 else 2) * w), r * w, s.g * w / (1 + 6 * w)


def growth(k, dark, z=3.0, kx=0.01):
    """Matter contrast at redshift z for the wave number k (1/Mpc), from deep in the radiation era. Conformal Newtonian gauge ; photons and neutrinos as one perfect fluid, baryons tied to it until decoupling."""
    def back(a):
        r, e, p, c2 = dark.state(a)
        rr = OR / a**4
        return rr, OB / a**3, e, p, c2, a * H100 * math.sqrt(rr + OB / a**3 + e + OL)

    def rhs(x, y, early):
        a = math.exp(x)
        rr, rb, e, p, c2, hh = back(a)
        phi, dr, tr, dc, tc, db, tb = y
        if not early:
            dr = tr = 0.0
        w = p / e
        dphi = -phi + 1.5 * H100**2 * a**2 * (4 / 3 * rr * tr + (e + p) * tc + rb * tb) / (k**2 * hh)      # d / d ln a
        d2 = k**2 * (dr / 4 + phi) / hh - 2 * k**2 * a**2 * (16 / 15) / (6 * OPAC) / hh * tr if early else 0.0      # the last term damps small waves (Silk)
        return [dphi, -4 / 3 * (tr / hh - 3 * dphi) if early else 0.0, d2,
                -(1 + w) * (tc / hh - 3 * dphi) - 3 * (c2 - w) * dc, -(1 - 3 * c2) * tc + (c2 / (1 + w) * dc + phi) * k**2 / hh,
                -((tr if early else tb) / hh - 3 * dphi), d2 if early else -tb + k**2 * phi / hh]
    ai = brentq(lambda a: k / back(a)[5] - kx, 1e-13, 1e-2, xtol=1e-18)
    _, _, e, p, _, hh = back(ai)
    t0 = 0.5 * k**2 / hh
    y = [1.0, -2.0, t0, -1.5 * (1 + p / e), t0, -1.5, t0]
    adec, aend = 1 / (1 + ZDEC), 1 / (1 + z)
    cuts = sorted({ai, adec, aend} | ({dark.a_on} if dark.K and ai < dark.a_on < aend else set()))
    for a, b in zip(cuts[:-1], cuts[1:]):
        s = solve_ivp(rhs, (math.log(a), math.log(b)), y, args=(b <= adec * (1 + 1e-12),), method="LSODA", rtol=1e-7, atol=1e-9)
        y = s.y[:, -1]
        if b == adec:
            y[5:] *= math.exp(-((k / KSILK) ** 2))
    return (OC * y[3] + OB * y[5]) / (OC + OB)


KP = LY["k_s_km"] * 100 * math.sqrt((OB + OC) * (1 + LY["z"]) ** 3 + OR * (1 + LY["z"]) ** 4 + OL) / (1 + LY["z"])    # pivot of DESI, 1/Mpc
_COLD = {}


def transfer(k, dark):
    """Contrast at z = 3 over cold dark matter."""
    if k not in _COLD:
        _COLD[k] = growth(k, Dark(2, 0.0))
    return growth(k, dark) / _COLD[k]


def lyman(dark):
    """Delta chi2 over cold dark matter on the amplitude and slope measured by DESI."""
    t = transfer(KP, dark)
    if not np.isfinite(t) or t < 0.05:
        return {"transfer": float(t), "delta_chi2": 1e3}
    lo, hi = transfer(KP / 1.05, dark), transfer(KP * 1.05, dark)
    sl = (math.log(abs(hi)) - math.log(abs(lo))) / (2 * math.log(1.05))
    c2 = lambda a, n: ((a - LY["delta2"]) / LY["delta2_err"]) ** 2 + ((n - LY["slope"]) / LY["slope_err"]) ** 2  # noqa: E731
    return {"transfer": float(t), "delta_chi2": float(min(1e3, c2(P["cold"][0] * t * t, P["cold"][1] + 2 * sl) - c2(*P["cold"])))}


def largest(gamma, z_on, lo, hi, f=1.0):
    """Largest K (log10) that keeps Delta chi2 under the limit ; f: pressure of an uncondensed cloud."""
    g = lambda x: lyman(Dark(gamma, f * 10**x, z_on))["delta_chi2"] - P["limit"]  # noqa: E731
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if g(mid) <= 0 else (lo, mid)
    return lo


def checks():
    """Known cases, before any result."""
    k = [0.002, KP]
    g = [growth(q, Dark(2, 0.0)) for q in k]
    gam = (OB + OC) / HH * math.exp(-OB / HH**2 * (1 + math.sqrt(2 * HH) * HH**2 / (OB + OC)))

    def bbks(q):
        q = q / HH / gam
        return math.log(1 + 2.34 * q) / (2.34 * q) * (1 + 3.89 * q + (16.1 * q) ** 2 + (5.46 * q) ** 3 + (6.71 * q) ** 4) ** -0.25
    out = {"pivot_1_mpc": KP, "cold_over_bbks": g[1] / g[0] * (k[0] / k[1]) ** 2 / (bbks(k[1]) / bbks(k[0]))}
    # matter only, a small pressure that fades: 1 - 0.3 x and 1 - 0.12 x, x = (k/kJ)^2 at the start
    def t(x, q):
        s = solve_ivp(lambda y, u: [u[1], -0.5 * u[1] + 1.5 * (1 - x * math.exp(-q * y)) * u[0]], (0, 8), [1, 1], rtol=1e-9, atol=1e-12)
        return s.y[0][-1] / math.exp(8)
    lo, hi = (abs(growth(q, Dark(2, 0.0))) for q in (KP / 1.05, KP * 1.05))
    out["cold_slope"] = [0.9649 - 4 + 2 * math.log(hi / lo) / (2 * math.log(1.05)), P["cold"][1]]
    out["small_pressure"] = {"square": [t(0.05, 2), 1 - 0.3 * 0.05], "cube": [t(0.05, 5), 1 - 0.12 * 0.05]}
    # the same small pressure inside the full code, switched on at z = 60 (baryons and dark energy play little): Delta T per unit of x
    for name, gamma, c in (("square", 2, 0.3), ("cube", 3, 0.12)):
        a = 1 / 61.0
        rho = OC / a**3 * RHO
        kj2 = lambda K: 4 * math.pi * G * (OB + OC) / a**3 * RHO / (gamma * K * rho ** (gamma - 1)) * a**2 * 1e6  # noqa: E731,B023
        K = 1.0
        K = 0.05 * kj2(K) * K / KP**2                                     # x = 0.05
        out["small_pressure"][name + "_full_code"] = [transfer(KP, Dark(gamma, K, 60.0)), 1 - c * 0.05 * OC / (OB + OC)]
    d = Dark(2, k_of_radius(5.0))
    r, e, p, _ = d.state(1 / (1 + ZEQ))
    out["ball_of_5_kpc_at_z_3400"] = p / r
    out["stiff_limits"] = {"square": Dark(2, 1e9).state(1e-6)[2] / Dark(2, 1e9).state(1e-6)[1], "cube": Dark(3, 1e9).state(1e-6)[2] / Dark(3, 1e9).state(1e-6)[1]}
    out["K"] = {k_: v[1] for k_, v in SETTINGS.items()}
    m = mock_slopes()
    out["mock_slopes"] = m
    back_ = {s: float(np.interp(np.mean(draw_slopes(float(s), 300, 77)), [m[q][0] for q in sorted(m, key=float)], sorted(map(float, m)))) for s in ("0.0", "0.5")}
    out["mock_slopes_after_correction"] = back_
    save(out, "controles")
    print(json.dumps(rnd(out), indent=1))


# --- test A: the young Universe -------------------------------------------------------------------------------------------------------------------------------------

def law(kappa, m):
    """Lambda in the cosmos over Lambda in a large galaxy, with Lambda = L0 / (1 + kappa x^(1/4)), x = T/Tc (equations 17 and 22 of Berezhiani and Khoury)."""
    q = P["law"]
    xg, xc = q["x_galaxy"] * m ** (8 / 3), q["x_cosmos"] * m ** (5 / 3)
    return (1 + kappa * xg ** q["exponent"]) / (1 + kappa * xc ** q["exponent"])


def young():
    out = {"constant": {}, "largest": {}, "switch_on": {}, "law": {}}
    for name, (gamma, K) in SETTINGS.items():
        out["constant"][name] = {start: lyman(Dark(gamma, K, z)) for start, z in (("full", np.inf), ("favourable", ZEQ))}
        print(name, rnd(out["constant"][name], 3), flush=True)
        # latest date at which the repulsion may appear
        g = lambda x: lyman(Dark(gamma, K, 10**x - 1))["delta_chi2"] - P["limit"]  # noqa: E731,B023
        lo, hi = math.log10(4.2), math.log10(1 + ZEQ)
        for _ in range(25):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if g(mid) <= 0 else (lo, mid)
        out["switch_on"][name] = 10**lo - 1
        save(out, "jeune")
    for gamma, ref, lo in ((2, SETTINGS["square_needed"][1], -12.0), (3, SETTINGS["cube_round57"][1], -40.0)):
        key = "square" if gamma == 2 else "cube"
        out["largest"][key] = {}
        for start, z in (("full", np.inf), ("favourable", ZEQ)):
            for state, f in (("condensed", 1.0), ("uncondensed", P["uncondensed"][key])):
                x = largest(gamma, z, lo, math.log10(ref) + 1, f)
                r = {"log10_K": x, "K_over_needed": 10**x / ref}
                if gamma == 2:
                    r["radius_kpc"] = math.pi * math.sqrt(10**x / (2 * math.pi * G))
                else:
                    r["lambda_ratio_needed"] = math.sqrt(ref / 10**x)
                out["largest"][key][f"{start}_{state}"] = r
                print(key, start, state, rnd(r, 3), flush=True)
        save(out, "jeune")
    q = P["law"]
    for name in ("cube_round57", "cube_authors"):
        K = SETTINGS[name][1]
        out["law"][name] = {}
        for m in q["m_ev"]:
            row = {"largest_possible_ratio": law(1e30, m), "published": {}, "scan": []}
            for start, z in (("full", np.inf), ("favourable", ZEQ)):
                row["published"][start] = {"ratio": law(q["kappa"], m), **lyman(Dark(3, K / law(q["kappa"], m) ** 2, z))}
            for lk in np.arange(q["scan_log10"][0], q["scan_log10"][1] + 0.01, 0.5):
                f = law(10**lk, m)
                row["scan"].append([float(lk), f, lyman(Dark(3, K / f**2))["delta_chi2"], lyman(Dark(3, K / f**2, ZEQ))["delta_chi2"]])
            row["best_full"], row["best_favourable"] = min(r[2] for r in row["scan"]), min(r[3] for r in row["scan"])
            out["law"][name][str(m)] = row
            print(name, m, rnd({k: v for k, v in row.items() if k != "scan"}, 3), flush=True)
            save(out, "jeune")
    return out


# --- test B: dwarf galaxies, for information ------------------------------------------------------------------------------------------------------------------------

def draco():
    d = P["draco"]
    m_half = 4 * d["sigma"] ** 2 * d["half_light_kpc"] / G                  # Wolf et al. 2010, inside 4/3 of the projected half-light radius
    rho = m_half / (4 / 3 * math.pi * (4 / 3 * d["half_light_kpc"]) ** 3)
    ev = lambda x, y: y[0]  # noqa: E731
    ev.terminal, ev.direction = True, -1
    s = solve_ivp(lambda x, y: [y[1], -max(y[0], 0) ** 0.5 - 2 * y[1] / x], (1e-6, 60), [1, 0], events=ev, rtol=1e-10, atol=1e-12)
    x1, d1 = s.t_events[0][0], -s.y_events[0][0][1]
    out = {"density_Msun_kpc3": rho, "mass_inside_Msun": m_half}
    for name, (gamma, K) in SETTINGS.items():
        if gamma == 2:
            r = math.pi * math.sqrt(K / (2 * math.pi * G))
            m = 4 * r**3 * rho / math.pi
        else:
            al = math.sqrt(1.5 * K * rho / (4 * math.pi * G))
            r, m = x1 * al, 4 * math.pi * al**3 * rho * x1**2 * d1
        out[name] = {"radius_kpc": r, "mass_needed_Msun": m, "sound_speed": math.sqrt(gamma * K * rho ** (gamma - 1))}
    save(out, "draco")
    print(json.dumps(rnd(out), indent=1))
    return out


# --- test C: does a0 depend on the speed of the galaxy? ------------------------------------------------------------------------------------------------------------

def sample():
    q, rows = P["slope"], []
    for line in open(os.path.join(BASE, "data", "SPARC_Lelli2016c.mrt"), encoding="utf-8"):
        p = line.split()
        if len(p) >= 18 and p[1].isdigit():
            try:
                rows.append([float(p[i]) for i in (2, 3, 5, 7, 13, 15, 17)])
            except ValueError:
                pass
    d, ed, inc, lum, hi, v, qual = np.array(rows).T
    k = (v > 0) & (inc >= q["inclination"]) & (qual <= q["quality"]) & (hi > 0)
    return {"lum": lum[k] * 1e9, "gas": q["helium"] * hi[k] * 1e9, "v": v[k], "ed": (ed / d)[k]}


def slope(logm, logv):
    """a0 ~ V^s and V^4 = G M a0 give log V = log M / (4 - s) + const."""
    return 4 - 1 / np.polyfit(logm, logv, 1)[0]


def draw_slopes(s, n, seed, ups=0.5):
    """Invented speeds: V^(4-s) ~ M, with the errors of SPARC (stars 0.11 dex, gas 0.04 dex, distance, 0.04 dex on the speed)."""
    t, g, out = sample(), np.random.default_rng(seed), []
    m = len(t["v"])
    for _ in range(n):                                                     # the distance errors are those of the catalogue, galaxy by galaxy
        true = ups * t["lum"] * 10 ** g.normal(0, 0.11, m) + t["gas"] * 10 ** g.normal(0, 0.04, m)
        dist = 10 ** g.normal(0, t["ed"] / math.log(10))
        out.append(slope(np.log10((ups * t["lum"] + t["gas"]) * dist**2), np.log10(true) / (4 - s) + g.normal(0, 0.04, m)))
    return np.array(out)


def mock_slopes(n=600, ups=0.5):
    return {str(s): [float(x.mean()), float(x.std())] for s in (-0.25, 0.0, 0.25, 0.5, 0.75) for x in [draw_slopes(s, n, 60, ups)]}


def slopes():
    t, q = sample(), P["slope"]
    out = {"galaxies": len(t["v"]), "by_upsilon": {}}
    g = np.random.default_rng(601)
    for ups in q["upsilon"]:
        m = mock_slopes(ups=ups)
        x, y = [m[k][0] for k in m], [float(k) for k in m]
        lm, lv = np.log10(ups * t["lum"] + t["gas"]), np.log10(t["v"])
        raw = float(slope(lm, lv))
        boot = []
        for _ in range(1000):
            i = g.integers(0, len(lm), len(lm))
            boot.append(slope(lm[i], lv[i]))
        fit = np.polyfit(lm, lv, 1)
        c = float(np.interp(raw, x, y))
        e = max(float(np.std(boot)), float(np.interp(raw, x, [m[k][1] for k in m])))
        out["by_upsilon"][str(ups)] = {"raw": raw, "corrected": c, "error": e, "error_bootstrap": float(np.std(boot)), "scatter_log_v": float(np.std(lv - np.polyval(fit, lm))), "upper_95": c + 1.64 * e, "law_rejected": bool(c + 1.64 * e < q["lowest"])}
    out["published_slope_3.85_gives"] = 4 - 3.85
    out["law_from_halo_mass"] = {f"{b:.2f}": 4 * b / (6 + b) for b in (2 / 3, 1 / 1.08, 1.0)}       # halo mass ~ (mass of atoms)^b, a0 ~ halo mass^(1/6)
    save(out, "pente")
    print(json.dumps(rnd(out), indent=1))
    return out


if __name__ == "__main__":
    {"checks": checks, "jeune": young, "draco": draco, "pente": slopes}[sys.argv[1]]()
