"""Note V111, round 61: can a repulsion be switched off by cooling it?"""
import hashlib
import json
import os

import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V111_TOUR_61_ETEINDRE_LA_REPULSION_PAR_LE_FROID.md")
PROTOCOL = "c94d2e78baf58d90d4a4cc18cf809ca9285a7a2c64bc66d893e4e608e6c7c848"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour61_{name}_v111.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _round():
    with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
        return yaml.safe_load(fh)["round61"]


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL

def test_known_cases():
    r = _result("controles")
    assert abs(r["entropy_formula"][0] - r["entropy_formula"][1]) < 1e-4
    assert abs(r["bose_at_Tc"][0] - 1.284) < 1e-3 and abs(r["virial_half_index"][0] - 1 / 4.5) < 1e-4


def test_verdicts():
    v, r = _result("verdict"), _round()
    assert v["published_law"] == "impossible" and v["verdict"] == "fermée"
    assert all(v[str(p)]["closed"] for p in r["scan"]["p"])
    assert all(v[str(p)]["best_share_sparc"] < r["pass_share"] for p in r["scan"]["p"])


def test_predictions():
    r = _round()
    (a, b), (c, d) = r["expected"]["p_limit"], r["expected"]["share"]
    best = max(w["best_share"] for row in _result("sparc").values() for w in row.values())
    assert a <= _result("jeune")["p_limit"] <= b and c <= best <= d


def test_the_review_lowers_the_conclusion():
    r, v = _result("relecture"), _result("verdict")
    assert all(x["tolerance_-1"] == 1.0 and x["strict_with_gas_pressure"] < 0.9 for x in r["share_by_p"].values())
    assert r["any_law_zero_when_cold_with_gas_pressure"] < 0.5 and v["0.25"]["fails_young_universe"] and v["0.6"]["fails_young_universe"] and not v["0.75"]["fails_young_universe"]
    c = r["young_universe_clock"]
    assert c["hbar_over_kT_years"] > 2 * c["age_years"]


def test_the_note_keeps_its_conditions():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert "à l'équilibre" in t and "pas de verdict ferme" in t and "ce n'est pas une vérification indépendante" in t
