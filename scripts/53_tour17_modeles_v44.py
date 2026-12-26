#!/usr/bin/env python3
"""Note V44, tour 17, étape 1 : les deux modèles et leurs témoins, sans aucune dispersion observée (section 34).

    python scripts/53_tour17_modeles_v44.py        # environ 2 min
Entrée : data/literature/lvdb_mw_satellites_blind_v1.1.3.csv (dispersions retirées du fichier, seules les barres d'erreur y sont)
Sortie : results/tour17_temoins_v44.json

A : halo de Moster et al. (2013) et Dutton et Maccio (2014), forme de Di Cintio et al. (2014), marées de Penarrubia et al. (2010) et Han et al. (2016).
B : mu_2D en QUMOND avec le champ externe de la Voie lactée (vitesse commune). Évidences en ln Z.
"""
import csv
import importlib.util
import json
import math
import os
import sys

import numpy as np
import yaml
from scipy.special import hyp2f1

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour17_temoins_v44.json")
_s = importlib.util.spec_from_file_location("marees51", os.path.join(BASE, "scripts", "51_tour16_marees_v44.py"))
M5 = importlib.util.module_from_spec(_s)
sys.modules["marees51"] = M5
_s.loader.exec_module(M5)
Q, T, K, N, P = M5.Q, M5.T, M5.K, M5.N, M5.Q.P
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    LIT = yaml.safe_load(fh)
R17, DC = LIT["round17"], LIT["dc14"]
UG, WU, TG, WT, PU = M5.UG, M5.WU, M5.TG, M5.WT, M5.PU
VG = T.VG
V0, SV = P["v_mw_kms"]
PV = ((VG - V0) / SV) ** 2
WV = np.exp(-PV / 2) / np.exp(-PV / 2).sum()
OM = 0.3175                                       # Planck cosmology of Dutton and Maccio (2014)
DVIR = 18 * math.pi**2 + 82 * (OM - 1) - 39 * (OM - 1) ** 2
XG = np.linspace(DC["x_min"], DC["x_max"], 57)
QG = np.geomspace(1e-4, 1e4, 300)
fN = M5.fN


def satellites(file, log_lv, limits=False):
    with open(os.path.join(BASE, file), encoding="utf-8") as f:
        rows = list(csv.DictReader(x for x in f if x[0] != "#"))
    out = {}
    for r in rows:
        ll = 0.4 * (P["sun_mv"] - float(r["M_V"]))
        ul = not r["vlos_sigma_em"]
        if ll < log_lv - 1e-9 or (ul and not limits):
            continue
        w = {"name": r["name"], "L": 10**ll, "a": float(r["rhalf_sph_physical"]) * N.F.PC, "d": float(r["distance_gc"]), "e": None if ul else (float(r["vlos_sigma_em"]), float(r["vlos_sigma_ep"]))}
        if r.get("vlos_sigma"):
            w["s"] = float(r["vlos_sigma"])
        if ul and r.get("vlos_sigma_ul"):
            w["ul"] = float(r["vlos_sigma_ul"])
        out[r["name"]] = w
    return out


# ------------------------------------------------------------------ model A
def dc14_shape(x):
    """Di Cintio et al. (2014) ; NFW at and below X = -4.1."""
    if x <= DC["x_min"]:
        return 1.0, 3.0, 1.0
    u, v = 10 ** (x + 2.33), 10 ** (x + 2.56)
    return 2.94 - math.log10(u**-1.08 + u**2.29), 4.23 + 1.34 * x + 0.26 * x * x, -0.06 + math.log10(v**-0.68 + v)


def enclosed(y, a, b, g):
    p = (3 - g) / a
    return y ** (3 - g) / (3 - g) * hyp2f1((b - g) / a, p, 1 + p, -(y**a))


