#!/usr/bin/env python3
"""Note V104, tour 54, volet A : la fonction de Gemini avec un mur plus tardif, et le frein uniforme du tour 53. Galaxies et lentillage passent-ils ensemble ?

    python scripts/157_tour54_dates_v104.py checks      # environ 20 min : la date du tour 53 retrouvée
    python scripts/157_tour54_dates_v104.py galaxies    # environ 1 h : 25 galaxies, cinq dates et le contrôle à frein précoce
    python scripts/157_tour54_dates_v104.py freins      # environ 45 min, après coup : frein plus rapide ou plus lent à z_t = 0,7
    python scripts/157_tour54_dates_v104.py rapport     # environ 2 h : R(k, z), cinq dates, mêmes boîtes et mêmes tirages
    python scripts/157_tour54_dates_v104.py fond        # environ 30 min : Planck, lentillage du fond, DESI, puis forêt Lyman-alpha
    python scripts/157_tour54_dates_v104.py lentillage  # environ 30 min : DES et KiDS ajoutés
    python scripts/157_tour54_dates_v104.py petites_echelles  # environ 20 min, après coup : sans l'excès de puissance que le frein crée sur la grille
    python scripts/157_tour54_dates_v104.py masse       # quelques secondes, volet C : gravité à 200 kpc
Sorties : results/tour54_{controles,galaxies,galaxies_apres_coup,rapport,fond,lentillage,lentillage_apres_coup,masse}_v104.json. Hors audit, gcc, CLASS et données des tours 11 et 52. Un calcul coupé reprend où il s'est arrêté.
"""
import ctypes
import importlib.util
import json
import math
import os
import sys
from multiprocessing import Pool

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour54_{n}_v104.json")  # noqa: E731
READ = lambda n: json.load(open(os.path.join(BASE, "results", n), encoding="utf-8"))  # noqa: E731


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


C = _load("t153", "153_tour53_collisions_v103.py")
T, M, N = C.T, C.M, C.N
P = M.LIT["round54"]
GYR, DATES = P["brake_gyr"], P["dates"]
Z53 = 40.0 ** (1 / 3) - 1                                            # the wall of Gemini's function, n2 = 40
_old = N.functions
BASE_F = N.G.NEW                                                     # (0, s1, n1, s2, n2, sigma)
name = lambda z: f"date_{z:.1f}"  # noqa: E731


def form(z):
    return (*BASE_F[:4], (1 + z) ** 3, BASE_F[5])


N.functions = lambda: {**_old(), **{name(z): form(z) for z in DATES}}
_d = ctypes.c_double


