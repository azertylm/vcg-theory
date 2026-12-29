#!/usr/bin/env python3
"""Round 45 (note V95), part C: gamma-ray bursts seen by two distant satellites (picolensing, lensing parallax).

Geometric optics (good above 1e19 g at 100 keV), uniform disc for the source, invented population of bursts tuned on published sizes.
Usage: python3 scripts/124_tour45_sursauts_v95.py checks | python3 scripts/124_tour45_sursauts_v95.py   (about 5 min)
"""
import json, math, os, sys
import numpy as np, yaml
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = yaml.safe_load(open(os.path.join(ROOT, "data/literature/paris_v44.yaml")))["round45"]["bursts"]
C, G, MPC, MSUN, RSUN = 2.99792458e10, 6.6743e-8, 3.0856776e24, 1.98847e33, 6.957e10
H, OM, ODM = D["cosmology"]["h"], D["cosmology"]["omega_m"], D["cosmology"]["omega_dm"]
RHO = 1.87834e-29 * H**2 * ODM                                               # comoving density of dark matter, g / cm3
ZG = np.linspace(0, 10, 4001)
_e = 1 / np.sqrt(OM * (1 + ZG) ** 3 + 1 - OM)
CHI = np.concatenate([[0], np.cumsum(0.5 * (_e[1:] + _e[:-1]) * np.diff(ZG))]) * C / (H * 1e7) * MPC


# ---- brightening of a uniform disc -------------------------------------------------------------------------------------
def disc(u, r, n=400):
    """exact one-dimensional integral on circles centred on the lens"""
    lo, hi = abs(r - u), r + u
    full = math.pi * (r - u) * math.sqrt((r - u) ** 2 + 4) if u < r else 0.0
    if u < 1e-12:
        return full / (math.pi * r * r)
    p = (np.arange(n) + 0.5) / n * math.pi - math.pi / 2; t = 0.5 * (hi + lo) + 0.5 * (hi - lo) * np.sin(p)
    a = np.arccos(np.clip((t * t + u * u - r * r) / (2 * t * u), -1, 1))
    return (full + np.sum((t * t + 2) / np.sqrt(t * t + 4) * 2 * a * np.cos(p)) * 0.5 * (hi - lo) * math.pi / n) / (math.pi * r * r)


LR = np.linspace(-2, 2.5, 136)                                               # log10 of the source radius in Einstein radii
QG = np.concatenate([1 - np.geomspace(1, 1e-3, 45), [1.0], 1 + np.geomspace(1e-3, 12, 110)])      # u / r inside the disc, 1 + u - r outside
_T = None


def table():
    global _T
    if _T is None:
        _T = np.array([[disc(max(q, 0) * 10**l if q <= 1 else 10**l + q - 1, 10**l) for q in QG] for l in LR])
    return _T


def mu(u, r):
    """interpolated ; a source under one hundredth of an Einstein radius is taken as 0.01"""
    r = np.clip(r, 10 ** LR[0], 10 ** LR[-1]); q = np.where(u <= r, u / r, 1 + u - r); T = table()
    a = (np.log10(r) - LR[0]) / (LR[1] - LR[0]); i = np.clip(a.astype(int), 0, len(LR) - 2); f = a - i
    j = np.clip(np.searchsorted(QG, q) - 1, 0, len(QG) - 2); g = np.clip((q - QG[j]) / (QG[j + 1] - QG[j]), 0, 1)
    v = (T[i, j] * (1 - g) + T[i, j + 1] * g) * (1 - f) + (T[i + 1, j] * (1 - g) + T[i + 1, j + 1] * g) * f
    return np.where(q > QG[-1], 1.0, v)


