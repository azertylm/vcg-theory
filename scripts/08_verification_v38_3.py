"""
08_verification_v38_3.py
------------------------
Script de vérification numérique consolidé pour VCG V38.3 (Résultats 297 à 310).

Formules fermées, sans solveur : elles se recoupent avec 07_audit_v38.py, qui résout l'équation complète.
Toutes les constantes viennent de constants.yaml.

Écarts avec la version de travail du 16 décembre 2026 :
  - Q2 : le facteur est 1/15, pas 1/6. Le facteur 1/6 oublie la projection du champ sur les gradients.
  - V^2/a0 (14 kpc) est le rayon de transition MOND. Le raccordement externe est vers 285 kpc (Résultat 246).
  - Quench : chaque galaxie a son propre recul, donc son propre rayon.
  - Boson du Selle 0 : 1,6e-25 eV est hbar c / xi, une échelle de filtre. Les halos exigent plus de 2,3e-20 eV.
"""

import math
import os
from dataclasses import dataclass

import yaml

# Constantes physiques fondamentales (SI)
C_LIGHT = 299792458.0
G_NEWTON = 6.67430e-11
M_SUN = 1.98847e30
KPC_TO_M = 3.0856775814913673e19
PC_TO_M = KPC_TO_M / 1000.0
AU_TO_M = 149597870700.0
HBAR_EV_S = 6.582119569e-16

CONSTANTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "constants.yaml")


@dataclass(frozen=True)
class VCGParams:
    a0_2d: float
    c2: float
    xi_branch_a_m: float
    xi_alt_min_m: float
    g_mw: float
    q2_obs: float
    q2_sigma: float
    m_boson_min_ev: float
    m_milky_way: float
    m_lmc: float
    m_m31: float
    r_lmc_kpc: float
    v_lmc_kms: float
    v_m31_kms: float

    @classmethod
    def load(cls, path: str = CONSTANTS_PATH) -> "VCGParams":
        with open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f)
        fund, ref = data["fundamental_constants"], data["reference_systems"]
        return cls(
            a0_2d=fund["a0_2d_si"],
            c2=fund["c2_canonical"],
            xi_branch_a_m=fund["xi_branch_a_pc"] * PC_TO_M,
            xi_alt_min_m=fund["xi_branch_b_prime_range_kau"]["min"] * 1e3 * AU_TO_M,
            g_mw=ref["milky_way"]["g_mw_si"],
            q2_obs=ref["saturn"]["cassini_q2_2026_s2"],
            q2_sigma=ref["saturn"]["cassini_q2_2026_sigma_s2"],
            m_boson_min_ev=fund["boson_mass_min_ev"],
            m_milky_way=ref["milky_way"]["m200_msun"],
            m_lmc=ref["lmc"]["mass_msun"],
            m_m31=ref["m31_approach"]["mass_msun"],
            r_lmc_kpc=ref["lmc"]["separation_kpc"],
            v_lmc_kms=ref["lmc"]["v_rel_kms"],
            v_m31_kms=ref["m31_approach"]["v_rel_kms"],
        )


def mu_2d(x: float) -> float:
    """Fonction d'interpolation fermée mu_2D(x) pour x >= 0."""
    if x <= 0.0:
        return 0.0
    s = math.sqrt(2.0 * x)
    return 1.0 - (1.0 + s) * math.exp(-s)


def dmu_2d_dx(x: float) -> float:
    """Dérivée analytique d(mu_2D)/dx pour x > 0."""
    if x <= 0.0:
        return 0.0
    return math.exp(-math.sqrt(2.0 * x))


def q2_perturbative_xi3(xi_m: float, g_mw: float, a0: float) -> float:
    """Quadrupôle solaire au premier ordre, G M x mu'(x) / (15 xi^3). Valable à 10 % près au-delà de 8 kau.

    Le potentiel ne retient que la partie gradient de la source. En espace de Fourier, le tenseur de marée
    contient la moyenne angulaire de n_i n_j n_k n_l, qui vaut 1/15, et non celle de n_i n_j / 3 (d'où 1/6).
    """
    x_e = g_mw / a0
    return G_NEWTON * M_SUN / (15.0 * xi_m ** 3) * x_e * dmu_2d_dx(x_e)