def save(r, what):
    json.dump(M.rnd(json.loads(json.dumps(r, default=float))), open(RES(what), "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def resume(what, empty):
    return READ(f"tour54_{what}_v104.json") if os.path.exists(RES(what)) else empty


# --- galaxies ------------------------------------------------------------------------------------------------------------------------------------------------

def one(a):
    gal, model, z_brake, gyr = a
    C.lib().even_rate(_d(gyr), _d(1 / (1 + z_brake)))
    q = C.one_galaxy((gal, model, 1e-12, 0.0, C.J, {}))
    C.lib().even_rate(_d(0.0), _d(0.0))
    return q


def sample(pool, model, z_brake, gyr=GYR):
    r = pool.map(one, [(n, model, z_brake, gyr) for n in C.small_sample()], chunksize=1)
    return {"model": model, "z_brake": z_brake, "brake_gyr": gyr, **T.digest(r), "rows": r}


def galaxies():
    out = resume("galaxies", {})
    todo = {name(z): (name(z), z) for z in DATES}
    todo["early_brake"] = (name(P["early_brake"]["date"]), P["early_brake"]["z_start"])
    with Pool(int(os.environ.get("SHELL_PROCS", os.cpu_count() or 1))) as pool:
        for k, (m, z) in todo.items():
            if k not in out:
                out[k] = sample(pool, m, z)
                save(out, "galaxies")
            C.show(k, {"galaxies": out[k]})
    return out


def other_brakes():
    """After the fact: does a faster or a slower brake save a late date?"""
    out = resume("galaxies_apres_coup", {})
    with Pool(int(os.environ.get("SHELL_PROCS", os.cpu_count() or 1))) as pool:
        for z in P["other_brakes"]["dates"]:
            for gyr in P["other_brakes"]["gyr"]:
                k = f"{name(z)}_brake_{gyr}"
                if k not in out:
                    out[k] = sample(pool, name(z), z, gyr)
                    save(out, "galaxies_apres_coup")
                C.show(k, {"galaxies": out[k]})
    return out


# --- ratio of powers -----------------------------------------------------------------------------------------------------------------------------------------

def spectra_of(B3, model, L, sd, z_brake):
    g = N.Grid(B3.W["cells"], L)
    e = np.geomspace(2 * np.pi / L * 0.9, 0.9 * np.pi / g.dx, 15)
    o = N.run(None if model is None else N.medium(N.functions()[model]), g, N.displacement(g, N.field(sd, g)), stops=B3.W["z"], brake=None if model is None else B3.brake(g.n, GYR, z_brake))
    print(model, L, sd, o["stat"], flush=True)
    return e, {str(z): [q.tolist() for q in B3.B.spectra(g, o[z], e)] for z in B3.W["z"]}


def boxes():
    B3 = _load("t155", "155_tour53_lentillage_v103.py")
    B3.N = N
    raw = resume("spectres", {})
    for m, z in [(None, 0.0)] + [(name(q), q) for q in DATES]:
        for L in B3.W["boxes_mpc"]:
            for sd in B3.W["seeds"]:
                k = f"{m or 'cold'}|{L}|{sd}"
                if k not in raw:
                    raw[k] = spectra_of(B3, m, L, sd, z)[1]
                    json.dump(raw, open(RES("spectres"), "w", encoding="utf-8"))
    out = {}
    for L in B3.W["boxes_mpc"]:
        out[str(L)] = {"seeds": B3.W["seeds"]}
        for q in DATES:
            r = {}
            for z in map(str, B3.W["z"]):
                c, d = ([np.array(raw[f"{m}|{L}|{sd}"][z]) for sd in B3.W["seeds"]] for m in ("cold", name(q)))
                s = sum(u[0] for u in c)
                r[z] = {"k": (sum(u[1] for u in c) / np.maximum(s, 1e-300)).tolist(), "ratio": (sum(u[0] for u in d) / s).tolist(), "by_seed": [(v[0] / u[0]).tolist() for u, v in zip(c, d)]}
            out[str(L)][name(q)] = r
    return out


# --- cosmic background, forest, weak lensing -----------------------------------------------------------------------------------------------------------------

def background():
    G = N.G
    L = G.cosmology()
    T2, old, out = L.T, READ("tour49_cmb_v99.json")["cold"], resume("fond", {})
    path = {name(z): L.write_table(form(z), name(z)) for z in DATES}
    todo = [n for n in path if n not in out]
    jac = T2.slopes(old["p"], None)
    with Pool(max(1, os.cpu_count() or 2)) as pool:
        for m, q in pool.imap_unordered(T2._fit, [(path[n], old["p"], jac, 5) for n in todo], chunksize=1):
            n = next(k for k, v in path.items() if v == m)
            o, cold = G.forest(L, q["p"], m), G.forest(L, old["p"])
            for k in ("5", "5b"):
                o[f"delta_{k}"] = o[f"chi2_{k}"] - cold[f"cold_{k}"]
            out[n] = {"p_form": form(float(n[5:])), "delta_chi2_background": q["chi2"] - old["chi2"], "parts": {k: q["parts"][k] - old["parts"][k] for k in q["parts"]}, "p": q["p"], **o}
            save(out, "fond")
            print(n, {k: out[n][k] for k in ("delta_chi2_background", "delta_5", "delta_5b")}, flush=True)
    return out


def lensing_tools():
    W = _load("t151", "151_tour52_lentillage_v102.py")
    read, get, new, back = W.OLD, W._load, READ("tour54_rapport_v104.json"), READ("tour54_fond_v104.json")
    W.OLD = lambda n: new if n == "tour52_rapport_v102.json" else back if n == "tour51_fond_v101.json" else read(n)
    W._load = lambda n, fn: N if fn.startswith("147_") else get(n, fn)
    ref = read("tour52_lentillage_v102.json")["fits"]
    return W, W.Emulator(W.cmb_quadratic("cold")["p"]), ref


def lensing():
    (W, em, ref), out = lensing_tools(), resume("lentillage", {})
    for z in DATES:
        n = name(z)
        if n not in out:
            q, ra = W.cmb_quadratic(n), W.Ratio(n)
            r = {"ratio_k1": {str(u): float(ra(u, 1.0)) for u in (0.0, 0.25, 0.5, 1.0, 2.0)}, "fits": {}}
            for k, sv in {"both": ["des", "kids"], "des": ["des"], "kids": ["kids"]}.items():
                o = W.joint(em, q, [W.Survey(s) for s in sv], ra)
                r["fits"][k] = {**o, "delta": o["total"] - ref[k]["cold"]["total"]}
            d = r["fits"]["both"]["delta"]
            out[n] = {**r, "delta": d, "verdict": "pass" if d < P["limits"]["pass"] else "fail" if d > P["limits"]["fail"] else "open"}
            save(out, "lentillage")
        print(n, {k: round(v["delta"], 1) for k, v in out[n]["fits"].items()}, {k: round(v, 3) for k, v in out[n]["ratio_k1"].items()}, flush=True)
    return out


def lensing_controls():
    """After the fact. On the grid the brake gathers the dust in the middle of the cells, and R goes above 1 at small scales. What if that excess is taken away?"""
    (W, em, ref), out = lensing_tools(), resume("lentillage_apres_coup", {})
    old, read53 = W.OLD, READ("tour53_rapport_v103.json")
    for n in [name(z) for z in DATES] + ["gemini_51"]:
        if n == "gemini_51":                                         # round 53, wall at z = 2.4
            W.OLD = lambda u: read53 if u == "tour52_rapport_v102.json" else READ(u)
        q = W.cmb_quadratic(n)
        for k in ("capped_at_1", "frozen_beyond_1", "frozen_beyond_0.5"):
            if f"{n}_{k}" in out:
                continue
            ra = W.Ratio(n, cut=float(k.split("_")[2]) if k.startswith("frozen") else None)
            ra.t = np.minimum(ra.t, 0.0)
            ra.f = W.RectBivariateSpline(ra.z, ra.lk, ra.t, kx=1, ky=1)
            o = W.joint(em, q, [W.Survey("des"), W.Survey("kids")], ra)
            out[f"{n}_{k}"] = {"delta": o["total"] - ref["both"]["cold"]["total"], "des": o["des"]["chi2"], "kids": o["kids"]["chi2"], "ratio_k1": {str(u): float(ra(u, 1.0)) for u in (0.0, 0.25, 0.5)}}
            save(out, "lentillage_apres_coup")
            print(n, k, out[f"{n}_{k}"], flush=True)
    W.OLD = old
    return out


# --- part C --------------------------------------------------------------------------------------------------------------------------------------------------

def mass():
    """Gravity at 50, 100 and 200 kpc: the law of MOND alone, cold matter, and the braked khronon of round 53. Same 25 galaxies."""
    br = {q["name"]: q["extra"] for q in READ("tour53_collisions_apres_coup_v103.json")["even_rate_local_flow"]["3_gyr_after_2.4"]["rows"]}
    co = {q["name"]: q["extra"] for q in READ("tour52_coquilles_variantes_v102.json")["rows"]["cold"]}
    f = lambda v: {str(k): (10 ** np.percentile(v[:, i], (16, 50, 84))).tolist() for i, k in enumerate(T.EXTRA)}  # noqa: E731
    c, b = np.array([co[n] for n in br]), np.array([br[n] for n in br])
    g, need = T.galaxy_table(), []
    for n in br:                                                     # dust that the law needs inside each radius, over the whole dust of the halo
        m = [float(np.interp(x, *g[n]["gal"])) for x in T.EXTRA]
        need.append([math.log10(u * (float(M.nu(M.G * u / (x / 1e3) ** 2 / M.A0)) - 1) / (g[n]["m0"] * M.OD / M.OM)) for u, x in zip(m, T.EXTRA)])
    return {"mond_over_cold": f(-c), "braked_over_mond": f(b), "braked_over_cold": f(b - c), "dust_needed_over_halo": f(np.array(need))}


def checks():
    """The wall of round 53 (n2 = 40), through this program: same galaxies, same ratio of powers on one draw."""
    B3 = _load("t155", "155_tour53_lentillage_v103.py")
    old = READ("tour53_collisions_apres_coup_v103.json")["even_rate_local_flow"]["3_gyr_after_2.4"]
    with Pool(int(os.environ.get("SHELL_PROCS", os.cpu_count() or 1))) as pool:
        q = sample(pool, "gemini_51", Z53)
    a = {u["name"]: u["log_dyn_over_mond"] for u in old["rows"]}
    d = np.array([10 ** (u["log_dyn_over_mond"] - a[u["name"]]) - 1 for u in q["rows"]])
    e = [spectra_of(B3, m, 256.0, 0, 2.4)[1]["0.5"][0] for m in (None, "gemini_51")]
    r = np.array(e[1]) / np.array(e[0])
    o = np.array(READ("tour53_rapport_v103.json")["256.0"]["gemini_51"]["0.5"]["by_seed"][0])
    out = {"median": [old["median"], q["median"]], "largest": float(np.max(np.abs(d))), "ratio_error": float(np.max(np.abs(r / o - 1))), "form": form(Z53)}
    out["ok"] = bool(abs(10 ** (q["median"] - old["median"]) - 1) < 0.01 and out["ratio_error"] < 0.01)
    return out


if __name__ == "__main__":
    what = sys.argv[1]
    r = {"checks": checks, "galaxies": galaxies, "rapport": boxes, "fond": background, "lentillage": lensing, "masse": mass, "freins": other_brakes, "petites_echelles": lensing_controls}[what]()
    save(r, {"checks": "controles", "freins": "galaxies_apres_coup", "petites_echelles": "lentillage_apres_coup"}.get(what, what))
    print(json.dumps(json.loads(json.dumps({k: v for k, v in r.items() if what not in ("galaxies", "rapport", "freins")}, default=float)), indent=1)[:2500])
