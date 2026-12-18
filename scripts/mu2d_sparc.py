"""Ajustement direct de mu_2D sur SPARC (données locales data/sparc/) et pente Sigma_0 (exploratoire).

Méthode simple : Upsilon_disque = 0,5, Upsilon_bulbe = 0,7, distance, inclinaison et M/L non ajustées par galaxie.
La dispersion de 0,0570 dex de constants.yaml vient de l'ajustement hiérarchique de 06_sparc_fit.py (paramètres de nuisance
ajustés) : elle n'est pas comparable à celle d'ici. Sigma_0 = Mb / (2 pi Rd^2), Mb = Upsilon_* L[3.6] + 1,33 M_HI.

Usage : python scripts/mu2d_sparc.py [--sparc-dir data/sparc]
"""
import argparse
import glob
import math
import os
import random

import numpy as np
import yaml

KPC = 3.0856775814913673e19
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UD, UB = 0.5, 0.7


def mu_2d(x):
    s = np.sqrt(2.0 * x)
    return 1.0 - (1.0 + s) * np.exp(-s)


def nu_2d(y):
    """Inverse numérique de x mu_2D(x) = y (Newton vectorisé), nu = x / y."""
    y = np.asarray(y, float)
    x = np.where(y < 0.2, np.sqrt(y), y + np.sqrt(y))
    for _ in range(60):
        f = x * mu_2d(x) - y
        df = mu_2d(x) + x * np.exp(-np.sqrt(2.0 * x))
        x = x - f / df
    return x / y


def read_table(path):
    out, started = {}, 0
    for line in open(path, encoding="utf-8"):
        if line.startswith("---"):
            started += 1
            continue
        if started >= 4 and len(line.split()) >= 19:
            c = line.split()  # les colonnes réelles du fichier ne suivent pas les octets annoncés : découpage par espaces
            out[c[0]] = dict(L=float(c[7]), Rd=float(c[11]), MHI=float(c[13]), inc=float(c[5]), Q=int(c[17]))
    return out


def load(sparc_dir):
    table = read_table(os.path.join(sparc_dir, "SPARC_Lelli2016c.mrt"))
    gal = {}
    for f in sorted(glob.glob(os.path.join(sparc_dir, "*_rotmod.dat"))):
        name = os.path.basename(f)[: -len("_rotmod.dat")]
        d = np.loadtxt(f, comments="#")
        if name not in table or d.ndim != 2 or table[name]["Q"] >= 3 or table[name]["inc"] < 30:
            continue  # même sélection que 06_sparc_fit.py : Q < 3, inclinaison >= 30 deg
        R, V, eV, Vg, Vd, Vb = (d[:, i] for i in range(6))
        vb2 = Vg * np.abs(Vg) + UD * Vd**2 + UB * Vb**2
        m = (V > 0) & (eV <= 0.1 * V) & (vb2 > 0)
        if m.sum() < 2:
            continue
        gbar = vb2[m] * 1e6 / (R[m] * KPC)
        gobs = V[m] ** 2 * 1e6 / (R[m] * KPC)
        gal[name] = (gbar, gobs, table[name])
    return gal


def slope(x, y):
    x, y = np.asarray(x), np.asarray(y)
    return float(np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean()) ** 2))


def run(sparc_dir, a0, n_boot=2000, seed=1):
    gal = load(sparc_dir)
    res_all = np.concatenate([np.log10(go) - np.log10(gb * nu_2d(gb / a0)) for gb, go, _ in gal.values()])
    rows = []
    for name, (gb, go, t) in gal.items():
        deep = gb < a0
        if deep.sum() < 3 or t["Rd"] <= 0:
            continue
        mb = UD * t["L"] * 1e9 + 1.33 * t["MHI"] * 1e9
        fgas = 1.33 * t["MHI"] * 1e9 / mb if mb > 0 else 0.0
        rows.append((math.log10(mb / (2 * math.pi * (t["Rd"] * 1e3) ** 2)), float(np.mean((np.log10(go) - np.log10(gb * nu_2d(gb / a0)))[deep])), fgas))
    rows = np.array(rows)
    rng = random.Random(seed)

    def fit(sel):
        r = rows[sel]
        s = slope(r[:, 0], r[:, 1])
        bs = []
        for _ in range(n_boot):
            idx = [rng.randrange(len(r)) for _ in range(len(r))]
            bs.append(slope(r[idx, 0], r[idx, 1]))
        return s, float(np.std(bs)), len(r)

    return dict(n_galaxies=len(gal), n_points=int(res_all.size),
                rms_dex_simple_fixed_YML=float(np.sqrt(np.mean(res_all**2))), mean_resid_dex=float(res_all.mean()),
                slope_all=fit(np.ones(len(rows), bool)), slope_gas_dominated=fit(rows[:, 2] > 0.7) if (rows[:, 2] > 0.7).sum() > 5 else None)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sparc-dir", default=os.path.join(BASE, "data", "sparc"))
    a = ap.parse_args()
    with open(os.path.join(BASE, "constants.yaml"), encoding="utf-8") as f:
        a0 = yaml.safe_load(f)["fundamental_constants"]["a0_2d_si"]
    r = run(a.sparc_dir, a0)
    for k, v in r.items():
        print(f"{k:<28}: {v}")
