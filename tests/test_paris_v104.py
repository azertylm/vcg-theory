"""Note V104, round 54: a later wall for the one-field theory, and what moves in AeST when the dust moves."""
import hashlib
import importlib.util
import json
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V104_TOUR_54_LA_DATE_DE_DEPART.md")
PROTOCOL = "89e291eb935a38aecc10dd9a248222dcb42e13ec0ac40f15b25dc7d539a95519"
DATES = ("1.5", "1.0", "0.7", "0.5", "0.3")


def _result(name):
    with open(os.path.join(BASE, "results", f"tour54_{name}_v104.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _module(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_round_53_is_recovered():
    r = _result("controles")
    assert r["ok"] and r["ratio_error"] < 0.01


def test_the_formal_calculation():
    """In slow motion the polarised dust of AeST is conserved together with the bare dust, as in the khronon theory."""
    r = _result("aest")
    assert r["ok"] and r["dynamics"]["ok"] and not r["dynamics"]["bare_dust_alone_conserved"]
    assert r["answers"] == {"mond_mass_in_the_conservation_law": True, "mond_in_free_fall": False, "published_law_at_rest": True}


def test_dynamics_live():
    """The three field equations, derived again."""
    t = _module("t158t", "158_tour54_aest_v104.py")
    assert t.dynamics()["ok"] and t.limits()["ok"]


def test_the_law_is_not_what_lacks_at_200_kpc():
    m = _result("masse")
    assert m["mond_over_cold"]["200.0"][1] > 1 > m["braked_over_cold"]["200.0"][1] and m["dust_needed_over_halo"]["200.0"][1] > 2


def test_the_verdict_follows_the_rule():
    g, f = _result("galaxies"), _result("lentillage")
    ok = [z for z in DATES if g[f"date_{z}"]["verdict"] == "forms" and f[f"date_{z}"]["delta"] < 9]
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert ("Aucune date ne convient" in t) == (not ok)
    for z in DATES:
        assert f"{100 * 10 ** g[f'date_{z}']['median']:.0f} %" in t and f"{f[f'date_{z}']['delta']:.0f}" in t