def shape_table(a, b, g):
    """x_max = r_max / r_s, F(x_max), and ln h(a_plummer / r_max) (see profile() of script 51)."""
    y = np.geomspace(1e-7, 1e7, 8001)
    t = np.log(y)
    d = y ** (3 - g) * (1 + y**a) ** (-(b - g) / a)
    m = np.concatenate([[0], np.cumsum(0.5 * (d[1:] + d[:-1]) * np.diff(t))]) + d[0] / (3 - g)
    v2 = m / y
    i = int(v2.argmax())
    u = np.geomspace(1e-4, 200, 1500)
    rho = 3 * u**3 * (1 + u * u) ** -2.5
    h = np.trapezoid(rho * np.interp(np.log(u[None] * QG[:, None] * y[i]), t, v2 / v2[i]), np.log(u), axis=1) / 3
    return float(y[i]), float(m[i]), np.log(h)


SH = np.array([dc14_shape(x) for x in XG])
T3 = [shape_table(*s) for s in SH]
T5 = [shape_table(a, 5.0, g) for a, _, g in SH]
XM3, FM3, H3 = (np.array([t[i] for t in T3]) for i in range(3))
H5 = np.array([t[2] for t in T5])
GAM = np.clip(SH[:, 2], 0, 1)
TV = np.stack([np.interp(GAM, R17["tracks_gamma"], [p[i] for p in R17["tracks_vmax"]]) for i in (0, 1)])
TR = np.stack([np.interp(GAM, R17["tracks_gamma"], [p[i] for p in R17["tracks_rmax"]]) for i in (0, 1)])
_c = np.geomspace(1, 200, 2000)
_y = np.geomspace(1, 400, 4000)
YVIR = np.interp(np.log(_c), np.log(np.interp(-(DVIR / 200 * fN(_c) / _c**3), -(fN(_y) / _y**3), _y) / (np.interp(-(DVIR / 200 * fN(_c) / _c**3), -(fN(_y) / _y**3), _y) / _c)), np.interp(-(DVIR / 200 * fN(_c) / _c**3), -(fN(_y) / _y**3), _y))


def bilinear(tab, xi, lq):
    """tab[X index, ln q index] at real-valued X index xi and ln q."""
    l0, dl = math.log(QG[0]), math.log(QG[1] / QG[0])
    j = np.clip((lq - l0) / dl, 0, len(QG) - 1.000001)
    i0, j0 = np.minimum(xi.astype(int), len(XG) - 2), j.astype(int)
    a, b = xi - i0, j - j0
    return (1 - a) * ((1 - b) * tab[i0, j0] + b * tab[i0, j0 + 1]) + a * ((1 - b) * tab[i0 + 1, j0] + b * tab[i0 + 1, j0 + 1])


