"""Suite autonome de vérification numérique pour vcg-theory v40.2 (Résultats 1 à 362)."""

import math
from dataclasses import dataclass

# Constantes physiques SI
C_LIGHT = 299792458.0
G_NEWTON = 6.67430e-11
M_SUN = 1.98847e30
PC_TO_M = 3.0856775814913673e16
KPC_TO_M = 1000.0 * PC_TO_M
AU_TO_M = 149597870700.0
H0_SI = 67.4 * 1000.0 / (1e6 * PC_TO_M)  # 67.4 km/s/Mpc


@dataclass(frozen=True)
class VCGv402:
    a0_2d: float = 0.77e-10
    xi_branch_a_m: float = 40.0 * PC_TO_M
    xi_saturn_min_m: float = 8.3e3 * AU_TO_M
    g_mw_si: float = 1.917e-10


def mu_2d(x: float) -> float:
    """Loi fermée mu_2D(x) = 1 - (1 + sqrt(2x)) exp(-sqrt(2x))."""
    if x <= 0.0:
        return 0.0
    s = math.sqrt(2.0 * x)
    return 1.0 - (1.0 + s) * math.exp(-s)


def dmu_2d_dx(x: float) -> float:
    """Dérivée analytique d(mu_2D)/dx = exp(-sqrt(2x))."""
    if x <= 0.0:
        return 0.0
    return math.exp(-math.sqrt(2.0 * x))


def nu_2d(y: float, tol: float = 1e-12) -> float:
    """Inverse nu_2D(y) tel que x * mu_2D(x) = y, avec nu_2D(y) = x / y."""
    if y <= 0.0:
        return 0.0
    # Approximation initiale (asymptotes profondes et newtoniennes)
    x = math.sqrt(y) if y < 0.2 else y + math.sqrt(y)
    for _ in range(50):
        f = x * mu_2d(x) - y
        df = mu_2d(x) + x * dmu_2d_dx(x)
        dx = f / df
        x -= dx
        if abs(dx) < tol * max(1.0, x):
            break
    return x / y


def q2_cassini_xi3(xi_m: float, p: VCGv402) -> float:
    """Quadrupôle solaire perturbatif Q2(xi) en xi^-3 (facteur 1/15 (erratum V38.0 : le 1/6 est faux), cf. 08_verification_v38_3.py)."""
    x_e = p.g_mw_si / p.a0_2d
    return (G_NEWTON * M_SUN / (15.0 * xi_m**3)) * (x_e * dmu_2d_dx(x_e))


def check_ft_fq_cosmological_crushing(a0: float) -> float:
    """10e no-go (V40.1 / Résultat 357) : ratio |Q_FLRW(0)| / |Q_gal(a0)|."""
    q_flrw = 6.0 * (H0_SI / C_LIGHT) ** 2
    q_gal = 2.0 * (a0 / (C_LIGHT**2)) ** 2
    return q_flrw / q_gal


def check_sigma0_ml_bias(sigma_ml: float, mean_f_star_sq: float, sigma_sigma0: float = 0.685) -> float:
    """Biais résiduel sur la pente Sigma_0 dû à l'incertitude Upsilon_* (V40.2 / Résultat 359)."""
    return -0.5 * mean_f_star_sq * (sigma_ml / sigma_sigma0) ** 2


def run_all_checks() -> None:
    p = VCGv402()

    print("=== 1. Socle SPARC mu_2D (a0 = 0.77e-10 m/s^2) ===")
    sigma_m = p.a0_2d / (2.0 * math.pi * G_NEWTON) * (PC_TO_M**2 / M_SUN)
    print(f"a0^(2D) = {p.a0_2d:.2e} m/s^2 | Sigma_M = {sigma_m:.1f} Msun/pc^2 (cible: 87.6)")
    assert abs(sigma_m - 87.6) < 1.0, "Erreur sur Sigma_M"

    print("\n=== 2. Loi Cassini exacte en xi^-3 ===")
    for name, xi_val in [
        ("Ancienne Branche B (3.1 kau) [EXCLUE]", 3.1e3 * AU_TO_M),
        ("Borne Saturne (8.3 kau)      [SEUIL] ", p.xi_saturn_min_m),
        ("Branche A (40 pc)            [VALIDE]", p.xi_branch_a_m),
    ]:
        q2 = q2_cassini_xi3(xi_val, p)
        print(f"{name} -> Q2 = {q2:.2e} s^-2 | Ratio vs 3e-27 = {q2 / 3.0e-27:.2e}")

    print("\n=== 3. Test immunisé Sigma_0 : biais Upsilon_* (V40.2) ===")
    b_sparc = check_sigma0_ml_bias(0.10, 0.35)
    b_gas = check_sigma0_ml_bias(0.13, 0.05)
    print(f"Biais ML SPARC standard (f_*^2=0.35)      : {b_sparc:+.4f} dex/dex (vs -0.079 LCDM)")
    print(f"Biais ML gaz-dominé (f_gas > 0.70)        : {b_gas:+.4f} dex/dex (immunisé)")
    assert abs(b_gas) < 0.002, "Biais gaz-dominé trop élevé"

    print("\n=== 4. Vérification 10e no-go f(T)/f(Q) (V40.1) ===")
    ratio_q = check_ft_fq_cosmological_crushing(p.a0_2d)
    print(f"|Q_FLRW(0)| / |Q_gal(a0)| = {ratio_q:.1f}x (cible: ~217x)")
    assert ratio_q > 200.0, "Ratio cosmologique f(T)/f(Q) incohérent"

    print("\n[OK] Tous les contrôles v40.2 passent avec succès.")


if __name__ == "__main__":
    run_all_checks()