"""Note V110, round 60: the repulsion that holds large galaxies, in the young Universe."""
import hashlib
import json
import os

import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V110_TOUR_60_LA_REPULSION_DANS_L_UNIVERS_JEUNE.md")
PROTOCOL = "ee671a064d5027bd73e76bdec917ebdf02cbeafc4c061820185bec8879fd69b8"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour60_{name}_v110.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _round():
    with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
        return yaml.safe_load(fh)["round60"]


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_known_cases():
    r = _result("controles")
    assert abs(r["cold_over_bbks"] - 1) < 0.2 and abs(r["cold_slope"][0] - r["cold_slope"][1]) < 0.05
    for got, want in r["small_pressure"].values():
        assert abs(got - want) < 5e-4
    assert abs(r["ball_of_5_kpc_at_z_3400"] - 0.001) < 1e-4
    assert abs(r["mock_slopes_after_correction"]["0.0"]) < 0.05 and abs(r["mock_slopes_after_correction"]["0.5"] - 0.5) < 0.05


def test_a_constant_repulsion_is_closed():
    r, p = _result("jeune"), _round()
    assert len(r["constant"]) == 4
    assert all(v[s]["delta_chi2"] > p["limit"] for v in r["constant"].values() for s in ("full", "favourable"))
    assert all(r["largest"]["square"][s]["radius_kpc"] < 0.02 * p["square"]["needed_kpc"] for s in r["largest"]["square"])


def test_the_published_law_is_closed_by_the_young_universe_only():
    r, p, s = _result("jeune"), _round(), _result("pente")
    for setting in r["law"].values():
        for row in setting.values():
            assert row["best_full"] > p["limit"] and row["best_favourable"] <= p["limit"]
            assert all(row["published"][k]["delta_chi2"] > p["limit"] for k in ("full", "favourable"))
            assert row["largest_possible_ratio"] < r["largest"]["cube"]["full_condensed"]["lambda_ratio_needed"] / 100
    assert not any(v["law_rejected"] for v in s["by_upsilon"].values())


def test_predictions():
    r, p = _result("jeune"), _round()
    a1 = all(row["best_full"] > p["limit"] for setting in r["law"].values() for row in setting.values())
    lo, hi = p["expected_core_kpc"]
    a2 = lo <= r["largest"]["square"]["full_condensed"]["radius_kpc"] <= hi
    assert [a1, a2] == [True, False]


def test_the_note_keeps_its_condition():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert "**Ce verdict est conditionnel.**" in t and "SPARC ne tranche pas" in t and "ce n'est pas une vérification indépendante" in t


def test_a_switch_on_density_fails_for_heavy_cores():
    r, p = _result("densite"), _round()
    assert all(v["core_1e+12"]["over_allowed"] > 2 and v["core_1e+12"]["delta_chi2"] > 100 for v in r.values())
    assert sum(v["core_1e+11"]["delta_chi2"] > p["limit"] for v in r.values()) == 3
