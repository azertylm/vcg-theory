"""Note V105, round 55: AeST with a small Q0. Conservation law, growth of the vector, pulsars, map."""
import hashlib
import importlib.util
import json
import math
import os
import sys

import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V105_TOUR_55_LA_DERNIERE_PORTE.md")
PROTOCOL = "a1211a868051ba49e01ad3ffa4ca1e1c2530ec293d6fa580e2faf225b421023c"
ADDENDUM = "8cf9ce715763db9d4d25b79c33b1292d4c09ff677ba6c6e8c0d1edb070248494"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour55_{name}_v105.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _round():
    with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
        return yaml.safe_load(fh)["round55"]


def _module():
    s = importlib.util.spec_from_file_location("t160t", os.path.join(BASE, "scripts", "160_tour55_petit_q0_v105.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["t160t"] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    a, b, c = (t.index(k) for k in ("## 1. Protocole", "## 1 bis.", "## 2. Résultats"))
    assert [hashlib.sha256(q.strip().encode()).hexdigest() for q in (t[a:b], t[b:c])] == [PROTOCOL, ADDENDUM]


def test_the_formal_calculation():
    r = _result("formel")
    assert r["ok"] and r["conservation"]["ok"] and r["conservation_3d"]["ok"] and r["conservation_3d"]["turning_term_needed"]
    assert r["vector_mass"]["ok"] and r["decoupling"]["ok"] and r["alpha1"]["ok"]


def test_alpha1_and_decoupling_live():
    m = _module()
    assert m.alpha1()["ok"] and m.decoupling()["ok"]


def test_growth_live():
    """The published examples again, with the two ways of computing the growth."""
    m, r, p = _module(), _result("carte"), _round()

    class Sky(m.Sky):
        def __init__(self):
            with open(os.path.join(BASE, "constants.yaml"), encoding="utf-8") as fh:
                h0 = yaml.safe_load(fh)["v40_2"]["h0_km_s_mpc"]
            self.m, self.c, self.r, self.h = 0.315, 0.265, 9.2e-5, h0 / m.C_KMS
            self.l = 1 - self.m - self.r
    assert m.check_growth(Sky())["ok"]
    for k, q in p["examples"].items():
        g = m.growth(Sky(), q["Q0"], q["KB"], 1e-10, 1 / 1091) / math.log(10)
        assert abs(g - r["examples"][k]["log10_cmb"]) < 0.3 and abs(r["examples"][k]["brute_log10_cmb"] - r["examples"][k]["log10_cmb"]) < 0.02


def test_the_verdict_follows_the_rule():
    r, p = _result("carte"), _round()
    mild = math.log10(p["growth"]["mild"])
    w = r["window"]["log10_today"]
    assert any(q < mild for row in w for q in row)                                     # a corner is left
    assert r["smallest_growth_in_the_window"]["1e-05"] > mild and r["verdict"] == "closed_by_pulsars"
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert "« fermée par les pulsars »" in t and "**92,0 %**" in t and "avis d'un spécialiste" in t


def test_planck_does_not_impose_geminis_limit():
    r, p = _result("carte"), _round()
    assert all(q["Q0"] < p["gemini"]["Q0_z1090"] for q in p["examples"].values())
    assert all(q["log10_cmb"] < 5 for q in r["examples"].values()) and r["examples"]["exp"]["log10_today"] > 10
    assert r["limits"]["1090"]["with_H"] < 0.8 * r["limits"]["1090"]["gemini"]
