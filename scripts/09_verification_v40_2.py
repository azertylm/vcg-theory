"""
09_verification_v40_2.py
------------------------
Vérifications numériques de la note V40.2 (Résultats 359 et 362 ; Résultat 357 pour le ratio du 10e no-go).
Constantes : constants.yaml (section v40_2). Fonctions mu_2D et Q2 : 08_verification_v38_3.py (Q2 avec le facteur 1/15).

Périmètre : ces contrôles testent de l'arithmétique fermée. Ils ne recalculent pas les pentes Sigma_0 sur les
échantillons SPARC/WALLABY, ni les prédictions de lentillage Euclid/KiDS, ni les rapports signal/bruit : « non recalculé ».
"""
import importlib.util
import math
import os

import yaml

BASE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("v38_3", os.path.join(BASE, "08_verification_v38_3.py"))
v38 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(v38)

PC, KPC, G, MSUN, C = v38.PC_TO_M, v38.KPC_TO_M, v38.G_NEWTON, v38.M_SUN, v38.C_LIGHT


def load():
    with open(os.path.join(BASE, "..", "constants.yaml"), encoding="utf-8") as f:
        return yaml.safe_load(f)


def sigma0_ml_bias(sigma_ml: float, mean_f_star_sq: float, sigma_sigma0: float) -> float:
    """Biais de pente Sigma_0 (dex/dex) dû à une erreur sigma_ML sur Upsilon_* : -1/2 <f*^2> (sigma_ML/sigma_Sigma0)^2."""
    return -0.5 * mean_f_star_sq * (sigma_ml / sigma_sigma0) ** 2


def nogo10_ratio(a0: float, h0_km_s_mpc: float) -> float:
    """|Q_FLRW(0)| / |Q_gal(a0)| = 6 (H0/c)^2 / [2 (a0/c^2)^2]."""
    h0 = h0_km_s_mpc * 1e3 / (1e6 * PC)
    return 6.0 * (h0 / C) ** 2 / (2.0 * (a0 / C ** 2) ** 2)


def sigma_m(a0: float) -> float:
    """Sigma_M = a0 / (2 pi G), en Msun/pc^2."""
    return a0 / (2.0 * math.pi * G) * PC ** 2 / MSUN


def run_and_return() -> dict:
    c = load()
    f, v = c["fundamental_constants"], c["v40_2"]
    a0 = f["a0_2d_si"]
    bias = {k: round(sigma0_ml_bias(d["sigma_ml"], d["mean_f_star_sq"], v["sigma0_slope_sigma_dex"]), 4)
            for k, d in v["ml_bias_cases"].items()}
    return {
        "Sigma_M_Msun_pc2": round(sigma_m(a0), 1),
        "Sigma0_ML_bias_dex_per_dex": bias,
        "Sigma0_ML_bias_fraction_of_LCDM_signal": {
            k: round(abs(b) / abs(v["sigma0_slope_lcdm_dex_per_dex"]), 3) for k, b in bias.items()},
        "nogo10_Q_FLRW_over_Q_gal": round(nogo10_ratio(a0, v["h0_km_s_mpc"]), 1),
    }


if __name__ == "__main__":
    for k, val in run_and_return().items():
        print(f"{k:<42}: {val}")