def grid_a(w, mhost, dc14=True, tides=True, mode="published"):
    """sigma, weights and penalty on the grid (Upsilon, halo mass, concentration, ln bound fraction)."""
    a = w["a"] / N.KPC
    ls = np.log10(np.exp(UG) * w["L"])
    if mode == "published":
        g = np.linspace(ls.min() - 0.7, ls.max() + 0.7, 80)
        lm = np.interp(ls[:, None] + T.SM * TG[None], g, [K.log_m200(x) for x in g])
    else:
        lm = np.array([K.log_m200(x) for x in ls])[:, None] + 0.4 * TG[None]
    lm = lm[:, :, None]
    c = 10 ** (K.DM["a"] + K.DM["b"] * (lm + math.log10(K.H0 / 100) - 12) + T.SC * TG[None, None, :])
    rs = M5.r200(10**lm) / c
    yv = np.interp(np.log(c), np.log(_c), YVIR)
    mv = 10**lm * fN(yv) / fN(c)
    x = ls[:, None, None] - np.log10(mv) if dc14 else np.full(c.shape, -9.0)
    xi = np.clip((x - XG[0]) / (XG[1] - XG[0]), 0, len(XG) - 1.000001)
    ip = lambda tab: np.interp(xi, np.arange(len(XG)), tab)  # noqa: E731
    al, be, ga = (ip(SH[:, i]) for i in range(3))
    r2 = rs / np.where(x > DC["x_min"], 1 + DC["conc_amp"] * np.exp(DC["conc_slope"] * (np.minimum(x, DC["x_max"]) + DC["conc_shift"])), 1.0)
    rd = r2 / ((2 - ga) / (be - 2)) ** (1 / al)
    xm, fm = ip(XM3), ip(FM3)
    rv = yv * rs
    vm = np.sqrt(K.G * mv / (xm * rd) * fm / enclosed(rv / rd, al, be, ga))
    rm = xm * rd
    if tides:
        lx, wx, cx = M5.bound_prior(w["d"], mhost)
        f = np.exp(lx)
    else:
        lx, wx, cx, f = np.zeros(1), np.ones(1), np.zeros(1), np.ones(1)
    tr = lambda p: 2 ** p[0][..., None] * f ** p[1][..., None] / (1 + f) ** p[0][..., None]  # noqa: E731
    vm, rm = vm[..., None] * tr((ip(TV[0]), ip(TV[1]))), rm[..., None] * tr((ip(TR[0]), ip(TR[1])))
    lq, x4 = np.log(a / rm), np.broadcast_to(xi[..., None], rm.shape)
    h = np.where(f > M5.R["outer_slope_5_below"], bilinear(H3, x4, lq), bilinear(H5, x4, lq))
    rr = np.geomspace(1e-4, 200, 3000) * a
    rho = 3 / a**3 * rr**3 * (1 + (rr / a) ** 2) ** -2.5
    st = np.trapezoid(rho * K.G * rr**2 / (rr * rr + a * a) ** 1.5, np.log(rr)) / 3
    s = np.sqrt(vm**2 * np.exp(h) + st * (np.exp(UG) * w["L"])[:, None, None, None])
    p = WU[:, None, None, None] * WT[None, :, None, None] * WT[None, None, :, None] * wx
    ch = PU[:, None, None, None] + (TG**2)[None, :, None, None] + (TG**2)[None, None, :, None] + cx
    j, m = int(np.abs(UG - math.log(Q.C.UPS)).argmin()), len(TG) // 2
    i = int(np.searchsorted(np.cumsum(wx), 0.5))
    return s, p, ch, {"sigma": float(s[j, m, m, i]), "X": float(x[j, m, m]), "gamma": float(ga[j, m, m]), "bound_fraction": float(f[i])}


def compress(s, p, n=500):
    """Weighted histogram of ln sigma: same evidence, far fewer terms."""
    h, b = np.histogram(np.log(s.ravel()), n, weights=p.ravel())
    m, _ = np.histogram(np.log(s.ravel()), b, weights=p.ravel() * np.log(s.ravel()))
    k = h > 0
    return np.exp(m[k] / h[k]), h[k] / h.sum()


# ------------------------------------------------------------------ model B
def table_b(w, sf, vg):
    """sigma(V, Upsilon, distance) and weights."""
    dg = T.DG[::2]
    wd = np.exp(-0.5 * (dg / P["distance_relative_error"]) ** 2)
    s = np.stack([np.exp(sf(UG[:, None], np.log(N.g_ext(v, w["d"] * (1 + dg)))[None], grid=False)) for v in vg])
    return s, WU[:, None] * (wd / wd.sum())[None]


