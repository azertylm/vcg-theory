#!/usr/bin/env python3
"""Note V44, tour 16, volet A, étape 1 : puissance du test de R1 sur les naines isolées, sans aucune dispersion observée (section 32).

    python scripts/49_tour16_puissance_v44.py        # environ 1 min
Entrée : data/literature/lvdb_isolated_blind_v1.1.3.csv (dispersions retirées du fichier, seules les barres d'erreur y sont)
Sortie : results/tour16_puissance_v44.json

Baryons : étoiles (Plummer) et gaz (Plummer, taille tirée de la masse de HI). phi = 1 : QUMOND, champ externe uniforme incertain.
phi = 0 : halo NFW sans marées. Évidences en ln Z, sans paramètre commun entre galaxies.
"""
import csv
import importlib.util
import json
import math
import os
import sys

import numpy as np
import yaml
from numpy.polynomial.legendre import Legendre, leggauss
from scipy.interpolate import RectBivariateSpline
from scipy.linalg import solve_banded

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour16_puissance_v44.json")
_s = importlib.util.spec_from_file_location("andromede47", os.path.join(BASE, "scripts", "47_tour15_andromede_v44.py"))
T = importlib.util.module_from_spec(_s)
sys.modules["andromede47"] = T
_s.loader.exec_module(T)
N, K, C, P = T.N, T.K, T.C, T.P
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    R16 = yaml.safe_load(fh)["round16"]
I16, HI, PT = R16["isolated"], R16["hi_size"], R16["power_thresholds"]
UG, WU, TG, WT = T.UG[::2], T.WU[::2] / T.WU[::2].sum(), T.TG, T.WT
GG = np.linspace(-3, 3, 13)                       # deviates of log10 g_ext
WG = np.exp(-GG**2 / 2) / np.exp(-GG**2 / 2).sum()
SOBS = np.geomspace(0.1, 120, 1200)
NT = 400


def dwarfs(file):
    with open(os.path.join(BASE, file), encoding="utf-8") as f:
        rows = list(csv.DictReader(x for x in f if x[0] != "#"))
    out = {}
    for r in rows:
        mhi = 10 ** float(r["mass_HI"]) if r["mass_HI"] else 0.0
        g = max(C.FIELD, N.g_ext(C.V_MW, float(r["distance_gc"])), N.g_ext(T.V0, float(r["distance_m31"])))
        w = {"L": 10 ** (0.4 * (P["sun_mv"] - float(r["M_V"]))), "a": float(r["rhalf_sph_physical"]) * N.F.PC, "e": (float(r["vlos_sigma_em"]), float(r["vlos_sigma_ep"])),
             "mhi": mhi, "g": g, "a_gas": HI["rhalf_over_rhi"] * 0.5 * 10 ** (HI["a"] * math.log10(mhi) + HI["b"]) * N.KPC if mhi else None}
        if r.get("vlos_sigma"):
            w["s"] = float(r["vlos_sigma"])
        o = C.obj(r["name"], "isolated", C.UPS * w["L"], mhi, w["a"] / N.KPC, g)
        w.update({k: o[k] for k in ("f_hi", "ratio", "mbar", "rh_kpc", "g_ext")})
        w["phase"] = int(C.apply("R1", TH, [o])[0])
        w["gas"] = mhi > 0
        out[r["name"]] = w
    return out


with open(C.OUT, encoding="utf-8") as fh:
    TH = json.load(fh)["rules"]["R1"]["thresholds"]


def sigma1(parts, a, g_ext, law="mu2D_0.77", n=3000, lmax=6, nang=40):
    """Dispersion (km/s) of a Plummer tracer of scale a in the QUMOND field of several Plummer spheres [(mass, scale)] and a uniform field g_ext.

    Same equation as F.solve_plummer (script 32) without filter, the Newtonian field being a sum of Plummer spheres.
    """
    nu, ext, a0 = N.LAWS[law]
    ye, ne, _ = ext(g_ext, a0)
    ge = ye * a0
    t = np.linspace(math.log(1e-3), math.log(1e5), n)
    h, v = t[1] - t[0], np.exp(t)
    r = v * a
    u, w = leggauss(nang)
    s = np.sqrt(1 - u**2)
    gn = sum(m * N.F.GMSUN * r / (r**2 + b**2) ** 1.5 for m, b in parts)
    ar, at = -gn[:, None] + ge * u, np.broadcast_to(-ge * s, (n, nang))
    m = nu(np.maximum(np.hypot(ar, at) / a0, 2e-9)) - 1
    # l = 0 of div[(nu - 1) g_N]: only the radial flux matters, r^2 F_r averaged over angles
    flux = ((m * ar - (ne - 1) * ge * u) @ w) / 2
    f = r * gn - r * flux                          # r dPhi/dr = r (g_N + phantom), Gauss theorem for l = 0
    rho = 3 / (4 * math.pi * a**3) * (1 + (r / a) ** 2) ** -2.5
    y = 4 * math.pi * r**3 * rho * f
    return math.sqrt(float(np.sum(0.5 * (y[1:] + y[:-1])) * h) / 3) / 1e3


