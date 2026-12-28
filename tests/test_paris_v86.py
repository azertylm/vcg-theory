"""Note V86, round 36: the phase rule contained in the action of the VCG."""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V86_TOUR_36_REGLE_DE_PHASE_DE_L_ACTION.md")
PROTOCOL = "7cd240258b7a7e9375d6762ff67e2b0ad1a464853b256ec35cd279bda8ed1b67"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour36_{name}_v86.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _text():
    with open(NOTE, encoding="utf-8") as fh:
        return fh.read()


@pytest.fixture(scope="module")
def m():
    s = importlib.util.spec_from_file_location("ra95t", os.path.join(BASE, "scripts", "95_tour36_regle_action_v86.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["ra95t"] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    t = _text()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_wall_force_is_the_area_between_the_two_laws(m):
    """dF/dR from a direct minimisation of the energy, against W(g_N), for three laws."""
    for n in m.LAWS:
        assert np.allclose(m.identity(n), 1.0, atol=5e-4), n


def test_closed_form_and_deep_limit(m):
    """W = [a0^2 H - (g - g_N)^2] / 8 pi G ; deep regime: W / weight of a MOND-like halo = (4/3) sqrt(g_N / a0)."""
    a = m.LAWS["mu2D"][0]
    for y in (0.01, 0.3, 3.0, 30.0):
        g = float(m.gmond(y * a))
        assert (a * a * m.H("mu2D", g / a) - (g - y * a) ** 2) / (8 * np.pi * m.G) == pytest.approx(float(m.push(y * a)), rel=2e-3), y
    y = 1e-6
    g = float(m.gmond(y * a))
    assert float(m.push(y * a)) / ((g * g - (y * a) ** 2) / (8 * np.pi * m.G)) == pytest.approx(4 / 3 * y**0.5, rel=0.03)


def test_rule_recomputed(m):
    o = _result("regle_action")["static"]
    s = m.static()
    assert s["pi_zero"]["phi1_share"] == o["pi_zero"]["phi1_share"] == {"sparc": 0.0, "elliptical": 0.0, "cluster": 0.0}
    assert s["best_pi"]["pi_J_m3"] == pytest.approx(o["best_pi"]["pi_J_m3"], rel=1e-6) and s["best_pi"]["verdict"] == "success"


def test_the_good_score_does_not_hold():
    h = _result("controles_apres_coup")
    e = h["elsewhere_with_best_pi"]
    assert e["sparc_phi1_last_point"] > 0.9 and e["sparc_phi1_whole_curve"] < 0.15 and e["cluster_phi0"]["1R500"] == 0.0
    assert h["best_pi_whole_zone"]["verdict"] == "failure"
    assert h["runaway"]["best_pi"]["5Mpc_Myr"] < 100 and h["pi_needed_over_allowed"]["half_of_sparc"] > 1e4
    assert max(h["max_push_over_pressure"].values()) < 0.5
    assert max(h["energy_milky_way"]["gain_over_cost"]) < 0.6
    c = h["coexistence"]                                                      # the other branch: the dust stays, and gravity is far too strong
    assert c["residual_s"]["1.0"] < 1e-4 and c["sparc_last_point"]["mond_of_baryons_plus_dust_over_observed"]["p10"] > 1.5


def test_note():
    t = _text()
    t = t[t.index("## 2. Résultats"):]
    assert "personne d'autre n'a encore vérifié la dérivation" in t and "C'est une entorse à ma règle" in t