def r_quench_recoil_kpc(v_rel_kms: float, companion: float, host: float, p: VCGParams) -> float:
    """Rayon de quench (kpc) de la bulle de la galaxie hôte, avec sa vitesse de recul v q / (1 + q), q = compagnon / hôte."""
    recoil = companion / (companion + host)
    r_m = (C_LIGHT * v_rel_kms * 1000.0 / p.a0_2d) * math.sqrt(p.c2 / 60.0) * recoil
    return r_m / KPC_TO_M


def r_mond_kpc(v_flat_kms: float, a0: float) -> float:
    """Rayon de transition MOND (kpc) : là où V^2 / r = a0."""
    return (v_flat_kms * 1000.0) ** 2 / a0 / KPC_TO_M


def de_broglie_wavelength_kpc(m_ev: float, v_kms: float) -> float:
    """Longueur d'onde de de Broglie (kpc) pour une masse m (eV) et une vitesse v."""
    p_ev = m_ev * v_kms * 1000.0 / C_LIGHT
    return 2.0 * math.pi * HBAR_EV_S * C_LIGHT / p_ev / KPC_TO_M


def run_and_return() -> dict:
    p = VCGParams.load()
    q2 = {label: q2_perturbative_xi3(xi, p.g_mw, p.a0_2d) for label, xi in (
        ("3.1 kau", 3.1e3 * AU_TO_M), ("8.3 kau", p.xi_alt_min_m), ("40 pc", p.xi_branch_a_m))}
    sig3 = lambda v: float(f"{v:.4g}")
    return {
        "Q2_first_order_s-2": {k: sig3(v) for k, v in q2.items()},
        "Q2_over_Cassini_2sigma_limit": {k: sig3(v / (p.q2_obs + 2 * p.q2_sigma)) for k, v in q2.items()},
        "r_quench_LMC_kpc": sig3(r_quench_recoil_kpc(p.v_lmc_kms, p.m_lmc, p.m_milky_way, p)),
        "LMC_distance_kpc": p.r_lmc_kpc,
        "r_quench_M31_approach_MilkyWay_kpc": sig3(r_quench_recoil_kpc(p.v_m31_kms, p.m_m31, p.m_milky_way, p)),
        "r_quench_M31_approach_Andromeda_kpc": sig3(r_quench_recoil_kpc(p.v_m31_kms, p.m_milky_way, p.m_m31, p)),
        "r_MOND_185kms_kpc": sig3(r_mond_kpc(185.0, p.a0_2d)),
        "boson_min_eV": p.m_boson_min_ev,
        "de_Broglie_at_boson_min_pc": {f"{v} km/s": sig3(de_broglie_wavelength_kpc(p.m_boson_min_ev, v) * 1000)
                                       for v in (200, 4500)},
    }


def main() -> None:
    r, p = run_and_return(), VCGParams.load()
    print("=== 1. Quadrupôle solaire Q2, premier ordre en xi^-3 ===")
    for label, value in r["Q2_first_order_s-2"].items():
        print(f"xi = {label:8s} -> Q2 = {value:.3e} s^-2 | fraction de la limite Cassini 2026 à 2 sigma : "
              f"{r['Q2_over_Cassini_2sigma_limit'][label]:.2e}")
    print("\n=== 2. Critère de quench avec la vitesse de recul ===")
    state = "non atteint" if r["r_quench_LMC_kpc"] < p.r_lmc_kpc else "ATTEINT"
    print(f"Grand Nuage de Magellan ({p.r_lmc_kpc:.0f} kpc) : r_quench = {r['r_quench_LMC_kpc']:.1f} kpc, seuil {state}")
    print(f"Approche d'Andromède : r_quench = {r['r_quench_M31_approach_MilkyWay_kpc']:.0f} kpc (Voie lactée), "
          f"{r['r_quench_M31_approach_Andromeda_kpc']:.0f} kpc (Andromède)")
    print("\n=== 3. Échelles de longueur ===")
    print(f"Rayon de transition MOND (185 km/s) = {r['r_MOND_185kms_kpc']:.1f} kpc")
    print(f"Longueur d'onde de de Broglie à m = {r['boson_min_eV']:.1e} eV : {r['de_Broglie_at_boson_min_pc']} pc")


if __name__ == "__main__":
    main()
