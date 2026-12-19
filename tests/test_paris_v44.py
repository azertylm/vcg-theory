"""Note V44: Claude's bets, calculations 1 (LambdaCDM haloes on SPARC) and 2 (anthropic Lambda).

The predictions (sections 1 and 2 of the note) were committed before the calculations (e412c4c); their SHA-256
is frozen here so that they cannot be edited afterwards.
"""
import hashlib
import importlib.util
import json
import os

import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V44_PARIS_CHIFFRES.md")
PREDICTIONS_SHA256 = "24dd2c63a224888ad183a93d6a51271bee309c7bdba7f144593329bdb9803f85"


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def halos():
    return _module("halos_v44", "16_lcdm_halos_sparc_v44.py").run()


@pytest.fixture(scope="module")
def anthropic():
    return _module("lambda_v44", "17_lambda_anthropique_v44.py").run()


def test_predictions_were_not_edited():
    with open(NOTE, encoding="utf-8") as f:
        t = f.read()
    assert hashlib.sha256(t[: t.index("## 3. Résultats")].encode()).hexdigest() == PREDICTIONS_SHA256


def test_json_on_disk_is_current(halos, anthropic):
    for out, name in ((halos, "lcdm_halos_sparc_v44.json"), (anthropic, "lambda_anthropique_v44.json")):
        with open(os.path.join(BASE, "results", name), encoding="utf-8") as f:
            assert json.load(f) == json.loads(json.dumps(out))


def test_likelihood_reproduces_frozen_control(halos):
    for rule in ("M1", "M2a"):
        assert abs(halos[rule]["check_mcgaugh_vs_frozen_control"]) < 1e-6


def test_halo_relations(halos):
    m = _module("halos_v44b", "16_lcdm_halos_sparc_v44.py")
    for lm in (10.5, 11.5, 12.5):
        ms = m.mstar_over_mhalo(lm) * 10 ** lm
        assert abs(m.log_m200_from_mstar(ms) - lm) < 1e-8
    assert abs(m.c200(12.0 - __import__("math").log10(m.H)) - 10 ** 0.905) < 1e-9
    r200 = (3 * 1e12 / (4 * 3.141592653589793 * 200 * m.RHO_C)) ** (1 / 3)
    assert abs(m.v2_nfw(r200, 12.0) - m.G_KPC * 1e12 / r200) < 1e-6 * m.G_KPC * 1e12 / r200


def test_verdicts_as_reported(halos, anthropic):
    v = halos["verdicts"]
    assert v["P1_L0_worse_than_McGaugh_by_100_both_rules"] and v["P2_L0_rms_at_least_0.16_M1"]
    assert not v["P3_inner_low_mass_residual_below_minus_0.1_M1"]
    assert not v["P4_L1_raw_worse_than_McGaugh_M1"] and not v["P5_L1_with_BIC_worse_than_McGaugh_M1"]
    assert not anthropic["P6_between_3_and_25_percent_1e11_to_1e13"]
    assert 0.029 < anthropic["P6_range"][0] < 0.03


def test_fair_comparison_favours_mond_type_laws(halos):
    for rule in ("M1", "M2a"):
        fc = halos[rule]["fair_comparison"]
        assert all(fc[k] > 400 for k in fc if k != "sign")


def test_growth_and_normalisation(anthropic):
    g = anthropic["growth"]
    assert abs(g["D_inf"] - g["D_inf_analytic"]) < 1e-5
    c = anthropic["cosmology"]
    assert abs(c["sigma8_check"] / c["sigma8_input"] - 1) < 0.005
    for r in anthropic["by_mass_msun"].values():
        assert abs(r["delta_c_1.686"]["check_norm"] - 1) < 1e-4
    ps = [anthropic["by_mass_msun"][k]["delta_c_1.686"]["p_rho_le_obs"] for k in ("1e+10", "1e+11", "1e+12", "1e+13")]
    assert ps == sorted(ps)


def test_desi_scaling(anthropic):
    d = anthropic["desi_scaling"]
    assert abs(d["if_real_final_bao_cmb_sigma"] - 3.1 * (5 / 3) ** 0.5) < 1e-3
    assert abs(d["if_fluctuation_median_sigma_2dof"] - 0.6745) < 1e-3


def test_note_quotes_the_scripts():
    with open(NOTE, encoding="utf-8") as f:
        t = f.read()
    for s in ("+977", "+1 340", "−985,7", "−3 313,8", "−3 777,4", "+464", "+561", "+695", "+808", "0,176", "−0,087",
              "2,98 %", "6,6 %", "16 %", "4,0σ", "0,67σ", "70 %", "20 %", "e412c4c"):
        assert s in t, s
