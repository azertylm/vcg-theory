#!/usr/bin/env python3
"""Note V44, tour 15, étape 1 : calage des quatre règles de phase, sans les satellites d'Andromède (section 30).

    python scripts/46_tour15_regles_v44.py        # quelques secondes
Sortie : results/tour15_calage_v44.json (seuils figés avant l'ouverture du test caché)

R1 (Gemini) : f_HI >= f0 et g_int/g_ext >= r0.      R2 (Gemini) : M_bar >= M0 et Sigma_b <= Sigma_max.
R3 (Claude) : M_bar >= M0 et g_int/g_ext >= r0.     R4 (Claude) : M_bar/M200(M*) >= f1 et g_int/g_ext >= r0.
"""
import csv
import importlib.util
import json
import math
import os

import numpy as np
import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour15_calage_v44.json")


def _load(name, file):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", file))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


N = _load("naines44", "44_tour14_naines_v44.py")
K = N.K
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    R15 = yaml.safe_load(fh)["round15"]
SI = 1e6 / (N.KPC)                       # (km/s)^2/kpc -> m/s^2
A12 = 1.2e-10
FIELD = R15["field_external_a0"] * A12
UPS = N.P["upsilon_v"]["median"]
V_MW = N.P["v_mw_kms"][0]
RULES = {"R1": ("f_hi", ">=", "ratio", ">="), "R2": ("mbar", ">=", "sigma_b", "<="), "R3": ("mbar", ">=", "ratio", ">="), "R4": ("f_halo", ">=", "ratio", ">=")}
GRID = {"f_hi": np.geomspace(1e-4, 0.9, 121), "ratio": np.geomspace(1e-3, 1e3, 181), "mbar": np.geomspace(1e3, 1e12, 181), "sigma_b": np.geomspace(1, 1e5, 121),
        "f_halo": np.geomspace(1e-5, 1, 151)}
CLASSES0 = ("dsph", "tdg", "elliptical", "cluster", "globular")


def m200(mstar):
    return 10 ** K.log_m200(math.log10(mstar))


def obj(name, cls, mstar, mhi, rh, gext, mbar=None, f_halo=None):
    """All quantities of the four rules; rh in kpc, gext in m/s^2."""
    mb = mstar + 1.33 * mhi if mbar is None else mbar
    gi = K.G * 0.5 * mb / (1.305 * rh) ** 2 * SI
    return {"name": name, "class": cls, "mstar": mstar, "mbar": mb, "rh_kpc": rh, "f_hi": mhi / (mstar + mhi) if mhi else 0.0, "g_int": gi, "g_ext": gext, "ratio": gi / gext,
            "sigma_b": mb / (2 * math.pi * (1e3 * rh) ** 2), "f_halo": mb / m200(mstar) if f_halo is None else f_halo}


def sparc(field=FIELD):
    out = []
    with open(os.path.join(BASE, "data", "sparc", "SPARC_Lelli2016c.mrt"), encoding="utf-8") as f:
        lines = f.read().splitlines()
    k = max(i for i, x in enumerate(lines) if x.startswith("------"))
    for x in lines[k + 1:]:
        p = x.split()
        if len(p) >= 18:
            out.append(obj(p[0], "sparc", 0.5e9 * float(p[7]), 1e9 * float(p[13]), float(p[9]), field))
    return out


def tidal_dwarfs(radius=1.68):
    """Half-mass radius of an exponential gas disc (1.68 h); external field V_host^2 / d with V_host^4 = G M_host a0."""
    out = []
    for n, t in R15["tidal_dwarfs"]["objects"].items():
        v2 = math.sqrt(K.G * t["m_host"] * K.A0)
        out.append(obj(n, "tdg", t["mstar"], t["mhi"], radius * t["h_over_rout"] * t["r_out"], v2 / t["d_host"] * SI))
        out[-1]["ratio_newtonian_published"] = t["g_ni"] / t["g_ne"]
        out[-1]["mbar_published"] = t["mbar_published"]
    return out


def calibration(field=FIELD):
    out = sparc(field) + tidal_dwarfs()
    for k, w in N.dwarfs().items():
        if k in N.P["main_sample"]:
            out.append(obj(w["name"], "dsph", UPS * w["L"], 0.0, w["a"] / N.KPC, N.g_ext(V_MW, w["d"])))
    e = R15["slow_rotators"]
    for n, (d, mk, lre, mhi, up, _) in e["objects"].items():
        out.append(obj(n, "elliptical", e["mstar_over_lk"] * 10 ** (0.4 * (e["mk_sun"] - mk)), 10**mhi, 10**lre / 206264.8 * d * 1e3, field))
        out[-1]["hi_upper_limit"] = up
    for n, (m5, f5, f2, r5) in R15["clusters"]["objects"].items():
        out.append(obj(n, "cluster", m5 * 1e14 * f5, 0.0, 0.5 * r5 / 1.305, field, f_halo=f2))
    with open(os.path.join(BASE, R15["globular_clusters"]["file"]), encoding="utf-8") as f:
        for r in csv.DictReader(x for x in f if x[0] != "#"):
            ms = R15["globular_clusters"]["upsilon_v"] * 10 ** (0.4 * (N.P["sun_mv"] - float(r["M_V"])))
            out.append(obj(r["name"], "globular", ms, 0.0, float(r["rhalf_physical"]) / 1e3, N.g_ext(V_MW, float(r["distance_gc"]))))
    return out


