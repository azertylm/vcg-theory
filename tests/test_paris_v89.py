"""Note V89, round 39: inertia from the vacuum (exact circular orbit in de Sitter, SPARC, binaries, lensing) and black holes from the Big Bang."""
import hashlib
import importlib.util
import json
import math
import os
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V89_TOUR_39_INERTIE_DU_VIDE_ET_TROUS_NOIRS.md")
PROTOCOL = "12f275220287c13c4f0fbb3177f2bd09abb8fec3201637f07927c8d952c1e8fc"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour39_{name}_v89.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


@pytest.fixture(scope="module")
def v():
    return _load("t101t", "101_tour39_vide_v89.py")


@pytest.fixture(scope="module")
def b():
    return _load("t103t", "103_tour39_trous_noirs_v89.py")


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_vacuum_reading_on_known_cases(v):
    r = 0.6
    assert v.reading(0.3, r, 1e-12) == pytest.approx(math.sqrt(1 + r * r / (1 - r * r)), rel=1e-6)      # straight line
    assert v.reading(1.0, 1e-12, 1e-12) == pytest.approx(1.0, rel=1e-6)                                 # at rest in de Sitter
    a, s = v.A0 / v.A_LAMBDA, 200e3 / v.C
    assert v.low_gap(a, s) / a == pytest.approx(math.pi * s / 3, rel=0.01)                              # orbit : proportional to the speed


def test_vacuum_verdicts(v):
    o, c, g = _result("vide"), _result("controles"), v.gemini()
    assert g["ratio_to_observed"] == pytest.approx(9.03, abs=0.01) and g["overshoot"]["4.00"]["max_mu"] == pytest.approx(4 * math.sqrt(2) / 3**1.5, rel=1e-6)
    assert not o["vacuum"]["universal"] and max(c["fine_scan"]["slope_with_acceleration_at_best"]) < 0.3
    assert o["light"]["baryons_only_1e11.4"]["chi2"] > 200 and abs(o["a0_z"]["official"]["delta_constant_minus_hubble"]) < 9
    assert v.saturn()["standard"]["precession_mas_cy"] == pytest.approx(-0.0149, abs=2e-4)


def test_sparc_verdict():
    s, c = _result("sparc"), _result("controles")["sparc"]
    assert s["official_failure"] and s["fits"]["vacuum"]["interval_95"][0] > 0
    assert s["a_lambda"] / c["two_free"]["x"][0] > 8                                                   # galaxies want a scale nine times smaller than dark energy
    assert c["vacuum_other_start"]["m2lnL"] == pytest.approx(s["fits"]["vacuum"]["m2lnL"], abs=0.1)


def test_black_holes_from_the_big_bang(b):
    assert float(b.omega_induced(1.0, lambda q: np.ones_like(q))[0]) == pytest.approx(0.8222, rel=2e-3)  # Kohri and Terada 2018
    x, o, t = b.birth(1e20), _result("trous_noirs"), _result("controles")["top_hat"]
    assert 5e-16 < x["energy_share"] < 5e-15 and 5e-3 < x["frequency_hz"] < 3e-2
    assert o["testable"] and t["lowest_snr"] < 10 and min(z["snr"] for z in t["cases"] if z["mass_g"] > 2e18) > 10
