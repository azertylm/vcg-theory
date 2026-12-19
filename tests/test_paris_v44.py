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
ROUND1_RESULTS_SHA256 = "322c75a945a229ab5209df644977181306bcf004122739afafbf3f06bae57a1c"   # section 3, commit 7e14232
ROUND2_PREDICTIONS_SHA256 = "7ca5c6b5517b3d7d16bb757f2280991caafa05e9e52a3a3a8d436e8f4f50b9fc"  # section 4, commit 6731ea4
ROUND2_JSON = os.path.join(BASE, "results", "tour2_dc14_v44.json")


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


def test_rounds_are_frozen():
    with open(NOTE, encoding="utf-8") as f:
        t = f.read()
    i3, i4, i5 = t.index("## 3. Résultats"), t.index("## 4. Tour 2"), t.index("## 5. Tour 2")
    h = lambda x: hashlib.sha256(x.rstrip("\n").encode()).hexdigest()
    assert h(t[i3:i4]) == ROUND1_RESULTS_SHA256
    assert h(t[i4:i5]) == ROUND2_PREDICTIONS_SHA256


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


# ----------------------------------------------------------------------- round 2 (script 18, about 3 min: checked on disk)
@pytest.fixture(scope="module")
def t2():
    return _module("tour2_v44", "18_tour2_dc14_v44.py")


@pytest.fixture(scope="module")
def r2():
    with open(ROUND2_JSON, encoding="utf-8") as f:
        return json.load(f)


def test_dc14_profile(t2):
    from scipy.integrate import quad
    assert t2.dc14_shape(-5.0) == (1.0, 3.0, 1.0)
    a, b, g = t2.dc14_shape(-2.7)
    assert abs(a - 2.5165) < 1e-3 and abs(b - 2.5074) < 1e-3 and abs(g - 0.2344) < 1e-3
    for (a, b, g) in ((1.0, 3.0, 1.0), (a, b, g), t2.dc14_shape(-1.3)):
        for y in (0.3, 3.0, 30.0):
            num = quad(lambda x: x ** (2 - g) * (1 + x ** a) ** (-(b - g) / a), 0, y, limit=400)[0]
            assert abs(t2.enclosed(y, a, b, g) / num - 1) < 1e-6
    assert 0.03 < t2.m200_to_mvir(11.0) - 11.0 < 0.1
    assert 100 < t2.DELTA_VIR < 106


def test_round2_likelihood_matches_round1_at_prior_centres(t2):
    import math
    import numpy as np
    err = t2.read_errors()
    g = t2.E11.sparc_control()[0]
    gx = t2.Galaxy(g, err[g["name"]], "M1")
    th = [math.log10(gx.yd0), 1.0, gx.inc]
    d2 = gx.m2lnp(th, "McGaugh_1.062", 0.05)[2]
    d1 = t2.E11.residuals(g, "M1", "McGaugh_1.062")[0]
    assert np.allclose(d1, d2, atol=1e-12)


def test_round2_verdicts_and_numbers(r2):
    v = r2["verdicts"]
    assert v["R1_DC14_beats_NFW_by_200_m2lnP_M1"] and v["R5_p_below_2pct_logQ_1e12"] and v["rule_r5_p_below_1pct"]
    assert not (v["R2_mu2D_beats_DC14_by_10_m2lnZ_M1"] or v["R3_share_prefer_mu2D_40_70_M1"] or v["R4_NFW_behind_McGaugh_by_100_ci_above_0_M1"])
    for rule in ("M1", "M2a"):
        c = r2["A_sparc"][rule]["comparisons"]
        assert c["DC14_vs_mu2D"]["delta_m2lnZ"] < -900 and c["DC14_vs_mu2D"]["boot_95"][1] < 0
        assert c["mu2D_vs_McGaugh"]["boot_95"][0] < 0 < c["mu2D_vs_McGaugh"]["boot_95"][1]
        assert c["NFW_vs_McGaugh"]["boot_95"][0] < 0 < c["NFW_vs_McGaugh"]["boot_95"][1]
    for v_ in r2["A_sparc"]["sensitivity_common_sigma_M1_exploratory"].values():
        assert v_["DC14_vs_mu2D"]["boot_95"][1] < 0
    q = r2["B_lambda_Q"]["1e+12"]
    assert q["uniform"]["p_rho_le_obs"] < q["log_uniform"]["p_rho_le_obs"] < q["Q_fixed"]["p_rho_le_obs"] < q["power_minus_4"]["p_rho_le_obs"]


def test_note_quotes_round2():
    with open(NOTE, encoding="utf-8") as f:
        t = f.read()
    for s in ("−1 005,6", "[−1 549 ; −541]", "11 sur 62", "−297,3", "+21,0", "0,46 %", "47 %", "78 %", "12 %",
              "4 prédictions justes sur 11", "6731ea4", "790", "1 390"):
        assert s in t, s
