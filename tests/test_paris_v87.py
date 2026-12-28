"""Note V87, round 37: momentum of the Big Bang, momentum of voids, energy of explosions."""
import hashlib
import importlib.util
import json
import os
import sys

import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V87_TOUR_37_ELAN_DU_BIG_BANG.md")
PROTOCOL = "4711dc26de95d31fed208be3e5ae434b3fd7df75eacb8585e62bafd3fd3117b9"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour37_{name}_v87.json"), encoding="utf-8") as fh:
        return json.load(fh)


@pytest.fixture(scope="module")
def m():
    s = importlib.util.spec_from_file_location("el97t", os.path.join(BASE, "scripts", "97_tour37_elan_v87.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["el97t"] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_distance_formulas(m):
    c = m.checks()
    assert c["einstein_de_sitter_z1"] == pytest.approx(1, abs=1e-5) and c["open_empty_over_milne_z2"] == pytest.approx(1, abs=1e-5)
    assert all(v == pytest.approx(1, abs=1e-5) for v in c["timescape_numeric_over_closed"].values())
    assert c["timescape_small_f_over_eds_z1"] == pytest.approx(1, abs=1e-4)


def test_energies_recomputed(m):
    e, o = m.energies(), _result("elan")["energies"]
    assert e["explosions_over_dark_energy"] == pytest.approx(o["explosions_over_dark_energy"], rel=1e-9)
    assert e["explosions_max_over_dark_energy"] < 1e-4 < e["stars_over_dark_energy"] < 0.01 and e["galaxy"]["over_a0"] < 1e-5


def test_verdict():
    d, h = _result("elan"), _result("controles_apres_coup")
    assert d["delta_chi2"]["official"]["momentum_and_matter"] > 100 and abs(d["delta_chi2"]["supernovae"]["timescape"]) < 5
    assert d["delta_chi2"]["official"]["timescape"] > h["transverse_only"]["official"]["delta_chi2"]["timescape"] > 10 and d["verdict"] == "worse"
