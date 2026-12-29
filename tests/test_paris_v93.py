"""Note V93, round 43: safer dwarf galaxies, tides, and X-ray flashes of a neutron star."""
import hashlib
import importlib.util
import json
import math
import os
import sys

import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V93_TOUR_43_GALAXIES_SURES_ET_RAYONS_X.md")
PROTOCOL = "be48f66d219698820f6ff8d40bd8ddd6961590d1cd7d57719e70055b46ae599b"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour43_{name}_v93.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_cleaned_forecast_and_tides():
    m, o, c, k = _load("t115t", "115_tour43_naines_marees_v93.py"), _result("naines"), _result("naines_checks"), _result("controles")["galaxies"]
    a = o["part_a"]
    assert c["no_stripping"] == pytest.approx(1) and c["inner_cusp_left_at_1_percent"]["value"] == pytest.approx(0.84, abs=0.01)
    assert c["total_of_round_42"]["value"] == pytest.approx(a["total_round_42"])
    assert math.exp(m.robust(1e4, 0.2)) == pytest.approx(5)                                        # one galaxy alone can never convince
    assert 4.2 < a["literal_total"] < a["total_round_42"] and 3.5 < a["may_be_empty_total"] < 5
    r = [x for x in o["part_b"] if x["galaxy"] == "Bootes II" and x["scale_pc"] == 300 and x["bound_fraction"] == 0.01][0]
    assert m.before_after(1.92, 33.0, 300.0, 0.01)["captures_ratio"] == pytest.approx(r["captures_ratio"], rel=0.02)
    assert o["part_b_range"][0] < 0.5 and 1.0 < o["part_b_range"][1] < 1.1
    assert k["0.5"]["cleaned_may_be_empty"] < 3 < k["1.0"]["cleaned_may_be_empty"] < 4


def test_xray_flashes():
    m, o, c, k = _load("t116t", "116_tour43_rayons_x_v93.py"), _result("rayons_x"), _result("rayons_x_checks"), _result("controles")["xrays"]
    assert m.geometric(1.0) == pytest.approx(3 / math.sqrt(5)) and c["wave_peak"]["value"] == pytest.approx(c["wave_peak"]["expected"], rel=0.01)
    assert c["optical_depth"]["mine_official"] == pytest.approx(c["optical_depth"]["published"], rel=0.05)
    s, h = m.X["source_star"], m.X["halo"]
    r, t = m.flashes(1e21, s["distance_kpc"], s["l"], s["b"], h, 1.0)
    assert r == pytest.approx(k["simple_impact_1"]["events_per_year"]) and r == pytest.approx(o["smc_x1"]["1e+21"]["events_per_year"], rel=0.03)
    assert m.flashes(4e21, s["distance_kpc"], s["l"], s["b"], h, 1.0)[0] == pytest.approx(r / 2, rel=1e-3)        # rate falls as the square root of the mass
    assert o["archives_exclude"] == [] and max(v["events_in_archives"] for v in o["smc_x1"].values()) < 0.3
    n = k["nicer_60_days_limits"]
    assert n["mine_with_their_cuts"] > 5 * n["published"]                                            # unexplained gap, stated in the note


def test_white_dwarfs_and_odds():
    o, k = _result("rayons_x")["white_dwarfs"], _result("controles")["white_dwarfs"]
    assert o["elt"]["1e+23"]["feasible"] and not o["james_webb"]["1e+23"]["feasible"] and not o["rubin"]["1e+23"]["feasible"]
    assert not k["light_of_the_cloud"]["elt"]["feasible"] and k["false_alarms_at_5_sigma"] > 100
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert "4 sur 7 pour moi, 0 sur 3 pour Gemini" in t and "Aucune part ne change chez moi" in t
