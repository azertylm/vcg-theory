"""Note V100, round 50: smooth two-stage functions, five tests, preferred frame, and what a one-dimensional simulation hides."""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V100_TOUR_50_FONCTION_LISSE.md")
PROTOCOL = "a41dad2212f54b35ddb4acfc017ba0507bba4b331451541d185d006d4ac5169a"
BEST = (2e-6, 3.0, 5e-6, 60.0, 12.0)


def _result(name):
    with open(os.path.join(BASE, "results", f"tour50_{name}_v100.json"), encoding="utf-8") as fh:
        return json.load(fh)


@pytest.fixture(scope="module")
def forms():
    s = importlib.util.spec_from_file_location("t141t", os.path.join(BASE, "scripts", "141_tour50_formes_v100.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["t141t"] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_first_three_tests():
    f = _result("formes")["forms"]
    assert not any(q["three"] for q in f.values()) and not any(f[k]["ok_far"] for k in ("form_1", "form_2", "variant")) and not f["form_3"]["ok_growth"]
    r = _result("recherche")
    assert (r["n_grid"], r["n_galaxies"], r["n_static"]) == (432, 153, 9)
    b = r["final"][0]
    assert tuple(b["p"]) == BEST and b["three"] and b["t"] >= 0.90 and min(b["galaxies"].values()) >= 0.90 and max(b["far"].values()) <= 1.10
    assert max(b["profile"].values()) < 1.10 and b["bad_steps"] == 0


def test_no_form_passes_all_five():
    c = _result("cosmologie")
    assert c["checks"]["ok"] and all(q["ok_background"] and not q["ok_lyman"] for q in c["forms"].values())
    assert all(q["ok_background"] and q["ok_lyman"] for q in c["dbi"].values())
    e = _result("elargi")
    assert e["n_distinct"] == 911 and e["n_distinct_static"] == 114 and e["n_lyman"] == 0
    assert min(q["delta_chi2_lyman"] for q in [*e["two_stage"], *e["official"], *e["logarithm"]]) > 4


def test_one_dimension_hides_the_delay():
    """Post hoc: cold dark matter that starts with the linear delay ends about as high as the full simulation."""
    s = _result("saturation")
    for q in s.values():
        assert q["reduced"]["0.15-0.25"] > q["linear_0.2"] + 0.05 and abs(q["reduced"]["0.15-0.25"] - q["full"]["0.15-0.25"]) < 0.03
        assert q["sphere"][0]["contrast"] < 0.90


def test_static_part_can_be_recomputed(forms):
    r = forms.static(BEST, False)
    assert min(r["galaxies"].values()) == pytest.approx(0.903, abs=0.003) and r["ok_galaxies"] and r["ok_far"]
    assert forms.linear(BEST, (0.2,))["0.2"] == pytest.approx(0.8688, abs=1e-3)
    n = np.geomspace(1e-3, 1e8, 2000)
    assert np.all(np.diff(forms.shape(BEST, n)) >= 0) and forms.shape(BEST, n)[-1] == pytest.approx(7e-6, rel=1e-3)


def test_preferred_frame():
    r = _result("repere")
    assert min(q["margin"] for q in r["tests"]) == pytest.approx(579.1, abs=0.1) and r["neptune_scale_against_sun_limit"] == pytest.approx(4.63, abs=0.01)


def test_odds_do_not_change():
    import yaml
    o = yaml.safe_load(open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8"))["round50"]["odds"]["three"]
    t = open(os.path.join(BASE, "docs", "NOTE_V44_PARIS_CHIFFRES.md"), encoding="utf-8").read()
    assert sum(o) == 100 and "| 89,5 % | 86,5 % |" in t and "343 sur 492 pour Claude, 191 sur 276 pour Gemini" in t
