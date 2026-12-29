"""Note V92, round 42: which dwarf galaxy could settle the question of black holes born in the Big Bang?"""
import hashlib
import importlib.util
import json
import os
import sys

import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V92_TOUR_42_QUELLE_GALAXIE_TRANCHERAIT.md")
PROTOCOL = "1d8b9dfe42a3ccfdb4078febed0e2491b234c638304147cff01a5b3c0d7b1f63"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour42_{name}_v92.json"), encoding="utf-8") as fh:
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


def test_bubbles():
    m, o, c = _load("t112t", "112_tour42_bulles_v92.py"), _result("bulles"), _result("bulles_checks")
    assert c["exact_expansion_worst_error"] < 1e-8 and c["fast_transition"]["x"] == pytest.approx(c["fast_transition"]["expected"], rel=1e-3)
    r = [x for x in o["rows"] if x["beta_over_h"] == 6.0 and x["threshold"] == 0.45][0]
    assert m.exponent(100.0, 6.0, 0.45)[0] == pytest.approx(r["new"], rel=1e-4)
    assert o["worst_gap_new_old"] < 0.15 < o["worst_gap_new_fit"] and o["verdict"] == "old script confirmed"
    q = [x["published_fit"] / x["new"] for x in o["rows"][:5]]
    assert all(a > b for a, b in zip(q, q[1:]))                                                  # not a constant factor of two


def test_forecast():
    m, o, c, k = _load("t113t", "113_tour42_galaxies_v92.py"), _result("galaxies"), _result("galaxies_checks"), _result("controles")["forecast"]
    assert c["no_black_holes_no_signal"] < 1e-6 and c["grows_as_number_of_stars"]["ratio"] == pytest.approx(4, rel=1e-3)
    assert c["against_simulated_counts"]["mean"] == pytest.approx(c["against_simulated_counts"]["asimov"], rel=0.03)
    a, b = o["calibration"], o["part_c"]
    assert a["factor"] * a["triangulum_hubble_prior"] == pytest.approx(3.7) and a["segue_calibrated"] < 2
    assert b["core"]["total_measured"] < 2 < 5 < b["cusp"]["total_measured"] < b["published"]["total_measured"]
    assert 3 < k["total_well_measured"] < 5 and k["galaxies_needed"]["5_sigma"] == 6
    d = m.dwarfs()
    g = m.galaxy(d["segue_1"], "cusp")
    s = a["factor"] * m.expected(g["stars"], g["eta"], g["error_ln"], m.prior("webb")) ** 0.5
    assert s == pytest.approx([x for x in b["cusp"]["measured"] if x["key"] == "segue_1"][0]["sigmas"], rel=0.02)
    assert m.galaxy(d["bootes_1"], "published")["eta"] < 0.01                                      # the control galaxy


def test_no_update_of_the_odds():
    o, x = _result("galaxies")["part_b"], _result("controles")["arithmetic"]
    assert o["cusp"]["chi2_f1"] < 9 and o["cusp"]["limit_95"] > 1
    assert x["G1"] and x["G2"] and x["ratio"] == pytest.approx(2, rel=0.02) and x["capture_change_if_dispersion_halved"] == pytest.approx(2)
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert "6 sur 8 pour moi, 4 sur 6 pour Gemini" in t and "2409.01993" in t
