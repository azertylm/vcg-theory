"""Note V90, round 40: can public data already exclude black holes born in the Big Bang?"""
import hashlib
import importlib.util
import json
import math
import os
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V90_TOUR_40_TROUS_NOIRS_DEJA_TESTABLES.md")
PROTOCOL = "788bb63f951bd27e7a24039012a5e98498a209b917c32a30f4c33f84e06b623e"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour40_{name}_v90.json"), encoding="utf-8") as fh:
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


def test_grey_body_and_flashes():
    m, o, c = _load("t105t", "105_tour40_hawking_subaru_v90.py"), _result("bords"), _result("bords_checks")
    assert m.transmission(0.25, 1, 0, 0.0) == pytest.approx(m.rw_transmission(0.25, 1), rel=1e-4)          # two different equations
    assert m.transmission(0.35, 1, 1, 0.9) > 0 > m.transmission(0.25, 1, 1, 0.9)                          # the spin amplifies slow waves only
    assert c["photon_power_no_spin"]["value"] == pytest.approx(3.36e-5, rel=0.01) and c["largest_amplification_extreme_spin"]["value"] == pytest.approx(0.044, abs=0.001)
    x = o["subaru"]["official"]["m_max_g"]
    assert m.events(x * 0.9, [4.0, 15.0], 0.5) < 3 < m.events(x * 1.1, [4.0, 15.0], 0.5)
    assert 2e17 < o["hawking"]["spins"]["0.0"]["m_min_g"] < 4e17 < o["hawking"]["spins"]["0.9"]["m_min_g"]


def test_mars_and_loeb():
    m, o, k = _load("t106t", "106_tour40_mars_v90.py"), _result("mars"), _result("mars_checks")["linear_against_direct_1e24_g"]
    assert k["rms_difference_m"] < 1e-3 * k["rms_direct_m"]
    p = m.Pair("mars", 2.0)
    far = p.response(p.pull(np.tile([0.0, 0.0, 200.0], (p.n + 1, 1)), m.GMS * 1e-3))                       # tides fall as the cube of the distance
    near = p.response(p.pull(np.tile([0.0, 0.0, 100.0], (p.n + 1, 1)), m.GMS * 1e-3))
    assert np.abs(near).max() / np.abs(far).max() == pytest.approx(8, rel=0.05)
    assert o["detectable_masses"] == [] and not o["loeb"]["confirmed"]
    assert _result("controles")["loeb"]["his_estimate_recomputed_1e20"] == pytest.approx(1.9e-13, rel=0.03)
    assert max(x["false_sun_loss_std_msun_per_year"] for q in ("mars_10", "mars_20", "saturn_13") for x in o[q]["masses"].values()) < 5e-14 / 5


def test_bubbles_and_relics():
    m, o, c = _load("t107t", "107_tour40_bulles_reliques_v90.py"), _result("bulles"), _result("bulles_checks")
    assert c["false_vacuum_share"]["value"] == pytest.approx(c["false_vacuum_share"]["expected"], rel=0.01)
    assert m.gstar(1e4) == pytest.approx(106.75, abs=0.05) and m.gstar(10.0) == pytest.approx(86.25, abs=0.1)
    r = o["relics"]
    assert m.relic(r["largest_starting_mass_g"], 0.05)["y"] == pytest.approx(4.39e-10, rel=0.01) and r["all_allowed"]
    assert min(x["bubbles"]["snr_lisa"] for x in o["bubbles"]["alpha"].values()) > 10


def test_window_and_odds():
    d = _result("controles")["open_decades"]
    assert d["mine"] == pytest.approx(math.log10(1e22 / _result("bords")["hawking"]["spins"]["0.0"]["m_min_g"]), rel=1e-6)
    assert d["mine"] >= 4 and d["if_hubble_counts"] < 4
