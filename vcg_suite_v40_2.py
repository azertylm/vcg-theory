"""Suite de vérification VCG V40.2 (point d'entrée unique, 6 blocs B1 à B6).

Calculs assistés par IA, non relus par des pairs.
  B1 socle mu_2D : Sigma_M = a0 / (2 pi G)
  B2 loi Cassini en xi^-3 (préfacteur 1/15) : bornes Saturne et Branche B exclue
  B3 biais M/L de la pente Sigma_0 (Résultat 359)
  B4 10e no-go f(T)/f(Q) : ratio |Q_FLRW| / |Q_gal| (Résultat 357)
  B5 ajustement mu_2D sur data/sparc/ (scripts/mu2d_sparc.py)
  B6 mesure réelle Sigma_0 / S_io / R_d (scripts/08_sparc_sigma0_sio_v40_2.py)

Usage : python vcg_suite_v40_2.py [--sparc-dir data/sparc]      (ne pas utiliser python -I)
"""
import argparse
import importlib.util
import os

BASE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(BASE, "scripts")


def _load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(SCRIPTS, f"{name}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def b1_socle():
    m = _load("vcg_checks"); p = m.VCGv402()
    s = p.a0_2d / (2 * 3.141592653589793 * m.G_NEWTON) * (m.PC_TO_M ** 2 / m.M_SUN)
    assert abs(s - 87.6) < 1.0
    return {"a0": p.a0_2d, "Sigma_M_Msun_pc2": round(s, 1)}


def b2_cassini():
    m = _load("vcg_checks"); p = m.VCGv402()
    sat = m.q2_cassini_xi3(p.xi_saturn_min_m, p)
    bb = m.q2_cassini_xi3(3.1e3 * m.AU_TO_M, p)
    assert sat < 3.0e-27 < bb / 5
    return {"Q2_saturn_8.3kau": sat, "Q2_branchB_3.1kau": bb, "Q2_branchA_40pc": m.q2_cassini_xi3(p.xi_branch_a_m, p)}


def b3_sigma0_bias():
    r = _load("09_verification_v40_2").run_and_return()
    assert abs(r["Sigma0_ML_bias_dex_per_dex"]["sparc_36um"] + 0.0037) < 2e-4
    return r["Sigma0_ML_bias_dex_per_dex"]


def b4_nogo10():
    r = _load("09_verification_v40_2").run_and_return()["nogo10_Q_FLRW_over_Q_gal"]
    assert abs(r - 217.0) < 1.0
    return {"Q_FLRW_over_Q_gal": r}


def b5_mu2d_fit(sparc_dir):
    m = _load("mu2d_sparc")
    r = m.run(sparc_dir, 0.77e-10, n_boot=200)
    assert (r["n_galaxies"], r["n_points"]) == (145, 2696)
    return r


def b6_real_audit(sparc_dir):
    return evaluate_sparc_directory(sparc_dir)


def evaluate_sparc_directory(sparc_dir="data/sparc", a0=0.77e-10):
    """Mesure réelle Sigma_0 (global, profond, gaz) et S_io sur le dossier SPARC ; renvoie le dictionnaire complet."""
    m = _load("08_sparc_sigma0_sio_v40_2")
    r = m.audit(sparc_dir, a0)
    assert (r["n_galaxies"], r["n_points"]) == (145, 2696)
    return r


def main(sparc_dir):
    print("=== VCG V40.2 : suite de vérification ===")
    for name, fn in (("B1 socle mu_2D", b1_socle), ("B2 Cassini xi^-3", b2_cassini), ("B3 biais M/L Sigma_0", b3_sigma0_bias), ("B4 no-go 10", b4_nogo10)):
        print(f"{name:<24}: {fn()}")
    print(f"{'B5 ajustement mu_2D':<24}: {b5_mu2d_fit(sparc_dir)}")
    r = b6_real_audit(sparc_dir)
    s = r["sigma0_slopes"]
    print(f"B6 mesure réelle (a0=0.77e-10, {r['n_galaxies']} galaxies, {r['n_points']} points) :")
    for k in ("all_galaxies", "gas_gt_0.70", "precise_distance_TRGB_Cepheid"):
        for reg, b in s[k].items():
            if b:
                print(f"  Sigma_0 {k:<30} {reg:<20} N={b['N']:>3} pente={b['slope']:+.3f} ± {b['se_boot']:.3f} "
                      f"({b['sigma_vs_mu2d']:+.1f}σ vs mu2D, {b['sigma_vs_lcdm']:+.1f}σ vs LCDM)")
    for d, subs in r["S_io"].items():
        for sn, v in subs.items():
            if "mean" in v:
                print(f"  S_io def {d:<7} {sn:<13} N={v['N']:>3} <S_io>={v['mean']:+.3f} std={v['std']:.3f} pente={v['slope']['slope']:+.3f} ± {v['slope']['se_boot']:.3f}")
    print("[OK] suite V40.2 terminée. Détail : python scripts/08_sparc_sigma0_sio_v40_2.py")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sparc-dir", default=os.path.join(BASE, "data", "sparc"))
    main(ap.parse_args().sparc_dir)
