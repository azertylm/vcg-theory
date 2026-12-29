"""Note V88, round 38: weight of inertia, gravity and black holes; does a0 follow H(z)?"""
import hashlib
import importlib.util
import json
import os
import sys

import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V88_TOUR_38_INERTIE_ET_POIDS.md")
PROTOCOL = "3aaed939c5faa6d60d6da1a27e22001f66044b60ba4381985204db371fe2c4f6"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour38_{name}_v88.json"), encoding="utf-8") as fh:
        return json.load(fh)


@pytest.fixture(scope="module")
def m():
    s = importlib.util.spec_from_file_location("in99t", os.path.join(BASE, "scripts", "99_tour38_inertie_v88.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["in99t"] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_weighing_and_speed(m):
    w, o, s = m.weighing(), _result("inertie"), m.sparc_weight()
    assert w["total"] == pytest.approx(o["weighing"]["total"], rel=1e-9) and w["total_over_dark_matter"] < 0.01
    assert w["milky_way"]["black_hole_share"] < 1e-4 and w["proton_share_from_motion_and_binding"] > 0.98
    assert s["largest"] < 1e-5 and s["n"] == o["sparc_weight"]["n"]


def test_a0_fits_recomputed(m):
    o = _result("inertie")
    r = m.alone(m.rc100(), 1.2, 9)
    assert r["a0"] == pytest.approx(o["single"]["rc100_high_z"]["a0"], rel=1e-6)
    d = m.fit([m.rc100()], "constant")["m2lnL"] - m.fit([m.rc100()], "hubble")["m2lnL"]
    assert d == pytest.approx(o["rc100_alone"]["delta_constant_minus_hubble"], abs=0.05)


def test_verdict_and_its_weakness():
    o, h, c = _result("inertie"), _result("controles_apres_coup"), _result("controles")
    assert o["verdict"] == "constant" and o["official"]["delta_constant_minus_hubble"] <= -9
    assert h["mass_errors_doubled"]["delta_constant_minus_hubble"] > 0 and h["spread_dex"] > 0.3
    assert all(c[f"truth_{k}"]["right_verdict_share"] == 1.0 for k in ("constant", "hubble"))