# ---- bursts ----------------------------------------------------------------------------------------------------------------
def bursts(n, seed=45):
    rng = np.random.default_rng(seed); lon = rng.random(n) < D["long"]["share"]; out = {}
    pick = lambda k: np.where(lon, D["long"][k], D["short"][k])
    out["t90"] = pick("t90_median_s") * 10 ** (pick("t90_dex") * rng.normal(size=n))
    out["z"] = np.clip(pick("z_median") * np.exp(pick("z_ln") * rng.normal(size=n)), *D["z_range"])
    out["variability"] = pick("variability_s") * 10 ** (D["variability_dex"] * rng.normal(size=n))                    # rest frame
    # A burst must trigger the detector to be in a catalogue. The first validation forgot it, and most short bursts were invisible. Long bursts
    # keep the flux of the protocol, never under the trigger level ; short bursts start at that level, with numbers falling as 1 / flux.
    d = D["detector"]; low = D["trigger"]["signal_to_noise"] * np.sqrt(d["background"] * d["background_area_cm2"] / out["t90"]) / d["area_cm2"]
    short = low * np.minimum(rng.random(n) ** (-1 / D["trigger"]["slope"]), D["trigger"]["max_ratio"])
    out["flux"] = np.where(lon, np.maximum(D["flux_median"] * 10 ** (D["flux_dex"] * rng.normal(size=n)), low), short)
    out["tilt"] = np.sqrt(1 - rng.random(n) ** 2); out["long"] = lon
    s = out["flux"] * d["area_cm2"] * out["t90"]; b = d["background"] * d["background_area_cm2"] * out["t90"]
    out["S"], out["B"], out["quality"] = s, b, s / np.sqrt(s + b)
    return out


def comoving_radius(g, size):
    """of the visible source, cm ; size: a number k (k c T90 / (1+z) across) or 'variability' (300 c dt)"""
    if size == "variability":
        return 0.5 * D["lorentz"] * C * g["variability"] * (1 + g["z"])
    return 0.5 * size * C * g["t90"]


def mean_depth(M, g, base_km, size, cal=0.0, ratio=None, noise=True, nl=20, nmc=400, seed=7):
    """mean number of detectable lenses per burst if black holes of mass M are all the dark matter"""
    rng = np.random.default_rng(seed); cs = np.interp(g["z"], ZG, CHI); x = (np.arange(nl) + 0.5) / nl; tot = np.zeros(len(cs))
    rs = comoving_radius(g, size); b = base_km * 1e5 * g["tilt"]; thr = D["detector"]["threshold"]
    for y in x:
        cl = y * cs; zl = np.interp(cl, CHI, ZG); te = np.sqrt(4 * G * M / C**2 * (1 + zl) * (cs - cl) / (cl * cs))
        r, d = rs / cs / te, b * (1 / cl - 1 / cs) / te; R = np.maximum(4.0, r + 2.5)
        u = R[:, None] * np.sqrt(rng.random((len(cs), nmc))); p = 2 * math.pi * rng.random((len(cs), nmc))
        v = np.sqrt(u**2 + d[:, None] ** 2 - 2 * u * d[:, None] * np.cos(p)); m1, m2 = mu(u, r[:, None] + 0 * u), mu(v, r[:, None] + 0 * u)
        if ratio is not None:
            ok = (m1 - m2) / (0.5 * (m1 + m2)) >= ratio
        else:
            S, B = g["S"][:, None], g["B"][:, None]
            ok = (m1 - m2) * S >= thr * np.sqrt(2 * B + (m1 + m2) * S + (cal * 0.5 * (m1 + m2) * S) ** 2)
        area = 2 * ok.mean(axis=1) * math.pi * R**2                          # either satellite may be the favoured one
        tot += area * (te * cl) ** 2 * RHO / M * cs / nl
    return tot


def optical_depth(zs, M=1e22, n=4000):
    cs = float(np.interp(zs, ZG, CHI)); cl = (np.arange(n) + 0.5) / n * cs; zl = np.interp(cl, CHI, ZG)
    te2 = 4 * G * M / C**2 * (1 + zl) * (cs - cl) / (cl * cs)
    return float(np.sum(math.pi * te2 * cl**2) * RHO / M * cs / n)


def projected_radius(M, zs, zl):
    cs, cl = np.interp(zs, ZG, CHI), np.interp(zl, ZG, CHI)
    return float(math.sqrt(4 * G * M / C**2 * (1 + zl) * cl * cs / (cs - cl)) / 1e5)


def crossing(masses, depth, n):
    """smallest mass where n bursts would bring three events"""
    v = np.log10(np.array(depth) * n / 3); i = np.where((v[:-1] < 0) & (v[1:] >= 0))[0]
    if v[0] >= 0:
        return float(masses[0])
    return float(10 ** (np.log10(masses[i[0]]) - v[i[0]] * (np.log10(masses[i[0] + 1]) - np.log10(masses[i[0]])) / (v[i[0] + 1] - v[i[0]]))) if len(i) else None


