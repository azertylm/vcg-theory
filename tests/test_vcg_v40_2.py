"""Tests de l'extension V40.2 : arithmétique fermée et échantillon SPARC local (data/sparc/). Lancer : pytest -v"""
import importlib.util
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", f"{name}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_vcg_checks_pass_with_q2_prefactor_15():
    m = load("vcg_checks")
    m.run_all_checks()
    p = m.VCGv402()
    q = m.q2_cassini_xi3(p.xi_saturn_min_m, p)
    assert q < 3.0e-27           # borne de Saturne respectée avec le facteur 1/15 (le 1/6 donnait 3,09e-27, vs 1,24e-27 avec 1/15)
    assert m.q2_cassini_xi3(3.1e3 * m.AU_TO_M, p) > 5 * 3.0e-27  # branche B exclue (ratio 7,9 avec le facteur 1/15)


def test_09_matches_note_v40_2():
    r = load("09_verification_v40_2").run_and_return()
    assert abs(r["nogo10_Q_FLRW_over_Q_gal"] - 217.0) < 1.0
    assert abs(r["Sigma0_ML_bias_dex_per_dex"]["sparc_36um"] + 0.0037) < 2e-4


def test_sparc_sample_is_145_galaxies_2696_points():
    m = load("mu2d_sparc")
    r = m.run(os.path.join(BASE, "data", "sparc"), a0=0.77e-10, n_boot=50)
    assert (r["n_galaxies"], r["n_points"]) == (145, 2696)
    assert r["rms_dex_simple_fixed_YML"] < 0.2


def test_suite_blocks_b1_to_b6():
    s = load.__globals__["os"].path.join(BASE, "vcg_suite_v40_2.py")
    import importlib.util as u
    spec = u.spec_from_file_location("vcg_suite_v40_2", s)
    m = u.module_from_spec(spec)
    spec.loader.exec_module(m)
    d = os.path.join(BASE, "data", "sparc")
    assert abs(m.b1_socle()["Sigma_M_Msun_pc2"] - 87.9) < 0.2
    assert m.b2_cassini()["Q2_saturn_8.3kau"] < 3e-27
    assert m.b3_sigma0_bias()["gas_dominated"] > -0.002
    assert abs(m.b4_nogo10()["Q_FLRW_over_Q_gal"] - 217.0) < 1.0
    assert m.b5_mu2d_fit(d)["n_points"] == 2696
    r = m.b6_real_audit(d)
    assert (r["n_galaxies"], r["n_points"]) == (145, 2696)


def test_real_audit_values_and_a0_stability():
    import importlib.util as u
    import sys
    spec = u.spec_from_file_location("vcg_suite_v40_2", os.path.join(BASE, "vcg_suite_v40_2.py"))
    m = u.module_from_spec(spec)
    spec.loader.exec_module(m)
    d = os.path.join(BASE, "data", "sparc")
    a = m.evaluate_sparc_directory(d, 0.77e-10)
    b = m.evaluate_sparc_directory(d, 0.7675e-10)
    sa = a["sigma0_slopes"]["all_galaxies"]["deep_gbar_lt_3e-11"]
    sb = b["sigma0_slopes"]["all_galaxies"]["deep_gbar_lt_3e-11"]
    assert abs(sa["slope"] - 0.026) < 0.01 and sa["N"] == 125
    assert abs(sa["slope"] - sb["slope"]) < 0.01          # stable en a0
    assert a["S_io"]["A"]["all_galaxies"]["N"] > 100
    assert abs(a["S_io"]["A"]["all_galaxies"]["mean"]) < 0.1
    assert a["sigma0_slopes"]["all_galaxies"]["all_points"]["sigma_vs_lcdm"] > 3.0


def test_constants_yaml_valid():
    import yaml
    c = yaml.safe_load(open(os.path.join(BASE, "constants.yaml"), encoding="utf-8"))
    assert abs(c["fundamental_constants"]["a0_2d_si"] - 0.7675e-10) < 0.05e-10
    assert "v40_2" in c
