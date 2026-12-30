"""Note V98, round 48: Gemini's impossibility argument against staircase functions, and the depth rule on groups and ellipticals."""
import hashlib
import importlib.util
import json
import os
import sys

import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V98_TOUR_48_PREUVE_ET_PROFONDEUR.md")
PROTOCOL = "f1a4a8c45e6698651128a8c35193b8d6379de3b97a66dea3193a83d324a7ed6e"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour48_{name}_v98.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


@pytest.fixture(scope="module")
def stairs():
    return _load("t131t", "131_tour48_escalier_v98.py")


@pytest.fixture(scope="module")
def depth():
    return _load("t132t", "132_tour48_profondeur_v98.py")


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_known_cases(stairs):
    assert stairs.checks()["ok"] and _result("controles")["ok"] and _result("puits_controles")["ok"]


def test_a_staircase_meets_the_criteria(stairs):
    r = _result("escalier")
    ok = [q for q in r["rows"] if q["t_cosmic"][0] >= 0.9 and q["t_cosmic"][1] >= 0.5 and q["drift"] <= 0.02 and min(q["galaxies"].values()) >= 0.9 and max(q["far"].values()) <= 1.10]
    assert len(r["rows"]) == 64 and len(ok) == r["n_ok"] == 5 and r["n_ok_newton"] == 0
    b = r["best"]
    kf = stairs.stairs(b["spacing"], b["height"], b["width"])
    stairs.set_grid(b["width"], 3.0)
    assert stairs.transfer(kf, [0.2])[0] == pytest.approx(b["t_cosmic"][0], rel=1e-3)


def test_phases_were_published_and_have_not_moved(depth):
    old, new = _result("phases"), depth.phases()
    assert set(old) == set(new) and all(old[k]["phase"] == new[k]["phase"] and old[k]["depth"] == pytest.approx(new[k]["depth"], rel=1e-4) for k in old)
    assert sum(q["score"] for q in new.values()) == 32


def test_the_depth_rule_fails_with_every_control(depth):
    r = _result("profondeur")
    s, _ = depth.compare()
    assert s["verdict"] == r["official"]["verdict"] == "failure" and (s["right"], s["n"]) == (16, 23)
    assert all(q["verdict"] == "failure" for q in r["controls"].values())
    assert r["odds"] == [89.0, 5.0, 3.0, 2.5, 0.5] and sum(r["odds"]) == 100
    w = _result("controles_apres_coup")["rule"]["with_bilek_mond"]
    assert (w["right"], w["n"]) == (20, 26) and 0.65 < w["share"] < 0.80 and w["share"] > w["all_phi0"]


def test_published_group_masses_match_their_radii(depth):
    """Delta x critical density x volume, for the four groups at Delta = 1250 or 2500 nearest to us."""
    m = depth.M.LIT["round48_masses"]["groups"]
    rho = 3 * 70**2 / (8 * 3.14159265 * depth.M.G)
    for n, d, z in (("NGC 5044", 1250, 0.009), ("NGC 1550", 2500, 0.0124), ("NGC 2563", 2500, 0.0149), ("A 262", 2500, 0.0163)):
        r = depth.P["group_gas"][n][0] / 1e3
        assert m[n] * 1e13 == pytest.approx(4 / 3 * 3.14159265 * r**3 * d * rho * (0.3 * (1 + z) ** 3 + 0.7), rel=0.02)
