"""Note V94, round 44: gamma rays of dwarf galaxies, the NICER riddle, hot subdwarfs of the Small Magellanic Cloud."""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V94_TOUR_44_FERMI_ET_LES_PARTICULES.md")
PROTOCOL = "1e6762f79997aaff33de6e3830d55d86db2d001f1594e772c8b0658488dee6bb"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour44_{name}_v94.json"), encoding="utf-8") as fh:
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


def test_fermi_reproduces_the_published_masses():
    m, o = _load("t118t", "118_tour44_fermi_v94.py"), _result("fermi")
    b = o["samples"]["bb"]
    for k, v in m.D["published"].items():
        assert b[k]["mass_gev"] == pytest.approx(v["mass"], rel=0.002)
    assert [round(b[k]["mass_gev"], 1) for k in ("measured", "benchmark", "inclusive")] == [112.5, 142.5, 180.5]
    c = _result("fermi_checks")
    assert c["sensitivity_recovered"]["value"] == pytest.approx(4e-26, rel=0.02) and c["unrelated_sources"]["share_S_over_C_above_20"] == 0


def test_fermi_verdict_and_its_weak_point():
    o, k = _result("fermi"), _result("controles_fermi")
    b = o["samples"]["bb"]["inclusive"]
    assert o["verdict"] == "credible signal" and b["shuffle"]["p"] <= 0.01 and b["duel"]["S_over_C"] >= 20
    w = k["removed"]["Willman 1"]
    assert w["p_shuffle"] > 0.05 and 1 < w["S_over_C"] < 20                                       # undecided without one doubtful galaxy
    assert k["removed"]["Willman 1 et Carina III"]["TS"] < 3
    s = k["simulations"]
    assert s["nothing"]["rule_passed"] < 0.01 and s["eight_ordinary_sources"]["rule_passed"] < 0.01 and 0.1 < s["true_signal"]["rule_passed"] < 0.4
    lim = o["limits"]["bb"]
    assert 100 < lim["benchmark"]["thermal_excluded_up_to_gev"] < 130 and lim["may_be_empty_J_over_2"]["thermal_excluded_up_to_gev"] < 60


def test_nicer_and_hot_subdwarfs():
    m, o, k, c = _load("t120t", "120_tour44_nicer_sdb_v94.py"), _result("nicer_sdb"), _result("controles"), _result("nicer_sdb_checks")
    assert c["printed_formula_equals_round_43"]["printed"] == pytest.approx(c["printed_formula_equals_round_43"]["round_43"], rel=0.01)
    assert c["large_disc_geometric"]["value"] == pytest.approx(c["large_disc_geometric"]["expected"], rel=0.01)
    assert 3 < o["nicer"]["gap_left"] < 4.5
    assert m.ab_magnitude() == pytest.approx(o["subdwarfs"]["magnitude"]) and 22.8 < m.ab_magnitude() < 23.2
    assert float(m.finite([400.0], 0.01, np.array([9.0]))[0]) == pytest.approx(1.0, abs=0.01)     # nothing far from the line of sight
    v = k["variants"]
    assert v["protocol"]["1e+23"] == pytest.approx(o["subdwarfs"]["masses"]["1e+23"]["events"])
    assert k["crossings_of_the_disc"]["1e+23"] == pytest.approx(v["protocol"]["1e+23"], rel=0.2)
    assert v["official_depth"]["2e+22"] < 3 < v["crowded_1_percent_two_frames"]["1e+23"]


def test_note_and_odds():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert "Ce n'est pas une découverte" in t and "4 sur 8 pour moi, 2 sur 4 pour Gemini" in t
    assert "particules 91,0 %, hybride 4,5 %, MOND 2,2 %, trous noirs du Big Bang 1,9 %, autre 0,4 %" in t
    assert 91.0 + 4.5 + 2.2 + 1.9 + 0.4 == pytest.approx(100)