def apply(rule, th, objs):
    """Phase given by the rule (True: phi = 1)."""
    a, sa, b, sb = RULES[rule]
    x, y = (np.array([o[k] for o in objs]) for k in (a, b))
    return (x >= th[0] if sa == ">=" else x <= th[0]) & (y >= th[1] if sb == ">=" else y <= th[1])


def accuracy(phase, objs):
    cls = np.array([o["class"] for o in objs])
    per = {c: float(np.mean(~phase[cls == c])) for c in CLASSES0}
    one = float(np.mean(phase[cls == "sparc"]))
    return {"raw": float(np.mean(phase == (cls == "sparc"))), "balanced": 0.5 * (one + float(np.mean(list(per.values())))), "sparc": one, **per,
            "tdg_errors": int(np.sum(phase[cls == "tdg"]))}


def calibrate(rule, objs):
    """Thresholds of highest balanced accuracy; ties: the maximiser closest to the centroid of the optimal zone (log)."""
    a, _, b, _ = RULES[rule]
    s = np.array([[accuracy(apply(rule, (p, q), objs), objs)["balanced"] for q in GRID[b]] for p in GRID[a]])
    I = np.argwhere(s >= s.max() - 1e-12)
    i, j = I[((I - I.mean(0)) ** 2).sum(1).argmin()]
    return float(GRID[a][i]), float(GRID[b][j]), {"zone_1": [float(GRID[a][I[:, 0].min()]), float(GRID[a][I[:, 0].max()])], "zone_2": [float(GRID[b][I[:, 1].min()]), float(GRID[b][I[:, 1].max()])]}


def newtonian_ratio(objs):
    """Same objects with a like-for-like ratio: Newtonian internal over Newtonian external field (published values for the tidal dwarfs)."""
    out = []
    for o in objs:
        x = o["g_ext"] / K.A0_SI
        gn = o["g_ext"] * float(N.AU.mu2d(x))
        out.append({**o, "ratio": o.get("ratio_newtonian_published", o["g_int"] / gn)})
    return out


def main():
    objs = calibration()
    out = {"script": "scripts/46_tour15_regles_v44.py", "counts": {c: sum(o["class"] == c for o in objs) for c in ("sparc",) + CLASSES0}, "rules": {}, "trivial": {}}
    for lab, ph in (("all_phi_0", np.zeros(len(objs), bool)), ("all_phi_1", np.ones(len(objs), bool))):
        out["trivial"][lab] = accuracy(ph, objs)
    c = R15["criteria"]
    for r in RULES:
        p, q, z = calibrate(r, objs)
        a = accuracy(apply(r, (p, q), objs), objs)
        out["rules"][r] = {"thresholds": [p, q], **z, "calibrated": a, "start": accuracy(apply(r, R15["start_thresholds"][r], objs), objs),
                           "passes_calibration": bool(min(a["raw"], a["balanced"]) >= c["accuracy"] and a["tdg_errors"] <= c["max_tdg_errors"]),
                           "misclassified": [o["name"] for o, h in zip(objs, apply(r, (p, q), objs)) if o["class"] not in ("sparc", "globular") and h]}
    out["field_variants"] = {}
    for k in (1 / 3, 3):
        v = calibration(FIELD * k)
        out["field_variants"][f"{k:.2f}"] = {r: accuracy(apply(r, calibrate(r, v)[:2], v), v)["balanced"] for r in RULES}
    nw = newtonian_ratio(objs)
    out["newtonian_ratio_variant"] = {}
    for r in ("R1", "R3", "R4"):
        p, q, z = calibrate(r, nw)
        out["newtonian_ratio_variant"][r] = {"thresholds": [p, q], **z, **accuracy(apply(r, (p, q), nw), nw), "start_tdg_errors": accuracy(apply(r, R15["start_thresholds"][r], nw), nw)["tdg_errors"]}
    keys = ("name", "mstar", "mbar", "mbar_published", "rh_kpc", "f_hi", "g_int", "g_ext", "ratio", "ratio_newtonian_published", "sigma_b", "f_halo")
    out["tidal_dwarfs"] = [{k: o[k] for k in keys} for o in objs if o["class"] == "tdg"]
    s = [o for o in objs if o["class"] == "sparc"]
    out["sparc_ranges"] = {k: [float(np.quantile([o[k] for o in s], q)) for q in (0, 0.05, 0.5, 0.95, 1)] for k in ("mbar", "f_hi", "ratio", "sigma_b", "f_halo")}
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(o["counts"], o["trivial"])
    for r, v in o["rules"].items():
        print(r, v["thresholds"], v["zone_1"], v["zone_2"], v["passes_calibration"], "\n   calé", v["calibrated"], "\n   départ", v["start"], "\n   erreurs", v["misclassified"])
    print(o["field_variants"])
    print(json.dumps(o["newtonian_ratio_variant"]))
    for t in o["tidal_dwarfs"]:
        print({k: (f"{x:.3g}" if isinstance(x, float) else x) for k, x in t.items()})
    print(o["sparc_ranges"])
