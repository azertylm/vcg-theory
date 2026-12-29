#!/usr/bin/env python3
"""Note V97, tour 47 : contrôles ajoutés après coup (sauf la marche et la loi de puissance, prévues au protocole).

    python scripts/130_tour47_controles_v97.py          # environ 7 min
Sortie : results/tour47_controles_apres_coup_v97.json

A. Depuis quand les galaxies tiennent-elles la poussière au repos ? Profondeur maximale tenue, s_max - s_moyen(z), contre la profondeur des 145 galaxies.
B. Marche et loi de puissance (prévues) : mêmes critères, et effet à 200 kpc pour des galaxies de 3e10 à 1e11 Msun d'étoiles.
C. Les trois points de la fenêtre : J_Y = -1 ou 0, champ externe de 0,01, résolution doublée.
D. Les nombres de Gemini au premier ordre (potentiel des baryons seuls).
E. Densité de poussière ancienne contre récente pour les deux exemples publiés.
F. Marches plus douces (densité 10 et 30), vitesse à 200 et 400 kpc, tenue à z = 1 et 2.
G. Profondeur des puits des galaxies et des amas : se séparent-ils ?
"""
import importlib.util
import json
import math
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour47_controles_apres_coup_v97.json")
s = importlib.util.spec_from_file_location("t129", os.path.join(BASE, "scripts", "129_tour47_un_champ_v97.py"))
M = importlib.util.module_from_spec(s)
sys.modules["t129"] = M
s.loader.exec_module(M)
CR = M.CRIT
ZS = [0.0, 0.5, 1.0, 2.0]
GE = M.P["external_field"]["value"] * M.P["external_field"]["unit_si"] * M.MPC_M / 1e6


def depths(z=0.0, ge=GE):
    """Depth of the baryonic well (units of c^2) of the 145 galaxies, from the centre to 5 r200 / (1 + z)."""
    o = M.objects()["galaxies"]
    gb = o["gb"]
    gne = ge * M.mu2d(ge / M.A0)
    g = gb * M.nu(np.sqrt(gb**2 + gne**2) / M.A0)
    out = []
    for r, y in zip(o["r"], g):
        m = r <= r[-1] / (1 + z)
        out.append(np.trapezoid((y * r)[m], np.log(r[m])) / M.CL**2)
    return np.array(out)


def hold(kf, z):
    return kf.wall - float(kf.s(M.I0 * (1 + z) ** 3))


def _dbi(a):
    kf = M.DBI(*a)
    t = M.transfer(kf, [CR["k_large"], CR["k_small"]])
    return {"inverse_mu_mpc": a[0], "s_max": a[1], "t_large": float(t[0]), "t_small": float(t[1]), "drift": M.drift(kf), "hold": [hold(kf, z) for z in ZS]}


def history():
    d = {z: depths(z) for z in ZS}
    pts = [(float(x), float(y)) for x in np.geomspace(3, 3000, 49) for y in np.geomspace(1e-6, 1, 73)]
    with Pool(max(1, os.cpu_count() or 2)) as p:
        rows = p.map(_dbi, pts, chunksize=16)
    out = {"n": len(rows), "median_depth": {str(z): float(np.median(d[z])) for z in ZS}, "p90_depth": {str(z): float(np.quantile(d[z], 0.9)) for z in ZS}, "by_redshift": {}}
    for i, z in enumerate(ZS):
        ok = [q for q in rows if np.mean(d[z] < q["hold"][i]) >= CR["galaxy_share"] and np.mean(d[0.0] < q["hold"][0]) >= CR["galaxy_share"] and q["drift"] <= CR["density_drift"]]
        b = max(ok, key=lambda q: q["t_large"])
        out["by_redshift"][str(z)] = {"n_galaxies": len(ok), "n_window": sum(q["t_large"] >= CR["t_large"] for q in ok), "best_t_large": b["t_large"], "t_small_there": b["t_small"],
                                      "best_t_small": max(q["t_small"] for q in ok), "at": [b["inverse_mu_mpc"], b["s_max"]],
                                      "a_stop_k02": (M.I0 / (4 * out["p90_depth"][str(z)] * CR["k_large"] ** 2 * (1 + z) ** 6)) ** (1 / 7)}
    return out