def checks():
    out = {"point_source": {"value": float(mu(np.array([1.0]), np.array([0.01]))[0]), "expected": 3 / math.sqrt(5)},
           "centre_of_a_disc": {"value": disc(0.0, 2.0), "expected": math.sqrt(2.0)},
           "edge_of_a_disc_against_brute_force": {}, "table_error": {}}
    rng = np.random.default_rng(1); r, u = 1.5, 1.4; q = r * np.sqrt(rng.random(4000000)); p = 2 * math.pi * rng.random(4000000); w = np.sqrt(u * u + q * q + 2 * u * q * np.cos(p))
    out["edge_of_a_disc_against_brute_force"] = {"value": disc(u, r), "brute_force": float(np.mean((w * w + 2) / (w * np.sqrt(w * w + 4))))}
    out["table_error"] = float(max(abs(mu(np.array([a]), np.array([b]))[0] / disc(a, b) - 1) for a, b in ((0.3, 0.7), (1.1, 0.33), (2.2, 5.0), (0.05, 0.021), (3.0, 2.95))))
    g = bursts(40000); s = C * g["t90"] / (1 + g["z"]) / RSUN
    out["sizes"] = {"below_rsun": float(np.mean(s <= 1)), "expected": D["size_check"]["below_rsun"], "below_tenth": float(np.mean(s <= 0.1)), "expected_tenth": D["size_check"]["below_tenth_rsun"], "median_flux_long": float(np.median(g["flux"][g["long"]])), "median_flux_short": float(np.median(g["flux"][~g["long"]])), "mean_radius_at_z1_rsun": float(np.mean(0.5 * C * g["t90"]) / 2 / RSUN * 2)}
    P, n = D["published"], D["published"]["number"]; g = bursts(1200); grid = np.geomspace(1e18, 1e21, 13)
    a = crossing(grid, [mean_depth(m, g, D["baselines_km"]["l2"], 1.0).mean() for m in grid], n)
    b = crossing(grid, [mean_depth(m, g, D["baselines_km"]["l2"], 10.0).mean() for m in grid], n)
    c = min(3 / (n * mean_depth(m, g, D["baselines_km"]["au"], 1.0).mean()) for m in (1e22, 3e22, 1e23, 3e23, 1e24))
    out["published_results"] = {"l2_k1_unity_msun": {"mine": a / MSUN, "published": P["l2_k1_unity_msun"]}, "l2_k10_unity_msun": {"mine": b / MSUN, "published": P["l2_k10_unity_msun"]}, "au_best_limit": {"mine": c, "published": P["au_best_limit"]}}
    out["accepted"] = all(1 / P["tolerance"] <= v["mine"] / v["published"] <= P["tolerance"] for v in out["published_results"].values())
    return out


def main():
    g = bursts(4000); q = np.quantile(g["quality"], 1 - D["bright"]["share"]); b = {k: v[g["quality"] >= q] for k, v in g.items()}; n = D["bright"]["number"]
    L, cal, E = D["baselines_km"]["l2"], D["detector"]["calibration"], D["existing"]; lab = [f"{m:g}" for m in D["masses_g"]]
    out = {"projected_radius_km_3e22": projected_radius(3e22, 1.5, 0.65), "optical_depth": {"z1": optical_depth(1.0), "z1.5": optical_depth(1.5)}, "events_300_bright": {}, "events_existing": {}}
    for s in D["sizes"] + ["variability"]:
        out["events_300_bright"][str(s)] = {l: float(n * mean_depth(m, b, L, s, cal).mean()) for l, m in zip(lab, D["masses_g"])}
        r = D["detector"]["threshold"] * math.hypot(E["calibration"], E["noise"])
        out["events_existing"][str(s)] = {l: float(E["number"] * mean_depth(m, g, E["baseline_km"], s, ratio=r).mean()) for l, m in zip(lab, D["masses_g"])}
    out["existing_needs_a_ratio_of"] = (2 + r) / (2 - r)
    return out


if __name__ == "__main__":
    ck = len(sys.argv) > 1 and sys.argv[1] == "checks"
    res = checks() if ck else main()
    json.dump(res, open(os.path.join(ROOT, "results", "tour45_sursauts_checks_v95.json" if ck else "tour45_sursauts_v95.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))
