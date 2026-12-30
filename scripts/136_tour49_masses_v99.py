#!/usr/bin/env python3
"""Note V99, tour 49, volet D : la règle de la profondeur du tour 48 avec des masses plus récentes pour NGC 720, NGC 533 et NGC 5129.

    python scripts/136_tour49_masses_v99.py          # environ 5 s
Sortie : results/tour49_masses_v99.json

RGH 80 est absent de Sun et al. (2009) : son ancienne masse est gardée. Le rayon de comparaison des groupes devient r_2500, là où la masse est publiée.
"""
import importlib.util
import json
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour49_masses_v99.json")
_s = importlib.util.spec_from_file_location("t132", os.path.join(BASE, "scripts", "132_tour48_profondeur_v98.py"))
D = importlib.util.module_from_spec(_s)
sys.modules["t132"] = D
_s.loader.exec_module(D)
M, P, R = D.M, D.P, D.R
N = M.LIT["round49_masses"]
OLD_OBJECTS, OLD_TOTALS = D.objects, D.totals


def critical(h0, om=None, z=0.0):
    """Msun / kpc^3."""
    e2 = 1.0 if om is None else om * (1 + z) ** 3 + 1 - om
    return 3 * h0**2 * e2 / (8 * math.pi * M.G) / 1e9


def sphere(over, r_kpc, rho):
    return over * rho * 4 / 3 * math.pi * r_kpc**3


def new_masses(shift=0.0):
    """name -> comparison radius (kpc), total mass and gas mass inside it, or a function of the radius for the elliptical."""
    out, c = {}, N["groups_cosmology"]
    for n, q in N["groups"].items():
        r = q["r_2500"] + shift * q["r_err"]
        m = sphere(2500, r, critical(c["h0"], c["om"], q["z"]))
        out[n] = {"r": r, "total": m, "gas": q["gas_2500"] * m}
    for n, q in N["ellipticals"].items():
        rho, con = critical(q["h0"]), 10 ** q["log_c_vir"]
        rv = (q["m_vir"] / sphere(q["overdensity"], 1.0, rho)) ** (1 / 3)
        lk, re, _ = P["xray_ellipticals"][n][1:]
        ms = q["mstar_over_lk"] * lk * 1e11
        tot = lambda r, rv=rv, con=con, ms=ms, re=re, q=q: float((q["m_vir"] - ms) * D.mnfw(r / (rv / con)) / D.mnfw(con) + D.hernquist(ms, re, r / 1e3))  # noqa: E731
        m25 = 10 ** q["log_m_2500"]
        r25 = (m25 / sphere(2500, 1.0, rho)) ** (1 / 3)
        r = P["wells"]["xray_radius_re"] * re
        out[n] = {"r": r, "total": tot(r), "gas": q["gas_2500"] * m25, "gas_radius": r25, "r_vir": rv, "m_2500_recovered": tot(r25) / m25}
    return out


def apply(shift=0.0, gas=True):
    """Compare of round 48 with the new masses. The predicted phases follow from the baryons, gas included when it is measured again."""
    new = new_masses(shift)

    def objects(o=D.OFFICIAL):
        ob = OLD_OBJECTS(o)
        for n, q in new.items():
            ms = ob[n]["central"]
            re = P["groups"][n][2] if n in P["groups"] else P["xray_ellipticals"][n][2]
            sat = o["satellites"] * ms if n in P["groups"] else 0.0
            if gas:
                shape = (D.np.minimum(R, P["group_gas"]["cut_kpc"] / 1e3) / (q.get("gas_radius", q["r"]) / 1e3)) ** o["slope"]
                old = P["group_gas"][n][0] / q["r"] if n in P["groups"] else 1.0            # satellites keep their old radius of reference
                ob[n]["mb"] = D.hernquist(ms, re) + (q["gas"] + sat * old ** -o["slope"]) * shape
            ob[n]["rm"] = q["r"] / 1e3
        return ob

    def totals():
        m = OLD_TOTALS()
        m.update({n: q["total"] for n, q in new.items()})
        return m
    D.objects, D.totals = objects, totals
    try:
        return D.compare()
    finally:
        D.objects, D.totals = OLD_OBJECTS, OLD_TOTALS


def main():
    s0, r0 = D.compare()
    s1, r1 = apply()
    keep = ("phase", "measured", "decided", "ratio", "r_kpc", "m_total", "m_baryons", "depth")
    names = list(new_masses())
    return {"round48": s0, "round49": s1, "verdict_changed": s0["verdict"] != s1["verdict"],
            "objects": {n: {"old": {k: r0[n][k] for k in keep}, "new": {k: r1[n][k] for k in keep}} for n in names + ["RGH 80"]},
            "inputs": new_masses(), "controls": {"radius_minus_1_sigma": apply(-1.0)[0], "radius_plus_1_sigma": apply(1.0)[0], "old_baryons": apply(gas=False)[0]}}


if __name__ == "__main__":
    res = M.rnd(main())
    json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(res, indent=1, ensure_ascii=False))