def far(kf, rad=0.2):
    """Gravity at 200 kpc with the atmosphere, over baryons alone, and velocity ratio ; galaxies of 3e10 to 1e11 Msun of stars."""
    o = M.objects()["galaxies"]
    m = np.array([3e10 <= q["mstar"] <= 1e11 for q in o["obj"]])
    z = M.settle(kf, o["r"][m], o["gb"][m], o["supply"][m], GE)
    r = np.full(m.sum(), rad)
    gb, md = M.at(o["r"][m], o["gb"][m], r), M.at(o["r"][m], z["m"], r)
    gn = gb + M.G * md / r**2
    gne = GE * M.mu2d(GE / M.A0)
    q = gn * M.nu(np.sqrt(gn**2 + gne**2) / M.A0) / (gb * M.nu(np.sqrt(gb**2 + gne**2) / M.A0))
    return {"n": int(m.sum()), "velocity_ratio_200kpc" if rad == 0.2 else "velocity_ratio": float(np.median(np.sqrt(q))), "dust_over_supply_200kpc" if rad == 0.2 else "dust_over_supply": float(np.median(md / o["supply"][m]))}


def _family(a):
    kind, p, q = a
    kf = M.step(p, q) if kind == "step" else M.power(p, q)
    t = M.transfer(kf, [CR["k_large"], CR["k_small"]])
    g, c = M.galaxies(kf), M.clusters(kf)
    d1 = float(np.mean(depths(1.0) < hold(kf, 1.0))) if kind == "step" else None
    return {"kind": kind, "p1": p, "p2": q, "t_large": float(t[0]), "t_small": float(t[1]), "drift": M.drift(kf), "galaxies": g, "clusters": c, "far": far(kf), "held_at_z1": d1}


def families():
    pts = [("step", float(r), float(d)) for r in (100, 300, 1000, 3000, 10000) for d in (3e-6, 1e-5, 3e-5)]
    pts += [("power", n, float(d)) for n in (2, 3, 5) for d in np.geomspace(1e-9, 1e-5, 9)]
    with Pool(max(1, os.cpu_count() or 2)) as p:
        rows = p.map(_family, pts, chunksize=1)
    for q in rows:
        q["pass"] = {"galaxies": q["galaxies"]["share_ok"] >= CR["galaxy_share"], "large": q["t_large"] >= CR["t_large"] and q["drift"] <= CR["density_drift"],
                     "small": q["t_small"] >= CR["t_small"], "clusters": q["clusters"]["n_ok"] >= CR["clusters_min"]}
    out = {"rows": rows}
    for kind in ("step", "power"):
        w = [q for q in rows if q["kind"] == kind]
        g = [q for q in w if q["pass"]["galaxies"]]
        out[kind] = {"n": len(w), "n_galaxies": len(g), "n_galaxies_large": sum(q["pass"]["large"] for q in g), "n_galaxies_small": sum(q["pass"]["small"] for q in g),
                     "n_all": sum(all(q["pass"].values()) for q in w), "best_t_large": max((q["t_large"] for q in g), default=None),
                     "velocity_ratio_200kpc": [min(q["far"]["velocity_ratio_200kpc"] for q in g if q["pass"]["large"]), max(q["far"]["velocity_ratio_200kpc"] for q in g if q["pass"]["large"])]
                     if any(q["pass"]["large"] for q in g) else None}
    return out


def _soft(a):
    kf = M.step(*a)
    t = M.transfer(kf, [CR["k_large"], CR["k_small"]])
    return {"density": a[0], "depth": a[1], "t_large": float(t[0]), "t_small": float(t[1]), "drift": M.drift(kf), "galaxies": M.galaxies(kf), "clusters": M.clusters(kf),
            "velocity_ratio": {str(x): far(kf, x)["velocity_ratio" if x != 0.2 else "velocity_ratio_200kpc"] for x in (0.2, 0.4)},
            "share_held": {str(z): float(np.mean(depths(z) < hold(kf, z))) for z in ZS}}


def soft_steps():
    with Pool(max(1, os.cpu_count() or 2)) as p:
        return p.map(_soft, [(float(r), float(d)) for r in (10, 30, 100) for d in (1e-5, 2e-5, 3e-5)], chunksize=1)


def wells():
    """Depth of the wells: galaxies with baryons and mu_2D, clusters with their measured total mass (NFW), both from the centre to 5 r200."""
    g = depths()
    c = [M.G * o["halo"]["m200"] / (o["halo"]["rs"] / 1e3) / M._load("t76_w", "76_tour27_energie_bulle_v44.py").mnfw(o["halo"]["c"]) for o in M.objects()["clusters"]["obj"]]
    x5 = [5 * o["halo"]["c"] for o in M.objects()["clusters"]["obj"]]
    c = np.array([a * (1 - math.log(1 + x) / x) for a, x in zip(c, x5)]) / M.CL**2                                       # G m(<x)/r integrated: phi_s [1 - ln(1 + x) / x]
    return {"galaxies": sorted(map(float, g)), "clusters": sorted(map(float, c)), "gap": float(c.min() / g.max())}


