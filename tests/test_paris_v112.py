"""Note V112, round 62: what if all the dark matter repels?"""
import hashlib
import json
import os

import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V112_TOUR_62_ET_SI_TOUT_SE_REPOUSSE.md")
PROTOCOL = "1107d70449ce07b070301b109ce7a6e069decc9dce164ee9efac7a5aa70a137f"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour62_{name}_v112.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _round():
    with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
        return yaml.safe_load(fh)["round62"]


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_known_cases():
    r = _result("controles")
    assert r["ok"] and all(v["ok"] for v in r.values() if isinstance(v, dict))
    assert abs(r["round57"]["covers"] - 0.88) < 0.006 and abs(r["cold_ball"]["density^3"][0] / 71.04 - 1) < 0.01


def test_verdict():
    v, r = _result("verdict"), _round()
    assert v["verdict"] == "à la limite" and v["tolerated_settings"] == 39 and v["settings"] == 54
    assert (v["F1"], v["F2"], v["F3"]) == (True, False, False) and v["odds"] == r["odds"]["otherwise"]
    assert v["best_share"]["late"] < r["share"]["limit"] <= v["best_share_with_stars_and_light"]["early"]


def test_kept_setting():
    r = _round()
    rows = [d for d in _result("galaxies")["all"] if d["when"] == "early" and d["setting"][:2] == r["kept"]]
    assert len(rows) == 2 and all(d["S2"] and d["S3"] and d["covers"] > 0.96 for d in rows)
    loss = [max(map(max, d["clusters"])) for d in rows]
    assert all(r["clusters"]["strict_loss"] < x < 0.31 for x in loss)          # tolerated, but not "open"


def test_the_setting_of_round_57_is_not_tolerated():
    rows = [d for d in _result("amas")["scan"] if d["setting"][:2] == _round()["reference"]]
    assert len(rows) == 2 and not any(d["tolerated"] for d in rows)


def test_controls_after_the_result():
    a = _result("apres_coup")
    s = a["same_setting_175"]
    assert s["everything"]["covers"] > s["only_condensate"]["covers"] + 0.05 and s["everything"]["core_kpc"][1] > 1.25 * s["only_condensate"]["core_kpc"][1]
    assert a["equal_energy"]["possible"] == 25 and a["equal_energy"]["covers"] == 1.0
    assert a["small_haloes"]["1e+08"]["left_inside_rs"] < 0.002 and a["small_haloes"]["1e+11"]["left_inside_rs"] < 0.08


def test_the_note_keeps_its_conditions():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert "« à la limite »" in t and "Le gain dépend de la « colle »" in t and "n'a pas été relu par le second agent" in t and "ce n'est pas une vérification indépendante" in t
