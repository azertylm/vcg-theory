#!/usr/bin/env python3
"""Note V106, tour 56, contrôles après coup : énergie avec une enveloppe qui se resserre, morcellement, autre beta, hasard des halos, énergie des phonons.

    python scripts/163_tour56_controles_v106.py            # environ 10 min, après « coeurs »
Sortie : results/tour56_apres_coup_v106.json. Hors audit.
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s_ = importlib.util.spec_from_file_location("t162", os.path.join(BASE, "scripts", "162_tour56_superfluide_v106.py"))
S62 = importlib.util.module_from_spec(s_)
sys.modules["t162"] = S62
s_.loader.exec_module(S62)
G, P = S62.G, S62.P
OUT = os.path.join(BASE, "results", "tour56_apres_coup_v106.json")
FAC = np.geomspace(0.5, 4.0, 13)                                     # concentration of the envelope / ordinary concentration


def save(r):
    json.dump(S62.M.rnd(json.loads(json.dumps(r, default=float))), open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def squeezed(items, f):
    return [(n, {**h, "rs": h["rs"] / f}, t) for n, h, t in items]


def conserved(items, mod, ref):
    """Energy of the joined halo against that of the ordinary halo, for several concentrations of the envelope ; then the observables at the concentration that conserves the energy."""
    e0 = ref.energy(ref.mn)
    de, sc = [], []
    for f in FAC:
        S = S62.Sample(squeezed(items, f))
        s = S.both(mod)[0]
        dark, ph, rc, pe, core = S.observe(mod, s)
        e = (S.energy(dark, core, s["core"][0], pe) - e0) / np.abs(e0)
        de.append(np.where(s["ok"], e, np.nan))
        # stars and light against the ordinary halo and MOND
        row = []
        for i, (n, h, t) in enumerate(items):
            r, q = t["r"] / 1e3, np.minimum(np.array(P["light"]["kpc"]) / 1e3, ref.r200[i])
            gb = G * np.interp(t["r"], *t["gal"]) / r**2
            gm = S62.M.nu(gb / S62.M.A0) * gb
            g = gb + np.interp(r, S.r[i], dark[i]) * G / r**2 + np.where(r <= rc[i], np.interp(r, S.r[i], ph[i]), 0)
            b = np.interp(q, ref.h[i].r, ref.h[i].mb)
            row.append([np.mean(np.log10(g / gm)), *np.log10((np.interp(q, S.r[i], dark[i]) + b) / (np.interp(q, ref.r[i], ref.mn[i]) + b))])
        sc.append(np.where(s["ok"][:, None], row, np.nan))
    de, sc = np.array(de), np.array(sc)
    f0, val = np.full(len(items), np.nan), np.full((len(items), 4), np.nan)
    for i in range(len(items)):
        c = np.flatnonzero((de[:-1, i] > 0) & (de[1:, i] <= 0))
        if len(c):
            j = c[0]
            w = de[j, i] / (de[j, i] - de[j + 1, i])
            f0[i] = math.exp((1 - w) * math.log(FAC[j]) + w * math.log(FAC[j + 1]))
            val[i] = (1 - w) * sc[j, i] + w * sc[j + 1, i]
    ok = np.isfinite(f0)
    st = np.percentile(val[ok, 0], (16, 50, 84)) if ok.sum() > 5 else [np.nan] * 3
    li = np.median(val[ok, 1:], 0) if ok.sum() > 5 else [np.nan] * 3
    return {"found": int(ok.sum()), "galaxies": len(items), "concentration_factor": np.percentile(f0[ok], (16, 50, 84)).tolist() if ok.any() else None, "stars": [float(st[1]), float((st[2] - st[0]) / 2)], "light": list(map(float, li)),
            "median_energy_by_factor": {f"{f:.2f}": float(np.nanmedian(d)) for f, d in zip(FAC, de)},
            "B1": bool(ok.mean() >= 0.9 and abs(st[1]) <= P["stars"]["median"] and (st[2] - st[0]) / 2 <= P["stars"]["scatter"]), "B2": bool(np.all(np.abs(li) <= P["light"]["dex"]))}


def phonon_energy(S, mod, s):
    """Size of the neglected term: work of the phonon force on the baryons, over the energy of the halo."""
    dark, ph, rc, pe, core = S.observe(mod, s)
    return (ph * S.r * np.diff(S.mb, axis=1, prepend=0)).sum(1) / np.abs(S.energy(S.mn))


def no_compression(S, mod, s):
    """Energy to bring without the energy of compression of the core: gravity and motion alone."""
    dark, ph, rc, pe, core = S.observe(mod, s)
    e0 = S.energy(S.mn)
    return (S.energy(dark, core, 0 * s["core"][0], pe) - e0) / np.abs(e0)


def supernovae(items, ref, mod, s):
    """Energy to bring, over the energy of all the supernovae of the galaxy (1e51 erg for 100 Msun of stars)."""
    dark, ph, rc, pe, core = ref.observe(mod, s)
    need = ref.energy(dark, core, s["core"][0], pe) - ref.energy(ref.mn)          # Msun (km/s)^2
    ms = {o["name"]: o["mstar"] for o in S62.K76.sparc()}
    ms = np.array([ms[n] for n, _, _ in items])
    have = ms / 100 * 1e51 / (S62.MSUN_G * 1e10)
    x, l = need / have, np.log10(ms)
    return {"median": np.percentile(x, (16, 50, 84)).tolist(), "more_than_all": float(np.mean(x > 1)), "less_than_tenth": float(np.mean(x < 0.1)), "by_stars": {n: {"n": int(c.sum()), "median": float(np.median(x[c]))} for n, c in (("below_1e9", l < 9), ("1e9_to_1e10", (l >= 9) & (l < 10)), ("above_1e10", l >= 10))}}


def drops(items, S, mod, s, S_values):
    """Calm radius against the size of one core: beyond it, the calm gas would break into pieces (Berezhiani, Cintia and Khoury 2022)."""
    rc = np.array([np.interp(j, np.arange(S.NR), r) for j, r in zip(s["j"], S.r)])
    out = {}
    for v in S_values:
        rt = np.array([S62.calm_radius(h, v, gyr=P["calm"]["gyr"]) for h in S.h])
        inside = np.array([np.interp(min(a, k.r200), k.r, k.mu(k.r)) for a, k in zip(rt, S.h)]) / S.m
        cm = np.array([np.interp(a, r, m) for a, r, m in zip(rc, S.r, S.observe(mod, s)[0])]) / S.m
        out[f"{v:.1e}"] = {"calm_kpc": np.percentile(rt * 1e3, (16, 50, 84)).tolist(), "calm_over_core": np.percentile(rt / rc, (16, 50, 84)).tolist(), "share_larger": float(np.mean(rt > rc)), "calm_mass": float(np.median(inside)), "core_mass": float(np.median(cm))}
    return out


def main():
    items = S62.galaxies()
    ref = S62.Sample(items)
    sc = json.load(open(S62.RES("coeurs"), encoding="utf-8"))["scan"]
    a = json.load(open(S62.RES("calme"), encoding="utf-8"))
    good = [d for d in sc if d["B1"] and d["B2"]]
    best = min(good, key=lambda d: d["energy_median"])
    out = {"passing": {"count": len(good), "of": len(sc), "m2_over_alpha": [min(d["m2_over_alpha"] for d in good), max(d["m2_over_alpha"] for d in good)], "a0": [min(d["a0"] for d in good), max(d["a0"] for d in good)], "least_energy": {k: best[k] for k in ("m2_over_alpha", "a0", "median", "scatter", "light", "energy_median", "energy_share", "core_kpc")}}}
    wide = min((d for d in good if d["core_covers"] >= 0.9), key=lambda d: d["energy_median"])
    out["passing"]["least_energy_stars_inside"] = {k: wide[k] for k in ("m2_over_alpha", "a0", "median", "scatter", "light", "energy_median", "energy_share", "core_kpc", "core_covers", "no_phonon")}
    sets = {"authors": (S62.PUB["m2_over_alpha"], S62.PUB["a0"] / 1e-10), "inside": (wide["m2_over_alpha"], wide["a0"]), "best": (best["m2_over_alpha"], best["a0"])}
    win = a["window"][0]
    for name, (q, a0) in sets.items():
        mod = S62.Model(q, a0)
        s = ref.both(mod)[0]
        x = phonon_energy(ref, mod, s)
        out[name] = {"m2_over_alpha": q, "a0": a0, "supernovae": supernovae(items, ref, mod, s), "energy_without_compression": np.percentile(no_compression(ref, mod, s), (16, 50, 84)).tolist(), "phonon_work": np.percentile(x, (16, 50, 84)).tolist(), "drops": drops(items, ref, mod, s, (win[0], win[1])), "energy_conserved": conserved(items, mod, ref)}
        save(out)
        print(name, json.dumps(out[name], default=float), flush=True)
    out["beta"] = {}
    for b in (1.5, 2.5):
        for name, (q, a0) in sets.items():
            mod = S62.Model(q, a0, beta=b)
            d = S62.digest(S62.score(ref, mod, ref.both(mod)[0]))
            out["beta"][f"{name}_{b}"] = {k: d[k] for k in ("n", "median", "scatter", "light", "energy_share", "energy_median", "B1", "B2", "B3")}
    print(out["beta"], flush=True)
    # random masses and concentrations of the haloes: 0.15 dex and 0.11 dex
    rng = np.random.default_rng(56)
    alt = []
    for n, h, t in items:
        k = S62.K76.halo(h["m200"] * 10 ** rng.normal(0, 0.15))
        alt.append((n, {**k, "rs": k["rs"] / 10 ** rng.normal(0, 0.11)}, t))
    S = S62.Sample(alt)
    out["random_haloes"] = {}
    for name, (q, a0) in sets.items():
        mod = S62.Model(q, a0)
        d = S62.digest(S62.score(S, mod, S.both(mod)[0]))
        out["random_haloes"][name] = {k: d[k] for k in ("n", "median", "scatter", "light", "energy_share", "energy_median", "B1", "B2", "B3")}
    # witness: the ordinary halo alone, without any superfluid
    v = []
    for i, (n, h, t) in enumerate(items):
        r = t["r"] / 1e3
        gb = G * np.interp(t["r"], *t["gal"]) / r**2
        v.append(np.mean(np.log10((gb + np.interp(r, ref.r[i], ref.mn[i]) * G / r**2) / (S62.M.nu(gb / S62.M.A0) * gb))))
    d = np.percentile(v, (16, 50, 84))
    out["ordinary_halo"] = {"median": float(d[1]), "scatter": float((d[2] - d[0]) / 2), "B1": bool(abs(d[1]) <= P["stars"]["median"] and (d[2] - d[0]) / 2 <= P["stars"]["scatter"])}
    # a mass m compatible with everything ? S = (sigma/m) / m^4
    o = a["overlap"]
    out["mass_window"] = {"m_ev": [o["m_min_clusters"], o["m_max_galaxies"]], "sigma_over_m": [[w * m**4 for w in win] for m in (o["m_min_clusters"], o["m_max_galaxies"])]}
    save(out)
    print(out["random_haloes"], out["ordinary_halo"], out["mass_window"])


if __name__ == "__main__":
    main()