def grid1(w, law="mu2D_0.77"):
    """sigma(Upsilon, g_ext deviate) in phi = 1."""
    gx = np.linspace(-3, 3, 7)
    gas = [(1.33 * w["mhi"], w["a_gas"])] if w["mhi"] else []
    z = [[math.log(sigma1([(u * w["L"], w["a"])] + gas, w["a"], w["g"] * 10 ** (I16["g_ext_scatter_dex"] * x), law)) for x in gx] for u in N.UPS]
    return np.exp(RectBivariateSpline(np.log(N.UPS), gx, np.array(z), kx=3, ky=3)(UG, GG))


def gas_dispersion2(w):
    """sigma^2 (km/s)^2 added by the gas to a Plummer stellar tracer (Newtonian, virial theorem)."""
    if not w["mhi"]:
        return 0.0
    a, b = w["a"] / N.KPC, w["a_gas"] / N.KPC
    r = np.geomspace(1e-4, 1e3, 4000) * a
    rho = 3 / a**3 * r**3 * (1 + (r / a) ** 2) ** -2.5
    return float(np.trapezoid(rho * K.G * 1.33 * w["mhi"] * r**2 / (r * r + b * b) ** 1.5, np.log(r)) / 3)


def grid0(w, mode="published"):
    """sigma(Upsilon, halo-mass deviate, concentration deviate) in phi = 0 : stars, gas, NFW halo without tides."""
    return np.sqrt(T.halo_dispersion(w, mode)[::2, ::2, ::2] ** 2 + gas_dispersion2(w))


W0 = WU[:, None, None] * (WT[::2] / WT[::2].sum())[None, :, None] * (WT[::2] / WT[::2].sum())[None, None, :]
W1 = WU[:, None] * WG[None]


def evidence_curve(s, p, w):
    """ln Z as a function of the observed dispersion (grid SOBS), for the error bars of w."""
    s, p = s.ravel(), p.ravel()
    lo, hi = (np.sqrt(e**2 + (T.SA * s) ** 2) for e in w["e"])
    c = np.log(p) + 0.5 * math.log(2 / math.pi) - np.log(lo + hi)
    out = np.empty(len(SOBS))
    for i, x in enumerate(SOBS):
        y = c - 0.5 * ((x - s) / np.where(s > x, hi, lo)) ** 2
        m = y.max()
        out[i] = m + math.log(np.exp(y - m).sum())
    return out


def draw(rng, s, p, w, n):
    """n observed dispersions drawn from the model (parameters from the prior, then the split-normal likelihood)."""
    s = rng.choice(s.ravel(), n, p=p.ravel())
    lo, hi = (np.sqrt(e**2 + (T.SA * s) ** 2) for e in w["e"])
    z = np.abs(rng.standard_normal(n))
    return np.clip(np.where(rng.random(n) < lo / (lo + hi), s + z * lo, s - z * hi), 0.1, 120)


def models(W, mode="published", law="mu2D_0.77"):
    out = {}
    for k, w in W.items():
        s1, s0 = grid1(w, law), grid0(w, mode)
        out[k] = {"s": (s0, s1), "p": (W0, W1), "z": (evidence_curve(s0, W0, w), evidence_curve(s1, W1, w))}
    return out


def samples(W):
    main = [k for k in W if k not in I16["extended_only"]]
    return {"main": main, "extended": list(W), "never_seen": [k for k in main if k not in I16["seen_in_round15"]], "without_large_irregulars": [k for k in main if k not in I16["large_irregulars"]]}


