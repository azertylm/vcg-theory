#!/usr/bin/env python3
"""Note V44, tour 26 : contrôles ajoutés après coup, une fois le résultat du script 74 connu (section 55).

    python scripts/75_tour26_controles_v44.py    # environ 5 min
Sortie : results/tour26_controles_apres_coup_v44.json

1. Forme complète du profil de lentillage (bosse, creux, retour), sans la fenêtre de 0,8 à 1,5 R_b.
2. Puissance en 2035 quand un seul réglage de la règle A est libre, et pour d'autres largeurs en masse.
3. Seuils qui donneraient une baisse de 15 à 21 %, et effet de la masse du halo.
4. Temps de chute de l'enveloppe et énergie, en unités physiques.
5. Règle B : pourquoi elle s'ajuste, et où elle place le bord.
"""
import importlib.util
import json
import math
import multiprocessing as mp
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour26_controles_apres_coup_v44.json")
_s = importlib.util.spec_from_file_location("bu74", os.path.join(BASE, "scripts", "74_tour26_bulle_v44.py"))
B = importlib.util.module_from_spec(_s)
_s.loader.exec_module(B)
R, G, RG, LG = B.R, B.G, B.RG, B.LG
MSUN_KMS2_ERG = 1.98841e43
KPC_KMS_GYR = 0.9777922


class One(B.Power):
    """Rule A with a single free shape parameter: threshold (0), wall (1), envelope edge (2) or residual dust (3)."""

    free = None

    def signal(self, name, p):
        if name == "one":
            x = [None] * 4
            x[self.free] = p[9]
            q = B.soft_shape([0.5 if v is None else v for v in x])
            name = {k: v for i, (k, v) in enumerate(q.items()) if i == self.free}
        return super().signal(name, p)

    def z1(self):
        y = self.signal("LCDM", B.T.P0)
        W = np.linalg.inv(np.linalg.cholesky(self.cov(y)))
        gauss = np.r_[B.T.GAUSS, False]
        lo, hi = np.r_[-5.0, -5, 0, -5, -5, -5, -5, self.env[0], self.env[0], 0], np.r_[5.0, 5, 1, 5, 5, 5, 5, self.env[1], self.env[1], 1]
        r = B.minimise(lambda p: np.r_[W @ (y - self.signal("one", p)), p[gauss]], gauss, lo, hi, 6, 77)
        return math.sqrt(2 * r.cost), float(r.x[9])


def _one(i):
    P = One(("blue",))
    P.free = i
    z, x = P.z1()
    k = list(B.soft_shape([0.5] * 4))[i]
    return ("threshold", "wall", "envelope_edge", "residual")[i], {"Z": z, "value": B.soft_shape([x] * 4)[k]}


def _width(s):
    B.R["mass_width_dex"] = s
    return str(s), B.Power(("blue",)).z("LCDM", B.shape("A"))["Z"]


def shape_of_profile(rule="A", e=0.01, dm=0.0):
    mb, lms, lm = B.reference()
    ml = mb + B.halo(lm + dm, 0.0)[0]
    m, q = B.bubble(mb, lm + dm, 0.0, e, full=True, **B.shape(rule))
    r = np.geomspace(40, 2500, 2400)
    x = B.proj(m, r) / B.proj(ml, r)
    i = int(np.argmax(np.where(r < 1.2 * q["rb"], x, -9)))
    j = i + int(np.argmin(x[i:]))
    return {"m200": 10 ** (lm + dm), "drop": B.drop(m), "LCDM_drop": B.drop(ml), "bump": float(x[i]), "bump_radius_kpc": float(r[i]), "hole": float(x[j]), "hole_radius_kpc": float(r[j]),
            "back_within_5_percent_kpc": float(r[np.flatnonzero(np.abs(x - 1) > 0.05)[-1]])}


def main():
    o = {"script": "scripts/75_tour26_controles_v44.py", "profile": {str(d): shape_of_profile(dm=d) for d in (-0.2, 0.0, 0.2)}, "profile_uniform": shape_of_profile("D")}
    mb, lms, lm = B.reference()
    rho = np.geomspace(20, 100, 801)
    d = np.array([B.drop(B.bubble(mb, lm, 0.0, 0.01, rho=x)) for x in rho])
    k = rho[(d >= 0.15) & (d <= 0.21)]
    o["thresholds_giving_15_21_percent"] = [float(k[0]), float(k[-1])] if len(k) else None
    o["threshold_giving_18_percent"] = float(rho[np.argmin(np.abs(d - 0.18))])
    _, q = B.bubble(mb, lm, 0.0, 0.01, full=True)
    U0, U1, U2 = (B.energy(x, mb) for x in (q["halo"], q["dust"], B.dust(q["halo"], q["r200"], q["rb"], "lost")))
    ro = 3 * q["r200"]
    x = 0.5 * (q["rb"] + ro)
    t = math.pi / (2 * math.sqrt(2)) * math.sqrt(x**3 / (G * (mb + np.interp(math.log(x), LG, q["dust"])))) * KPC_KMS_GYR
    o["energy"] = {"binding_erg": abs(U0) * MSUN_KMS2_ERG, "envelope_erg": (U1 - U0) * MSUN_KMS2_ERG, "lost_erg": (U2 - U0) * MSUN_KMS2_ERG, "envelope_over_lost": (U1 - U0) / (U2 - U0),
                   "supernovae_erg": 10**lms / 100 * 1e51, "supernovae_note": "one supernova of 1e51 erg per 100 Msun of stars, all of it given to the dust"}
    o["fall_time"] = {"radius_kpc": x, "newtonian_free_fall_gyr": t}
    with mp.Pool(2) as pool:
        o["one_free_parameter"] = dict(pool.imap(_one, range(4)))
        o["mass_width"] = dict(pool.imap(_width, (0.1, 0.3), chunksize=1))
    with open(B.OUT, encoding="utf-8") as fh:
        D = json.load(fh)["data"]
    o["rule_B"] = {}
    for n in ("color", "li"):
        p = D[n]["B"]["parameters"]
        if n == "li":
            a = B.R21["li2026"]["log10_mstar_range"]
            ms = a[0] + p["mass"] * (a[1] - a[0])
            lb, dm = ms + math.log10(1 + B.S.f_cold(ms)) + B.R21["baryon_blue_dex"] * p["baryon"], B.R19["common_mass_prior_dex"] * p["halo"] - 0.5 * B.R19["red_blue_prior_dex"][0] * p["rb"]
        else:
            a = B.R21["brouwer2021_types"]["log10_mgal"]
            lg = a[0] + a[1] * p["mass"]
            ms, lb, dm = float(B.S.lms_of_mgal(lg)), lg + B.R21["baryon_blue_dex"] * p["baryon"], B.SH * p["halo"]
        e = 10 ** (B.NU["log10_e"][0] + B.NU["log10_e"][1] * p["e"])
        lh = float(B.S.m200("blue", np.array([ms]))[0]) + dm
        o["rule_B"][n] = {"edge_kpc": B.edge(10**lb, B.halo(lh, B.R19["concentration_prior_dex"] * p["conc"])[0], e, "equal", None), "log10_mb": lb, "log10_m200": lh, "log10_e": math.log10(e),
                          "LCDM_concentration_sigma": D[n]["LCDM"]["parameters"]["conc"], "B_concentration_sigma": p["conc"]}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    print(json.dumps(o, indent=1))


if __name__ == "__main__":
    main()
