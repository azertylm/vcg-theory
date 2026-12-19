"""Note V43 (scripts/15_dark_sector_v43.py): dark matter, dark energy and the c2 corridor.

The arithmetic is recomputed here. The published values come from data/literature/dark_sector_2026.yaml,
and each one must carry its source.
"""
import importlib.util
import json
import os

import pytest
import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(BASE, "results", "dark_sector_v43.json")
LIT = os.path.join(BASE, "data", "literature", "dark_sector_2026.yaml")
NOTE = os.path.join(BASE, "docs", "NOTE_V43_MATIERE_ENERGIE_NOIRES.md")
V42 = os.path.join(BASE, "results", "action_selle1_v42.json")


@pytest.fixture(scope="module")
def m():
    spec = importlib.util.spec_from_file_location("dark_v43", os.path.join(BASE, "scripts", "15_dark_sector_v43.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def out(m):
    return m.run()


def test_json_on_disk_is_the_current_output(out):
    with open(RES, encoding="utf-8") as f:
        assert json.load(f) == json.loads(json.dumps(out))


def test_every_published_value_has_a_source():
    with open(LIT, encoding="utf-8") as f:
        lit = yaml.safe_load(f)
    for b in lit["g_cos_bounds"]:
        assert b["source"] and b["level"] and isinstance(b["value"], float)
    for p in lit["dark_energy"]["preferences"] + lit["dark_energy"]["w0wa"]:
        assert p["source"]
    assert isinstance(lit["assumptions"]["m_baryon_max_msun"], float)


def test_g_ratio_and_corridor_arithmetic(m):
    assert m.g_ratio(0.0) == 1.0
    assert abs(m.c2_max("abs_gn_gcos", 0.018) - 0.012) < 1e-15
    for kind, v in (("abs_gcos_gn", 0.0019), ("ratio_min", 0.96)):
        c = m.c2_max(kind, v)
        target = 1 - v if kind == "abs_gcos_gn" else v
        assert abs(m.g_ratio(c) - target) < 1e-12
    assert abs(m.c2_max("log10_lambda_minus_1", -3.2) - 10**-3.2) < 1e-18


def test_bbn_corridor_matches_note_v42(out):
    with open(V42, encoding="utf-8") as f:
        v42 = json.load(f)["G_ordres_de_grandeur_mu2d"]["c2_max_bbn_alpha_local_0"]["13%"]
    assert abs(out["A_couloir_c2"]["consistency_with_v42_bbn_13pct"] - v42) < 1e-6


def test_canonical_c2_against_post_gw170817_bounds(out):
    a = out["A_couloir_c2"]
    assert abs(a["canonical_abs_delta_g"] - 0.003 / 1.003) < 1e-6
    assert a["bounds_with_supernovae_excluding_canonical"] == a["bounds_with_supernovae_total"] == 7
    assert a["post_gw170817_bounds_excluding_canonical"] == 7 and a["post_gw170817_bounds_total"] == 9
    assert a["repo_c2_min_allowed_by_all"]
    lo, hi = a["c2_max_cmb_lss_range"]
    assert lo < a["canonical_c2"] < hi
    assert -0.03 < a["canonical_delta_neff_equivalent"] < -0.02


def test_dark_energy_is_lambda_and_threshold_not_reached(out):
    b = out["B_energie_noire"]
    assert b["vcg_w0"] == -1.0 and b["vcg_wa"] == 0.0
    assert b["max_preference_sigma"] == 4.2 and not b["failure_criterion_met"]


def test_polarisation_energy_is_not_dark_energy(out):
    c = out["C_energie_de_polarisation"]
    assert abs(c["saturation_over_rho_lambda"] - c["same_as_10_a0sq_over_c_HLambda_sq"]) < 1e-9
    with open(V42, encoding="utf-8") as f:
        assert abs(c["saturation_over_rho_lambda"] - json.load(f)["A_lagrangien"]["saturation_over_rho_lambda"]) < 1e-5
    assert abs(c["lambda_eff_over_lambda_obs"] + c["saturation_over_rho_lambda"]) < 1e-5
    assert c["total_over_rho_lambda_max"] < 1e-5
    assert c["extra_acceleration_at_10_kpc_over_a0"] < 1e-5
    hb = [v["H_B_over_x"] for v in c["stable_law_H_B"].values()]
    assert all(b > a for a, b in zip(hb, hb[1:])) and hb[-1] > 1.2


def test_coincidence_is_not_a_prediction(out):
    d = out["D_coincidences"]
    assert 1.3 < d["spread_between_laws"] < 1.5
    assert abs(d["ratios"]["mu2d_a0_0.77"]["a0_over_cHLambda_over_2pi"] - 1) > 0.05   # rule 10: no 1.4 % agreement


def test_note_quotes_the_script():
    with open(NOTE, encoding="utf-8") as f:
        t = f.read()
    for s in ("15_dark_sector_v43.py", "dark_sector_2026.yaml", "0,30 %", "6,3 × 10⁻⁴", "2,9 × 10⁻³", "7 sur 7",
              "0,20", "4 × 10⁻⁶", "w = −1", "non recalculé", "Personne ne sait"):
        assert s in t, s
