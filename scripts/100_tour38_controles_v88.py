#!/usr/bin/env python3
"""Note V88, tour 38 : contrôles ajoutés après coup, une fois le résultat connu.

    python scripts/100_tour38_controles_v88.py    # environ 2 min
Sortie : results/tour38_controles_apres_coup_v88.json

1. Le verdict sans KROSS, et avec des erreurs de masse deux fois plus larges. 2. RC100 lu dans l'autre sens (part de matière noire prédite
par g_bar au lieu de g_obs). 3. Le désaccord des relevés à la même époque. 4. La précision de masse qu'il faudrait pour trancher. 5. L'inertie venue du vide.
"""
import copy
import importlib.util
import json
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour38_controles_apres_coup_v88.json")
_s = importlib.util.spec_from_file_location("in99", os.path.join(BASE, "scripts", "99_tour38_inertie_v88.py"))
M = importlib.util.module_from_spec(_s)
sys.modules["in99"] = M
_s.loader.exec_module(M)


def short(s):
    f = {k: M.fit(s, k) for k in ("constant", "hubble", "power")}
    return {"delta_constant_minus_hubble": f["constant"]["m2lnL"] - f["hubble"]["m2lnL"], "gamma": f["power"]["gamma"], "offsets_constant_dex": f["constant"]["mass_offsets_dex"], "offsets_hubble_dex": f["hubble"]["mass_offsets_dex"]}


def rc100_reverse():
    """f_DM = exp(-sqrt(g_bar / a0)) with the measured g_bar as abscissa; the error of f enters both sides."""
    d = M.rc100()
    lb = d["lg"] + np.log(np.clip(d["y"], 0.02, 1))
    f = 1 - d["y"]

    def c(la, s):
        x = np.exp(0.5 * (lb - la))
        p = np.exp(-x)
        sl = 0.5 * x * p                                               # -dp / d ln g_bar
        v = (d["sy"] * (1 - sl / np.clip(d["y"], 0.02, 1))) ** 2 + (sl * d["sg"]) ** 2 + s * s
        return float(np.sum((f - p) ** 2 / v + np.log(v)))
    t, g = np.geomspace(0.003, 0.6, 40), np.linspace(-2, 3, 251)
    best = {k: min(c(a + M.LAWS[k](d["z"], None), s) for a in g for s in t) for k in ("constant", "hubble")}
    o = {"delta_constant_minus_hubble": best["constant"] - best["hubble"]}
    for n, lo, hi in (("low_z", 0, 1.2), ("high_z", 1.2, 9)):
        m = (d["z"] >= lo) & (d["z"] < hi)

        def cm(la, s):
            x = np.exp(0.5 * (lb[m] - la))
            p = np.exp(-x)
            sl = 0.5 * x * p
            v = (d["sy"][m] * (1 - sl / np.clip(d["y"][m], 0.02, 1))) ** 2 + (sl * d["sg"][m]) ** 2 + s * s
            return float(np.sum((f[m] - p) ** 2 / v + np.log(v)))
        q = np.array([min(cm(a, s) for s in t) for a in g])
        i = int(np.argmin(q))
        k = g[q <= q[i] + 1]
        o[n] = {"a0": float(np.exp(g[i])), "range_68": [float(np.exp(k[0])), float(np.exp(k[-1]))]}
    return o


def vacuum_inertia():
    """Milgrom 1999: inertia from the temperature felt in the vacuum, a0 = 2 c^2 sqrt(Lambda / 3) = 2 c H0 sqrt(Omega_Lambda), constant in time."""
    H0 = 100 * M.Q7["h_reference"] * 1e3 / 3.0857e22
    a = 2 * 2.99792458e8 * H0 * math.sqrt(M.OL)
    return {"a0_predicted_1e-10": a * 1e10, "over_measured": a * 1e10 / M.Z["sparc"]["a0"]}


def main():
    s, m, r, k = M.sparc(), M.muse(), M.rc100(), M.kross()
    o = {"script": "scripts/100_tour38_controles_v88.py", "without_kross": short([s, m, r])}
    w = [copy.deepcopy(x) for x in (s, m, r, k)]
    for x in w:
        x["sys"] = 2 * x.get("sys", M.Z["mass_dex"] * M.LN10)
    o["mass_errors_doubled"] = short(w)
    o["official_offset_penalty"] = None
    with open(M.OUT, encoding="utf-8") as fh:
        off = json.load(fh)["official"]
    sig = [M.Z["sparc"]["mass_dex"]] + 3 * [M.Z["mass_dex"]]
    o["official_offset_penalty"] = {k2: float(sum((a / b) ** 2 for a, b in zip(off[k2]["mass_offsets_dex"], sig))) for k2 in ("constant", "hubble")}
    o["rc100_reverse"] = rc100_reverse()
    same = {"kross": M.alone(k), "rc100": M.alone(r, 0, 1.2)}
    a = {"kross": same["kross"]["a0"], "rc100": same["rc100"]["a0"], "muse": float(np.interp(0.85, m["z"], np.exp(m["y"])))}
    o["a0_near_z_0p85"] = a
    o["spread_dex"] = math.log10(max(a.values()) / min(a.values()))
    # accuracy needed: a0 ratio of the two laws, turned into baryonic mass with the leverage used for MUSE
    o["needed_mass_accuracy_3sigma_dex"] = {str(z): float(math.log10(M.E(z)) / Z / 3) for z in (1.0, 2.0) for Z in (M.Z["muse"]["leverage"],)}
    o["vacuum_inertia"] = vacuum_inertia()
    o["hubble_law_factor"] = {str(z): float(M.E(z)) for z in (0.85, 1.0, 2.0, 3.0)}
    return o


if __name__ == "__main__":
    q = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(q, fh, indent=1)
    print(json.dumps(q, indent=1))