def mocks(W, ca, surf, n, seed=17):
    """ln Z(A) - ln Z(B) and ln Z(A) for samples drawn from A, then from B."""
    rng = np.random.default_rng(seed)
    vg = VG[::4]
    wv = np.exp(-0.5 * ((vg - V0) / SV) ** 2)
    wv /= wv.sum()
    so = np.geomspace(0.1, 60, 260)
    za, zb, sb = {}, {}, {}
    for k, w in W.items():
        za[k] = Q.evidence_curve(*ca[k], w)
        s, p = table_b(w, surf[k], vg)
        sb[k] = (s, p)
        zb[k] = np.array([[math.log(float((np.exp(T.lnlike(s[i], {"s": x, "e": w["e"]})) * p).sum()) + 1e-300) for x in so] for i in range(len(vg))])
    out = {}
    for truth in ("A", "B"):
        la, lb = np.zeros(n), np.zeros((len(vg), n))
        iv = rng.choice(len(vg), n, p=wv)
        for k, w in W.items():
            if truth == "A":
                o = Q.draw(rng, *ca[k], w, n)
            else:
                s, p = sb[k]
                m = s.reshape(len(vg), -1)[iv, rng.choice(p.size, n, p=p.ravel())]
                lo, hi = (np.sqrt(e**2 + (T.SA * m) ** 2) for e in w["e"])
                z = np.abs(rng.standard_normal(n))
                o = np.clip(np.where(rng.random(n) < lo / (lo + hi), m + z * lo, m - z * hi), 0.1, 60)
            la += np.interp(np.log(o), np.log(Q.SOBS), za[k])
            lb += np.array([np.interp(np.log(o), np.log(so), zb[k][i]) for i in range(len(vg))])
        t = lb + np.log(wv)[:, None]
        b = t.max(0) + np.log(np.exp(t - t.max(0)).sum(0))
        q = la - b
        out[f"{truth}_true"] = {"A_minus_B": {"mean": float(q.mean()), "std": float(q.std()), "min": float(q.min()), "max": float(q.max())}, "lnZ_A": {"mean": float(la.mean()), "std": float(la.std()), "quantiles_1_5_50": [float(x) for x in np.quantile(la, (0.01, 0.05, 0.5))]},
                                "lnZ_B": {"mean": float(b.mean()), "std": float(b.std())}, "lnZ_A_sorted": [round(float(x), 3) for x in np.sort(la)] if truth == "A" else None}
    return out


def checks(W):
    """NFW limit of model A against script 51 (same tides), and against script 47 without tides."""
    w = W["Leo II"]
    mh = float(R17["mw_m200"])
    a = compress(*grid_a(w, mh, dc14=False)[:2])
    s, p, _, _ = M5.grid(w, mh)
    b = T.halo_dispersion(w, "published")[20, 20, 20]
    c = grid_a(w, mh, dc14=False, tides=False)
    j = int(np.abs(T.UG - T.UG[20]).argmin())
    return {"nfw_tides_mean_dispersion_vs_script_51": float((a[0] * a[1]).sum() / (s * p).sum() - 1), "nfw_no_tides_vs_script_47": float(c[0][10, 10, 10, 0] / b - 1), "index": j, "delta_vir": DVIR}


def main():
    W = satellites(R17["blind_file"], R17["log_lv_main"])
    assert not any("s" in w for w in W.values())
    mh = float(R17["mw_m200"])
    out = {"script": "scripts/53_tour17_modeles_v44.py", "n": len(W), "r200_mw_kpc": M5.r200(mh), "checks": checks(W), "satellites": {}}
    surf = T.surfaces(W, "mu2D_0.77")
    ca = {}
    for k, w in W.items():
        s, p, _, nom = grid_a(w, mh)
        ca[k] = compress(s, p)
        q = np.interp((0.16, 0.84), np.cumsum(ca[k][1]), ca[k][0])
        n0 = grid_a(w, mh, dc14=False)[3]
        out["satellites"][k] = {"L_V": w["L"], "rh_kpc": w["a"] / N.KPC, "d_mw": w["d"], "err": w["e"], "A": nom, "A_range": [float(x) for x in q], "sigma_A_nfw": n0["sigma"],
                                "sigma_B": float(np.exp(surf[k](math.log(Q.C.UPS), math.log(N.g_ext(V0, w["d"])))[0, 0]))}
    out["mocks"] = mocks(W, ca, surf, R17["n_mock"])
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(o["n"], o["r200_mw_kpc"], o["checks"])
    for k, v in o["satellites"].items():
        print(f"{k:20s} L {v['L_V']:.2e} rh {v['rh_kpc']:.3f} d {v['d_mw']:.0f} err {v['err']} | A {v['A']['sigma']:.1f} [{v['A_range'][0]:.1f} {v['A_range'][1]:.1f}] X {v['A']['X']:.2f} g {v['A']['gamma']:.2f} f {v['A']['bound_fraction']:.2f} NFW {v['sigma_A_nfw']:.1f} | B {v['sigma_B']:.2f}")
    for k, v in o["mocks"].items():
        print(k, {a: b for a, b in v.items() if a != "lnZ_A_sorted"})
