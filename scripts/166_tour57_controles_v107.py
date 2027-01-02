#!/usr/bin/env python3
"""Note V107, tour 57, contrôles après coup : chaleur, rythme des collisions, durée, halos au hasard, amas, cœur sans phonons, ce que voit la lumière.

    python scripts/166_tour57_controles_v107.py            # environ 10 min, après « simule »
    python scripts/166_tour57_controles_v107.py amas       # environ 1 min : les amas seuls
    python scripts/166_tour57_controles_v107.py relecture  # environ 5 min, après les deux autres : points demandés par le second agent
Sortie : results/tour57_apres_coup_v107.json. Hors audit, gcc.
"""
import importlib.util
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s_ = importlib.util.spec_from_file_location("t165", os.path.join(BASE, "scripts", "165_tour57_condensation_v107.py"))
T = importlib.util.module_from_spec(s_)
sys.modules["t165"] = T
s_.loader.exec_module(T)
S6, G = T.S6, T.G
OUT = os.path.join(BASE, "results", "tour57_apres_coup_v107.json")
KEEP = ("n", "core_kpc", "covers", "median", "scatter", "all_points_in", "no_phonon", "light", "condensed", "worst_error", "stalled", "S1", "S2", "S3", "pass")


def save(r):
    json.dump(T.M.rnd(json.loads(json.dumps(r, default=float))), open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def batch(starts, kind, key, gyr=None, phon=True, **k):
    T.lib()

    def one(st):
        su = T.Setup(*key, st.lrb, st.mb, phon=phon, **k)
        q = T.run_loose(st, su, gyr=gyr) if kind == "loose" else T.run_glued(st, su, gyr=gyr)
        return T.view(st, T.S6.Model(key[0], key[1]), kind, q), q
    with ThreadPoolExecutor(os.cpu_count()) as ex:
        return list(ex.map(one, starts))


def short(rows):
    d = T.digest([q[0] for q in rows])
    return {k: d[k] for k in KEEP}


def ratio(st, mod, kind, q):
    """What light sees over what stars feel, at 10, 20 and 30 kpc and at the last measured radius."""
    t = st.t
    x = np.r_[10.0, 20.0, 30.0, t["r"][-1]] / 1e3
    if kind == "loose":
        g, dark, aph = q["r"], q["mn"] + q["mc"], q["aph"]
    else:
        g = 0.5 * (q["r"][1:] + q["r"][:-1])
        dark = np.interp(g, q["r"], np.cumsum(q["m"]))
        ab = np.maximum(G * np.interp(np.log(g), st.lrb, st.mb) / g**2, 1e-6)
        aph = np.where(q["f"][1:] > 0.5, np.sqrt(mod.a0 * ab * S6.phonons(mod.ky * 1.5 * T.stiff(mod) * (q["f"][1:] * q["rho"]) ** 2 / T.C**2 / ab, 2.0)), 0)
    f = lambda r: (G * (np.interp(np.log(r), st.lrb, st.mb) + np.interp(r, g, dark)) / r**2, np.interp(r, g, aph))  # noqa: E731
    n, p = f(x)
    return [(n / (n + p)).tolist()]


def life():
    """After the review: the coupling with the atoms breaks the conservation of the condensate (Mistele 2021, arXiv:2009.03003, equation 13).
    t = sqrt(M_Pl / (a0 m^2/alpha)) x condensate / atoms. And the law of the phonons alone, without any halo."""
    hbar, out = 6.582e-16, {}
    for q in json.load(open(T.RES("complet"), encoding="utf-8"))["settings"]:
        m2a, a0 = q["setting"][:2]
        unit = float(np.sqrt(S6.MPL / (a0 * 1e-10 * hbar / 2.99792458e8 * m2a)) * hbar / 3.15576e16)
        out["_".join(f"{x:.3g}" for x in q["setting"])] = {"unit_gyr": unit, **{k: {"gyr": np.percentile([unit * x["condensed"] / x["atoms_share"] for x in q[k]["rows"]], (16, 50, 84)).tolist(), "below_10": float(np.mean([unit * x["condensed"] / x["atoms_share"] < 10 for x in q[k]["rows"]]))} for k in ("loose", "glued")}}
    w = []
    for _, _, t in S6.galaxies():
        r = t["r"] / 1e3
        gb = G * np.interp(t["r"], *t["gal"]) / r**2
        w.append(np.mean(np.log10((gb + np.sqrt(0.7 * S6.A_SI * gb)) / (T.M.nu(gb / T.M.A0) * gb))))
    d = np.percentile(w, (16, 50, 84))
    return {"life": out, "phonon_law_alone": {"median": float(d[1]), "scatter": float((d[2] - d[0]) / 2)}}


def main():
    sim = json.load(open(T.RES("simulation"), encoding="utf-8"))["rows"]
    b = T.passing(sim)[0]
    W = T.window()
    key = (b[0], b[1], W[b[2]], b[3])
    items = S6.galaxies()
    st = [T.Start(q) for q in items[::7]]
    mod = S6.Model(key[0], key[1])
    out = {"setting": {"m2_over_alpha": key[0], "a0": key[1], "S": key[2], "m_ev": key[3]}}
    tests = {"base": {}, "gyr_5": {"gyr": 5.0}, "gyr_13": {"gyr": 13.0}}
    for kind in ("loose", "glued"):
        o = out[kind] = {}
        for n, k in tests.items():
            rows = batch(st, kind, key, **k)
            o[n] = short(rows)
            if n == "base":
                x = [ratio(s, mod, kind, q[1]) for s, q in zip(st, rows)]
                o["light_over_stars"] = dict(zip(("10", "20", "30", "last"), np.median([q[0] for q in x], 0).tolist()))
                if kind == "loose":
                    o["energy_taken_from_the_gas"] = np.percentile([-q[1]["heat"] for q in rows], (16, 50, 84)).tolist()
            save(out)
        o["rate_of_gemini"] = short(batch(st, kind, (key[0], key[1], key[2] / 6.6, key[3])))
        if kind == "loose":
            o["without_phonons_in_the_core"] = short([(q[0], q[1]) for q in batch(st, kind, key, phon=False)])
        else:
            for f in (0.1, 10.0, 100.0):
                o[f"heat_x{f:g}"] = short(batch(st, kind, key, kappa=f))
        rng = np.random.default_rng(57)
        alt = []
        for n, h, t in items[::7]:
            k = S6.K76.halo(h["m200"] * 10 ** rng.normal(0, 0.15))
            alt.append(T.Start((n, {**k, "rs": k["rs"] / 10 ** rng.normal(0, 0.11)}, t)))
        o["random_haloes"] = short(batch(alt, kind, key))
        save(out)
        print(kind, json.dumps(o, default=float), flush=True)
    clusters(key, out)
    out.update(life())
    save(out)
    print(out["clusters"])


def clusters(key, out):
    """Size of the core and change of the mass, inside 2.5 r200 ; no atoms, so no phonon force."""
    W = T.window()
    out["clusters"] = {}
    for n, e in (("setting", key[2]), ("upper_edge", W[1])):
        for kind in ("loose", "glued"):
            r = []
            for q in S6.M.objects()["clusters"]["obj"]:
                c = T.Start((q["name"], q["halo"], None))
                su = T.Setup(key[0], key[1], e, key[3], c.lrb, c.mb, phon=False)
                z = T.run_loose(c, su) if kind == "loose" else T.run_glued(c, su)
                x = np.array([0.1, 0.2, q["rsoft"] / 1e3 / c.r200]) * c.r200
                if kind == "loose":
                    m, rn = np.interp(x, z["r"], z["mn"] + z["mc"]), np.gradient(z["mn"], z["r"]) / (4 * np.pi * z["r"] ** 2)
                    ok = (z["rhoc"] > rn) & (z["r"] < 2.5 * c.r200)
                    rc = float(z["r"][ok][-1]) if ok.any() else 0.0
                else:
                    m, ok = np.interp(x, z["r"], np.cumsum(z["m"])), z["f"][1:] > 0.5
                    rc = float(z["r"][1:][ok][-1]) if ok.any() else 0.0
                r.append([rc / c.r200, rc * 1e3, *np.log10(m / c.h.mu(x))])
            r = np.array(r)
            out["clusters"][f"{n}_{kind}"] = {"core_over_r200": np.percentile(r[:, 0], (0, 50, 100)).tolist(), "core_kpc": np.percentile(r[:, 1], (0, 50, 100)).tolist(), "mass_change_dex": dict(zip(("0.1 r200", "0.2 r200", "R500"), np.median(r[:, 2:], 0).tolist()))}


def review(key, out):
    """Asked by the second agent: heat carried 10 times better on the 175 galaxies, and who gives or receives energy ("loose", 25 galaxies)."""
    items = S6.galaxies()
    out["glued"]["heat_x10_all_galaxies"] = short(batch([T.Start(q) for q in items], "glued", key, kappa=10.0))
    st = [T.Start(q) for q in items[::7]]
    w = [(float(np.log10(s.h.m)), -float(q[1]["heat"])) for s, q in zip(st, batch(st, "loose", key))]
    out["loose"]["gas_receives"] = {"n": len(w), "receives": sum(h < 0 for _, h in w), "largest_gain": -min(h for _, h in w), "largest_cost": max(h for _, h in w), "lightest_halo_that_receives": min(m for m, h in w if h < 0), "heaviest_halo_that_pays": max(m for m, h in w if h > 0)}


if __name__ == "__main__":
    if sys.argv[1:] == ["relecture"]:
        d = json.load(open(OUT, encoding="utf-8"))
        k = d["setting"]
        review((k["m2_over_alpha"], k["a0"], k["S"], k["m_ev"]), d)
        save(d)
        print(d["glued"]["heat_x10_all_galaxies"], d["loose"]["gas_receives"])
    elif sys.argv[1:] == ["amas"]:                                     # clusters alone
        d = json.load(open(OUT, encoding="utf-8"))
        k = d["setting"]
        clusters((k["m2_over_alpha"], k["a0"], k["S"], k["m_ev"]), d)
        save(d)
        print(d["clusters"])
    else:
        main()
