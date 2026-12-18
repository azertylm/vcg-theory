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
