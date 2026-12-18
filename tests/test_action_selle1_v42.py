"""Note V42 (scripts/13_action_selle1_v42.py) : action explicite du Selle 1, dictionnaire khronométrique, stabilité.

Tests rapides : la partie analytique est recalculée ici ; les ajustements SPARC et le solveur du Système solaire
sont lus dans results/action_selle1_v42.json et recoupés avec results/summary_v38.3.json.
"""
import importlib.util
import json
import os

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(BASE, "results", "action_selle1_v42.json")
NOTE = os.path.join(BASE, "docs", "NOTE_V42_ACTION_SELLE1.md")


@pytest.fixture(scope="module")
def m():
    spec = importlib.util.spec_from_file_location("action_v42", os.path.join(BASE, "scripts", "13_action_selle1_v42.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def res():
    with open(RES, encoding="utf-8") as f:
        return json.load(f)


def test_closed_form_H_quadrature_saturation_ellipticity(m):
    a = m.section_a()
    assert a["max_rel_error_H_vs_quadrature"] < 1e-10
    assert abs(a["H_at_x_1e4"] - 30.0) < 1e-9
    assert a["elliptic_everywhere"]
    assert abs(a["saturation_over_rho_lambda"] - a["same_as_10_a0sq_over_cHLambda_sq"]) < 1e-12


def test_dH_dz_is_one_minus_mu(m):
    x = np.geomspace(0.01, 30, 60)
    h = 1e-6 * x
    dHdz = (m.H_mu2d(x + h) - m.H_mu2d(x - h)) / ((x + h)**2 - (x - h)**2)
    assert np.allclose(dHdz, 1 - m.mu2d(x), rtol=1e-5, atol=1e-9)


def test_double_filter_is_variational_single_filter_is_not(m):
    v = m.variational_check(n=32)
    assert v["directional_derivative_max_rel_error_double_filter"] < 1e-6
    assert v["jacobian_asymmetry_double_filter"] < 1e-7
    assert v["jacobian_asymmetry_single_filter"] > 1e-3


def test_tensor_dictionary_matches_hessian_and_differs_from_result279(m):
    c = m.section_c(0.0724)
    rad, tan = c["hessian_check_alpha_par_alpha_perp"]
    assert abs(rad - c["alpha_par_x_e"]) < 1e-5 and abs(tan - c["alpha_perp_x_e"]) < 1e-5
    assert abs(c["G_eff_over_G_from_result279_dictionary"] - c["G_eff_over_G_perp_exact_1_over_mu"]) > 0.1


def test_repo_sound_speed_comes_from_retracted_a0_and_non_bps_formula(m):
    c = m.section_c(0.0724)
    assert abs(c["sqrt_2c2_over_c4_retracted"] - 0.0724) < 5e-4
    assert c["c_s_bps_with_retracted_c4"] < 0.05 and c["c_s_perp_over_c_bps"] < 0.05


def test_flanagan_threshold_is_two_plus_sqrt3_for_mu2d(m):
    xc = 2 + np.sqrt(3)
    assert abs(float(m.xmu_prime_mu2d(xc)) - 1) < 1e-12
    assert m.xmu_prime_mu2d(0.999 * xc) < 1 < m.xmu_prime_mu2d(1.001 * xc)
    assert abs(float(m.xmu_prime_mu2d(8.0)) - 1 - 3 * np.exp(-4)) < 1e-12
    x = np.geomspace(1e-3, 1e4, 400001)
    assert abs(x[np.argmax(m.xmu_prime_mu2d(x))] - 8.0) < 1e-3
    assert m.xmu_prime_mu2d(m.G_MW / m.A0) < 1   # voisinage solaire stable


def test_stable_family_is_stable_and_contains_simple(m):
    x = np.geomspace(1e-6, 1e5, 100001)
    for n in (1.5, 2.0, 2.82, 5.0, 50.0):
        mu = m.mu_family(x, n)
        d = np.gradient(x * mu, x)
        assert (mu > 0).all() and (mu < 1).all() and (np.diff(mu) >= -1e-15).all()
        assert (d > 0).all() and (d < 1 + 1e-9).all()
    assert np.allclose(m.mu_family(x, 2.0), x / (1 + x), rtol=1e-8)


def test_mcgaugh_stabilised_obeys_dg_dgbar_ge_1(m):
    y = np.geomspace(1e-4, 1e4, 200001)
    for eps in (0.0, m.EPS_STRICT):
        g = y * m.nu_mcgaugh_stab(y, eps)
        assert (np.diff(g) / np.diff(y) >= 1 - 1e-6).all()
    left = m.Y_STAR * (1 - 1e-9) * m.nu_mcgaugh(m.Y_STAR * (1 - 1e-9))
    right = m.Y_STAR * (1 + 1e-9) * m.nu_mcgaugh_stab(m.Y_STAR * (1 + 1e-9), m.EPS_STRICT)
    assert abs(left - right) < 1e-6


def test_json_analytic_sections_match_fresh_computation(m, res):
    fresh = m.section_c(res["C_dictionnaire"]["c_s_repo_over_c"])
    for k in ("alpha_perp_x_e", "alpha_par_x_e", "alpha_result279_V36_1_x_e", "c_s_perp_over_c_bps"):
        assert abs(fresh[k] - res["C_dictionnaire"][k]) < 1e-5 * max(1, abs(fresh[k]))
    assert abs(res["D_stabilite"]["x_c_exact"] - (2 + np.sqrt(3))) < 1e-5


def test_json_reproduces_v38_baselines(res):
    with open(os.path.join(BASE, "results", "summary_v38.3.json"), encoding="utf-8") as f:
        s = json.load(f)["07_audit_v38"]
    e, f_ = res["E_sparc"]["mu2d"], res["F_systeme_solaire"]["controle_mu2d"]
    assert abs(e["delta_m2lnL_vs_mcgaugh"] - s["R303_SPARC"]["mu2d_delta_m2lnL"]) < 0.3
    assert abs(e["a0_m_s2"] - s["R303_SPARC"]["mu2d_a0"]) < 2e-13
    assert abs(f_["xi_min_cassini_2026_2sigma_kau"] - s["R298_xi_min_kau"]["Cassini_2026_2sigma"]) < 0.05
    assert abs(f_["xi_min_saturn_density_kau"] - s["R298_xi_min_kau"]["Saturn_density"]) < 0.08


def test_json_stable_law_choice_and_flags(res):
    e = res["E_sparc"]
    strict = {k: v for k, v in e.items() if isinstance(v, dict) and v.get("stable_khronometric") is True}
    best = min(strict, key=lambda k: strict[k]["delta_m2lnL_vs_mcgaugh"])
    assert best == res["F_systeme_solaire"]["loi_stable_retenue"]["law"]
    assert e["mu2d"]["stable_khronometric"] is False and e["mcgaugh"]["stable_khronometric"] is False
    assert res["D_stabilite"]["sparc_points_above_g_c"] > 0
    assert res["E_sparc"]["n_galaxies"] == 145 and res["E_sparc"]["n_points"] == 2696


def test_note_cites_prior_work_and_stays_cautious():
    with open(NOTE, encoding="utf-8") as f:
        t = f.read()
    for needle in ("Flanagan", "Blanchet", "non relu", "2 + √3", "n'est pas un test", "13_action_selle1_v42.py"):
        assert needle in t