def window():
    g = json.load(open(os.path.join(BASE, "results", "tour47_un_champ_v97.json"), encoding="utf-8"))["grid"]
    out = []
    d = depths()
    for q in g:
        if q["pass"]["galaxies"] and q["pass"]["large"]:
            kf = M.DBI(q["inverse_mu_mpc"], q["s_max"])
            k = CR["k_large"]
            na, lna, aa, nr = M.N_A, M.LNA, M.AA, M.N_R
            low = M.galaxies(kf, M.P["external_field"]["control"])["share_ok"]
            reg = {r: float(M.transfer(kf, [k], r)[0]) for r in ("mond", "newton")}
            M.N_A = 2 * na
            M.LNA = np.linspace(math.log(M.GR["a_start"]), 0, 2 * M.N_A + 1)
            M.AA = np.exp(M.LNA)
            M.cdm_growth.cache_clear()
            t2 = float(M.transfer(kf, [k])[0])
            M.N_A, M.LNA, M.AA = na, lna, aa
            M.cdm_growth.cache_clear()
            M.N_R = 2 * nr
            M.objects.cache_clear()
            g2 = M.galaxies(kf)["share_ok"]
            M.N_R = nr
            M.objects.cache_clear()
            out.append({"inverse_mu_mpc": q["inverse_mu_mpc"], "s_max": q["s_max"], "t_large": q["t"][str(k)], "t_large_regimes": reg, "t_large_double_steps": t2,
                        "galaxies": q["galaxies"]["share_ok"], "galaxies_double_steps": g2, "galaxies_weaker_external_field": low, "hold": {str(z): hold(kf, z) for z in ZS},
                        "share_held": {str(z): float(np.mean(depths(z) < hold(kf, z))) for z in ZS}, "share_from_depth_today": float(np.mean(d < hold(kf, 0)))})
    return out


def gemini_first_order():
    ge = M.P["gemini"]
    mb = ge["v_km_s"] ** 4 / (M.G * M.A0)
    r = np.geomspace(1e-4, 1.5, 4000)
    gb = M.G * mb / r**2
    g = gb * M.nu(np.sqrt(gb**2 + (GE * M.mu2d(GE / M.A0)) ** 2) / M.A0)
    phi = np.r_[np.cumsum((0.5 * (g[1:] + g[:-1]) * np.diff(r))[::-1])[::-1], 0.0]
    rho = 2 / ge["inverse_mu_mpc"] ** 2 * phi / (8 * math.pi * M.G)
    m = np.r_[0, np.cumsum(0.5 * (4 * math.pi * r[1:] ** 2 * rho[1:] + 4 * math.pi * r[:-1] ** 2 * rho[:-1]) * np.diff(r))]
    q = {str(x): float(np.interp(x / 1e3, r, m) / mb) for x in ge["radii_kpc"]}
    return {"dust_over_baryons": q, "gravity_change": {k: v / 2 for k, v in q.items()}}


def early_late():
    out = []
    for inv, lam in M.P["published"]["examples"]:
        f, rd, _, _ = M.background(M.DBI(inv, lam**-0.5))
        x = rd * M.AA**3
        w = rd * 0
        kf = M.DBI(inv, lam**-0.5)
        w = kf.k_of_f(f) / rd
        i = int(np.argmax(w))
        out.append({"inverse_mu_mpc": inv, "lambda": lam, "density_z1100_over_today": float(np.interp(-math.log(1101), M.LNA, x) / x[-1]), "w_max": float(w[i]), "z_w_max": float(1 / M.AA[i] - 1)})
    return out


if __name__ == "__main__":
    M.objects(), M.cdm_growth(), M.displacement()
    res = {"gemini_first_order": gemini_first_order(), "early_late": early_late(), "window": window(), "history": history(), "families": families(), "soft_steps": soft_steps(), "wells": wells()}
    res = M.rnd(res)
    json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    fam = res["families"]
    w = res["wells"]
    print("puits : galaxies", len(w["galaxies"]), w["galaxies"][-3:], "amas", w["clusters"], "rapport", w["gap"])
    for q in res["soft_steps"]:
        print(q)
    print(json.dumps({**{k: v for k, v in res.items() if k not in ("families", "wells", "soft_steps", "history", "window")}, "families": {k: v for k, v in fam.items() if k != "rows"}}, indent=1, ensure_ascii=False))
