"""Note V108, round 58: do light and gas feel the same gravity in spiral lenses?"""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np
import pytest
import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V108_TOUR_58_LA_LUMIERE_ET_LE_GAZ.md")
PROTOCOL = "7c61cd6697832fbe078fb6c1ef46a189d65e7ad96c566a7324577a00ee5ea1fa"


def _round():
    with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
        return yaml.safe_load(fh)["round58"]


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def _result(name):
    with open(os.path.join(BASE, "results", f"tour58_{name}_v108.json"), encoding="utf-8") as fh:
        return json.load(fh)


@pytest.fixture(scope="module")
def mod():
    s = importlib.util.spec_from_file_location("t168t", os.path.join(BASE, "scripts", "168_tour58_loupes_v108.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["t168t"] = x
    s.loader.exec_module(x)
    return x


def test_known_formulas():
    r = _result("controles")
    assert abs(r["bulge_inside_its_half_light_radius"] - 0.5) < 1e-3 and abs(r["disc_face_on"] - 1) < 1e-3 and abs(r["nfw_projected"] - 1) < 2e-3
    assert all(abs(v - 1) < 0.002 for v in r["nfw_speed"]) and all(abs(v - 1) < 0.04 for v in r["mass_from_radius_over_published"].values())
    s = r["stars_minus_published_dex"]
    assert all(abs(s[n]) < 0.1 for n in ("J0915", "J0955", "J1251", "J1331")) and abs(s["J2141"]) > 0.1          # the known case chosen in advance is missed


def test_no_verdict_because_the_power_is_too_low():
    p, lim = _result("puissance")["real_radii_and_errors"], _round()["min_power"]
    assert min(p["lambda_0"]["same"], p["lambda_1"]["different"]) < lim <= _result("puissance")["base"]["lambda_0"]["same"]
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert "**Pas de verdict.**" in t and "non comptée" in t and "Ce n'est donc pas un soutien à la VCG" in t


def test_the_hint_is_fragile():
    r, a = _result("loupes"), _result("apres_coup")
    assert r["main"]["D"] > 9 and r["main"]["interval_95"][1] < 1 and abs(r["controls"]["without_the_lens"]["D"]) < 1
    assert r["controls"]["without_J1331"]["D"] < 9 and a["projection_free"]["0.1"]["interval_95"][1] > 1 and a["lower_bound_of_the_stars"]["-0.6"] < 9
    assert all(q["D"] > 0 for q in r["controls"].values())


def test_live_fit_of_the_five_lenses(mod):
    r = mod.analyse()
    assert abs(r["D"] - _result("loupes")["main"]["D"]) < 0.3 and abs(r["lambda"] - _result("loupes")["main"]["lambda"]) < 0.1


def test_the_bet_of_gemini_did_not_separate_anything():
    g = _result("loupes")["main"]["galaxies"]
    assert min(np.median([q["einstein"] for q in g[k].values()]) for k in ("lambda_1", "free")) > 0.8
