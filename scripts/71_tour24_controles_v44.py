#!/usr/bin/env python3
"""Note V44, tour 24 : contrôles ajoutés après avoir vu le résultat (section 51).

    python scripts/71_tour24_controles_v44.py convert AXIONLIMITS   # projections d'après 2035 pour l'axion
    python scripts/71_tour24_controles_v44.py                       # environ 10 s
Sortie : results/tour24_controles_v44.json
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour24_controles_v44.json")
FL = os.path.join(BASE, "data", "literature", "projections_later.npz")
_s = importlib.util.spec_from_file_location("pj70", os.path.join(BASE, "scripts", "70_tour24_projections_v44.py"))
J = importlib.util.module_from_spec(_s)
_s.loader.exec_module(J)
P, R, FAM = J.P, J.R, J.FAM
LATER = ("DMRadio", "ADMX_Projected", "ALPHA", "MADMAX", "DALI", "BREAD", "BabyIAXO_RADES", "FLASH", "IAXO", "SRF")


def convert(ax):
    p = os.path.join(ax, "limit_data", "AxionPhoton", "Projections")
    o = {}
    for f in LATER:
        d = P.read(os.path.join(p, f + ".txt"))
        o[f] = d[:: max(1, len(d) // 2000)]
    np.savez_compressed(FL, **o)


def main():
    o = J.Open()
    out = {"script": "scripts/71_tour24_controles_v44.py"}
    # 1. every published project succeeds, even after 2035: no date, p = 1, own discovery zones and chances
    z = np.load(FL)
    v, C = "claude", o.curves("claude")
    x = o.f[1][0]
    gc = math.log10(P.R["axion"]["g_over_c_m"]["value"])
    ax = {f: P.curve(z[f], x, -5) - gc - x for f in LATER}
    s = J.shifts(v)
    pd = R["p_discovery"][v]
    y = o.f[1][1]
    cov = {f: float(o.w[1] @ (y >= c)) for f, c in ax.items()}
    allc = np.min(list(ax.values()), 0)
    full = dict(C)
    full["xlzd"] = o.curves("gemini")["xlzd"]
    full["darkside"] = o.curves("gemini")["darkside"]
    D = J.identify(o, full, {k: 1.0 for k in full}, v, "product")
    D[1] = float(o.w[1] @ (y >= allc + s["admx"])) * pd["clean"]
    g = J.coverage(o, full)
    g[1] = float(o.w[1] @ (y >= allc))
    out["all_projects_any_date"] = dict(J.summary(D, J.SHARE[v], v), coverage=dict(zip(FAM, g)), axion_coverage_alone=cov)
    # 2. choices adopted by hand
    p, base = R["p_reach"][v], float(J.SHARE[v] @ J.identify(o, C, R["p_reach"][v], v, "product"))
    r = {"base": base}
    keep = list(R["ctao"]["mass_gev"])
    R["ctao"]["mass_gev"] = [200, 20000]
    r["ctao_200gev_20tev"] = float(J.SHARE[v] @ J.identify(o, o.curves(v), p, v, "product"))
    R["ctao"]["mass_gev"] = keep
    for f in (0.1, 10.0):
        q = {k: (c - math.log10(f) if k in ("oscura", "damicm") else c) for k, c in C.items()}
        r[f"skipper_x{f:g}"] = float(J.SHARE[v] @ J.identify(o, q, p, v, "product"))
    for d in (1.0, 5.0):
        ex = {k: math.log10(d / R["discovery_shift"]["counting"]) for k in C if J.KIND[k] == "counting"}
        r[f"counting_shift_{d:g}"] = float(J.SHARE[v] @ J.identify(o, C, p, v, "product", extra=ex))
    out["choices"] = r
    # 3. Gemini's two missed bets under other readings
    G = o.curves("gemini")
    lit = np.log10(R["warm_kev"]["gemini"]) >= o.f[3][0]
    out["readings"] = {"g_c_without_elt": J.coverage(o, G, drop=("elt",))[2], "g_d_mass_taken_literally": float(o.w[3] @ lit), "sterile_open_mass_range_kev": [float(10 ** o.f[3][0].min()), float(10 ** o.f[3][0].max())],
                       "xrism_top_mass_kev": float(o.z["xrism"][o.z["xrism"][:, 1] < 1e-5, 0].max() / 1e3)}
    # 4. ADMX as one experiment
    q = {k: c for k, c in C.items() if k not in ("admx", "admx_efr")}
    out["loss_without_admx_total"] = base - float(J.SHARE[v] @ J.identify(o, q, p, v, "product"))
    return out


if __name__ == "__main__":
    if sys.argv[1:2] == ["convert"]:
        convert(sys.argv[2])
        sys.exit()
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(json.dumps(o, indent=1, ensure_ascii=False))
