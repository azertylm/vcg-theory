#!/usr/bin/env python3
"""Note V44, tour 16, volet B : les 34 satellites d'Andromède, halo NFW avec marées dans phi = 0 (section 32).

    python scripts/51_tour16_marees_v44.py        # environ 1 min
Sortie : results/tour16_marees_v44.json. Évidences en ln Z.

Traces de Penarrubia et al. (2010), fraction de masse liée tirée de Han et al. (2016), intégrée dans l'évidence.
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour16_marees_v44.json")
_s = importlib.util.spec_from_file_location("puissance49", os.path.join(BASE, "scripts", "49_tour16_puissance_v44.py"))
Q = importlib.util.module_from_spec(_s)
sys.modules["puissance49"] = Q
_s.loader.exec_module(Q)
T, K, N = Q.T, Q.K, Q.N
R = Q.R16["tides"]
UG, WU, TG = Q.UG, Q.WU, T.TG[::2]
WT = T.WT[::2] / T.WT[::2].sum()
PU = T.PU[::2]
NX = 41
fN = lambda x: np.log1p(x) - x / (1 + x)  # noqa: E731


def track(x, p):
    return 2 ** p[0] * x ** p[1] / (1 + x) ** p[0]


def profile(beta, gamma):
    """Shape of a (1, beta, gamma) profile: x_max = r_max / r_s and h(q) = <r dPhi/dr>_Plummer / (3 V_max^2) for q = a / r_max."""
    y = np.geomspace(1e-7, 1e7, 20001)
    t = np.log(y)
    d = y ** (3 - gamma) * (1 + y) ** (gamma - beta)
    m = np.concatenate([[0], np.cumsum(0.5 * (d[1:] + d[:-1]) * np.diff(t))]) + d[0] / (3 - gamma)
    v2 = m / y
    i = int(v2.argmax())
    q = np.geomspace(1e-4, 1e4, 400)
    u = np.geomspace(1e-4, 200, 3000)
    rho = 3 * u**3 * (1 + u * u) ** -2.5
    h = [np.trapezoid(rho * np.interp(np.log(u * k * y[i]), t, v2 / v2[i]), np.log(u)) / 3 for k in q]
    return float(y[i]), lambda z: np.exp(np.interp(np.log(z), np.log(q), np.log(h)))


NFW, CUSP5 = profile(3, 1), profile(5, 1)
CORE3, CORE5 = profile(3, 0), profile(5, 0)


def halo0(lm, tc):
    """V_max and r_max (km/s, kpc) of the untouched NFW halo."""
    m = 10**lm
    r200 = (3 * m / (800 * math.pi * K.RHOC)) ** (1 / 3)
    c = 10 ** (K.DM["a"] + K.DM["b"] * (lm + math.log10(K.H0 / 100) - 12) + T.SC * tc)
    xm = NFW[0]
    return np.sqrt(K.G * m / r200 * c / xm * fN(xm) / fN(c)), xm * r200 / c


def r200(m):
    return (3 * m / (800 * math.pi * K.RHOC)) ** (1 / 3)


def bound_prior(d, m31):
    """Grid of ln x, weights, and penalty (chi2) of the log-normal prior truncated at x = 1."""
    b = R["bound_fraction"]
    med = math.log(b["median_at_r200"]) + b["slope"] * math.log(d / r200(m31))
    lo, hi = med - 4 * b["sigma_ln"], min(0.0, med + 4 * b["sigma_ln"])
    g = np.linspace(lo, hi, NX)
    c = ((g - med) / b["sigma_ln"]) ** 2
    w = np.exp(-c / 2)
    w[[0, -1]] *= 0.5
    w /= w.sum()
    return g, w, c - c.min()


def grid(w, m31, kind="cusp", mode="published"):
    """sigma(Upsilon, halo mass, concentration, ln x) in phi = 0 with tides."""
    a = w["a"] / N.KPC
    ls = np.log10(np.exp(UG) * w["L"])
    if mode == "published":
        g = np.linspace(ls.min() - 0.7, ls.max() + 0.7, 80)
        lm = np.interp(ls[:, None] + T.SM * TG[None], g, [K.log_m200(x) for x in g])
    else:
        lm = np.array([K.log_m200(x) for x in ls])[:, None] + 0.4 * TG[None]
    v, r = halo0(lm[:, :, None], TG[None, None, :])
    lx, wx, cx = bound_prior(w["d"], m31)
    x = np.exp(lx)
    tv, tr = track(x, R["tracks"][kind]["vmax"]), track(x, R["tracks"][kind]["rmax"])
    v, r = v[..., None] * tv, r[..., None] * tr
    p3, p5 = (NFW, CUSP5) if kind == "cusp" else (CORE3, CORE5)
    q = a / r
    s2 = v**2 * np.where(x > R["outer_slope_5_below"], p3[1](q), p5[1](q))
    rr = np.geomspace(1e-4, 200, 3000) * a
    rho = 3 / a**3 * rr**3 * (1 + (rr / a) ** 2) ** -2.5
    st = np.trapezoid(rho * K.G * rr**2 / (rr * rr + a * a) ** 1.5, np.log(rr)) / 3
    p = WU[:, None, None, None] * WT[None, :, None, None] * WT[None, None, :, None] * wx
    c = PU[:, None, None, None] + (TG**2)[None, :, None, None] + (TG**2)[None, None, :, None] + cx
    return np.sqrt(s2 + st * (np.exp(UG) * w["L"])[:, None, None, None]), p, c, (lx, wx)


def score(w, m31, kind="cusp", mode="published"):
    s, p, c, (lx, wx) = grid(w, m31, kind, mode)
    e = np.where(s > w["s"], w["e"][1], w["e"][0])
    j, m = int(np.abs(UG - math.log(Q.C.UPS)).argmin()), len(TG) // 2
    i = int(np.searchsorted(np.cumsum(wx), 0.5))
    return {"lnZ": math.log(float((np.exp(T.lnlike(s, w)) * p).sum())), "tension": math.sqrt(float(((w["s"] - s) ** 2 / (e**2 + (T.SA * s) ** 2) + c).min())),
            "sigma_nominal": float(s[j, m, m, i]), "x_median": float(np.exp(lx[i]))}


def self_check(W, m31, n=1000, seed=16):
    """Added after the first results: sum of ln Z of the data against systems drawn from the tidal model itself."""
    rng = np.random.default_rng(seed)
    data, mock = 0.0, np.zeros(n)
    for w in W.values():
        s, p, _, _ = grid(w, m31)
        h, b = np.histogram(np.log(s.ravel()), 400, weights=p.ravel())
        s1 = np.exp(0.5 * (b[1:] + b[:-1]))[h > 0]
        h = h[h > 0] / h.sum()
        z = Q.evidence_curve(s1, h, w)
        data += float(np.interp(math.log(w["s"]), np.log(Q.SOBS), z))
        mock += np.interp(np.log(Q.draw(rng, s1, h, w, n)), np.log(Q.SOBS), z)
    return {"lnZ_data": data, "lnZ_mock_mean": float(mock.mean()), "lnZ_mock_std": float(mock.std()), "fraction_of_mocks_below_data": float(np.mean(mock <= data)), "n": n}


def main():
    W, _ = T.satellites()
    ref = json.load(open(T.OUT, encoding="utf-8"))
    m0 = float(R["m31_m200"])
    bare = {m: {k: T.phase0(w, m) for k, w in W.items()} for m in ("published", "0.4dex")}
    lnz1 = {m: -0.5 * (ref["evidence"]["all_phi0"][m] + ref["evidence"]["all_phi1_minus_all_phi0"]["mu2D_0.77"][m]) for m in bare}
    w = W["andromeda_5"] if "andromeda_5" in W else next(iter(W.values()))
    v, r = halo0(9.5, 0.0)
    a = w["a"] / N.KPC
    direct = np.geomspace(1e-4, 200, 3000) * a
    rho = 3 / a**3 * direct**3 * (1 + (direct / a) ** 2) ** -2.5
    out = {"script": "scripts/51_tour16_marees_v44.py", "r200_m31_kpc": r200(m0), "checks": {"nfw_xmax": NFW[0], "beta5_xmax": CUSP5[0], "beta5_xmax_published": 1 / (2 / 3 + math.sqrt(7) / 3),
           "nfw_dispersion_vs_script_42": float(v**2 * NFW[1](a / r) / (np.trapezoid(rho * K.G * K.m_nfw(direct, 9.5) / direct, np.log(direct)) / 3) - 1)}, "variants": {}}
    for lab, args in (("main", (m0,)), ("m31_1.0e12", (float(R["m31_m200_variants"][0]),)), ("m31_2.5e12", (float(R["m31_m200_variants"][1]),)), ("core", (m0, "core")), ("0.4dex", (m0, "cusp", "0.4dex"))):
        s = {k: score(x, *args) for k, x in W.items()}
        md = "0.4dex" if lab == "0.4dex" else "published"
        z = sum(v["lnZ"] for v in s.values())
        out["variants"][lab] = {"chi2_per_n": sum(v["tension"] ** 2 for v in s.values()) / len(s), "n_overestimated": sum(v["sigma_nominal"] > W[k]["s"] for k, v in s.items()), "n_above_3sigma": sum(v["tension"] >= 3 for v in s.values()),
                                "gain_vs_bare": z - sum(bare[md][k]["lnZ"] for k in W), "minus_phi1": z - lnz1[md]}
        if lab == "main":
            out["satellites"] = {W[k]["name"]: {"sigma_obs": W[k]["s"], "d_m31": W[k]["d"], "sigma_bare": bare["published"][k]["sigma_nominal"], "tension_bare": bare["published"][k]["tension"], **v} for k, v in s.items()}
        if lab == "core":
            for k, v in s.items():
                out["satellites"][W[k]["name"]]["sigma_core"], out["satellites"][W[k]["name"]]["tension_core"] = v["sigma_nominal"], v["tension"]
    out["self_check"] = self_check(W, m0)
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(o["r200_m31_kpc"], o["checks"])
    for k, v in o["satellites"].items():
        print(f"{k[:20]:20s} d {v['d_m31']:.0f} obs {v['sigma_obs']} nu {v['sigma_bare']:.1f} ({v['tension_bare']:.1f}) marées {v['sigma_nominal']:.1f} ({v['tension']:.1f}) x {v['x_median']:.2f} coeur {v['sigma_core']:.1f} ({v['tension_core']:.1f})")
    for k, v in o["variants"].items():
        print(k, v)
    print(o["self_check"])