def power(W, M, keys, seed=16):
    rng = np.random.default_rng(seed)
    n = PT["n_mock"]
    ph = {k: W[k]["phase"] for k in keys}
    out = {}
    d = {}
    for lab, truth in (("R1", ph), ("phi0", {k: 0 for k in keys}), ("phi1", {k: 1 for k in keys})):
        d[lab] = {}
        for k in keys:
            q = truth[k]
            x = np.log(draw(rng, M[k]["s"][q], M[k]["p"][q], W[k], n))
            d[lab][k] = np.interp(x, np.log(SOBS), M[k]["z"][1]) - np.interp(x, np.log(SOBS), M[k]["z"][0])   # ln Z(phi = 1) - ln Z(phi = 0)
    one, zero = [k for k in keys if ph[k]], [k for k in keys if not ph[k]]
    gas, dry = [k for k in keys if W[k]["gas"]], [k for k in keys if not W[k]["gas"]]
    tot = lambda t, s: sum((d[t][k] for k in s), np.zeros(n))  # noqa: E731
    vs0, vs1 = tot("R1", one), -tot("R1", zero)                 # R1 minus all phi = 0, R1 minus all phi = 1
    out["r1"] = float(np.mean(np.minimum(vs0, vs1) >= PT["delta_r1"]))
    out["gas"] = float(np.mean(tot("phi1", gas) >= PT["delta_gas"]))
    out["no_gas"] = float(np.mean(-tot("phi0", dry) >= PT["delta_no_gas"]))
    out["false_positive_phi0_true"] = float(np.mean(tot("phi0", one) >= PT["delta_false_positive"]))
    out["false_positive_phi1_true"] = float(np.mean(-tot("phi1", zero) >= PT["delta_false_positive"]))
    out["expected"] = {lab: {"mean": float(x.mean()), "std": float(x.std())} for lab, x in (("gas_phi1_true", tot("phi1", gas)), ("gas_phi0_true", tot("phi0", gas)), ("no_gas_phi0_true", -tot("phi0", dry)), ("no_gas_phi1_true", -tot("phi1", dry)))}
    out["n"] = {"gas": len(gas), "no_gas": len(dry), "phi1": len(one)}
    out["passes"] = bool(out["r1"] >= PT["r1"] and out["gas"] >= PT["gas"] and out["no_gas"] >= PT["no_gas"] and max(out["false_positive_phi0_true"], out["false_positive_phi1_true"]) <= PT["false_positive"])
    return out


def checks(W):
    """One Plummer sphere against the solver of round 10; isolated two-component sphere against g = nu(g_N / a0) g_N."""
    w = W["WLM"]
    m = 2 * w["L"]
    a = sigma1([(m, w["a"])], w["a"], w["g"]) / N.sigma(m, w["a"], w["g"]) - 1
    gas = (1.33 * w["mhi"], w["a_gas"])
    s = sigma1([(m, w["a"]), gas], w["a"], 1e-16)
    r = np.geomspace(1e-4, 1e4, 6000) * w["a"]
    g = sum(x * N.F.GMSUN * r / (r**2 + b**2) ** 1.5 for x, b in ((m, w["a"]), gas))
    y = 3 / w["a"] ** 3 * r**4 * (1 + (r / w["a"]) ** 2) ** -2.5 * g * N.NU2D(g / N.F.A0)
    return {"one_sphere_vs_script_32": a, "isolated_two_spheres_vs_algebraic": s / (math.sqrt(np.trapezoid(y, np.log(r)) / 3) / 1e3) - 1}


def main():
    W = dwarfs(I16["blind_file"])
    assert not any("s" in w for w in W.values())
    out = {"script": "scripts/49_tour16_puissance_v44.py", "thresholds_R1": TH, "checks": checks(W), "dwarfs": {}, "power": {}}
    j = int(np.abs(UG - math.log(C.UPS)).argmin())
    M = {m: models(W, m) for m in ("published", "0.4dex")}
    for k, w in W.items():
        s0, s1 = M["published"][k]["s"]
        q = lambda s, p: [float(x) for x in np.interp((0.16, 0.84), np.cumsum(p.ravel()[np.argsort(s.ravel())]), np.sort(s.ravel()))]  # noqa: E731
        out["dwarfs"][k] = {"gas": w["gas"], "phase_R1": w["phase"], "L_V": w["L"], "mbar": w["mbar"], "rh_kpc": w["rh_kpc"], "r_gas_kpc": w["a_gas"] / N.KPC if w["mhi"] else None, "f_hi": w["f_hi"], "ratio": w["ratio"], "err": w["e"],
                            "sigma_phi1": float(s1[j, 6]), "range_phi1": q(s1, W1), "sigma_phi0": float(s0[j, 10, 10]), "range_phi0": q(s0, W0)}
    for m in M:
        out["power"][m] = {s: power(W, M[m], keys) for s, keys in samples(W).items()}
    out["go"] = out["power"]["published"]["main"]["passes"]
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(o["checks"], o["go"])
    for k, v in o["dwarfs"].items():
        print(k, {a: (round(b, 4) if isinstance(b, float) and b < 1e4 else b) for a, b in v.items()})
    for m, v in o["power"].items():
        for s, x in v.items():
            print(m, s, json.dumps(x))
