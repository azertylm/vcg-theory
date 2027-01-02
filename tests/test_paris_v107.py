"""Note V107, round 57: a halo that condenses while its energy is conserved."""
import ctypes
import hashlib
import importlib.util
import json
import os
import shutil
import sys

import numpy as np
import pytest
import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V107_TOUR_57_UN_HALO_QUI_SE_CONDENSE.md")
PROTOCOL = "12d21a45de1582ad398e5cf12f748dd5775b23cae8dc73b23f2b5ee0a8745e76"
gcc = pytest.mark.skipif(shutil.which("gcc") is None, reason="gcc missing")


def _result(name):
    with open(os.path.join(BASE, "results", f"tour57_{name}_v107.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _round():
    with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
        return yaml.safe_load(fh)["round57"]


@pytest.fixture(scope="module")
def mod():
    s = importlib.util.spec_from_file_location("t165t", os.path.join(BASE, "scripts", "165_tour57_condensation_v107.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["t165t"] = x
    s.loader.exec_module(x)
    return x


def _passing(rows):
    by = {}
    for q in rows:
        by.setdefault((q["m2_over_alpha"], q["a0"], q["edge"], q["m_ev"]), {})[q["kind"]] = q
    return [k for k, v in by.items() if len(v) == 2 and all(x["pass"] for x in v.values())], by


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_known_cases():
    r, c = _result("controles"), _round()["conduction"]
    assert r["ok"] and abs(r["isolated_core"]["radius_kpc"] / 80.5 - 1) < 0.02
    assert abs(r["ordinary_collapse"]["collapse_over_tr"] / c["collapse_over_tr"] - 1) < 0.15 and abs(r["ordinary_collapse"]["slope_rho"] + 2.19) < 0.1


def test_round_56_corrected():
    b = _result("bilan")
    assert len(b["scan"]) == 208 and b["passing"]["B3_anywhere"] == 0
    assert 0 < b["inside"]["median"] < 0.18 < b["inside"]["median"] - b["inside"]["attraction"]        # the attraction fills most of the gap
    lo, hi = _round()["gemini"]["phonon_energy"]
    assert lo <= b["inside"]["phonons"][1] <= hi


def _setting(m2a, m_ev):
    return next(q for q in _result("complet")["settings"] if q["setting"][0] == m2a and q["setting"][3] == m_ev)


def test_the_verdict_follows_the_rule():
    both, by = _passing(_result("simulation")["rows"])
    assert len(by) == 60 and sorted(both) == [(0.5, 0.7, 0, 1.3), (0.5, 0.7, 0, 3.2)]
    assert all(x["worst_error"] < 0.01 and not x["stalled"] for k in both for x in by[k].values())
    for m in (1.3, 3.2):                                                               # all the galaxies: one scenario only, so "partial"
        q = _setting(0.5, m)
        assert q["loose"]["n"] == 175 and q["loose"]["pass"] and not q["glued"]["pass"] and 0.85 < q["glued"]["covers"] < 0.9
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert "« partielle »" in t and "Une erreur corrigée" in t and "ce n'est pas une preuve" in t and "arXiv:2009.03003" in t


def test_a_normal_centre_is_not_counted():
    """The first criterion used the outer edge of the core: it was too kind to the glued scenario."""
    q = _setting(0.31, 1.3)["glued"]
    assert q["covers"] < q["covers_outer_edge"] and q["all_points_in"] < 0.8 and q["scatter"] > 0.1


def test_the_condensate_may_not_last():
    r = _result("apres_coup")["life"]
    assert all(v[k]["gyr"][1] < 3 for v in r.values() for k in ("loose", "glued"))


@gcc
def test_isolated_core_live(mod):
    bare = mod.Start(("halo", mod.S6.K76.halo(1e12), None))
    su = mod.Setup(0.3, 1.2, 1e-4, 2.0, bare.lrb, np.zeros(1200), phon=False)
    r = np.zeros(2)
    mod.lib().isolated(ctypes.byref(su.c), 1e12, 600, 1e-4, 0.3, mod.ptr(r))
    assert abs(r[0] * 1e3 / 80.5 - 1) < 0.02 and abs(r[1] / (-5 / 9 * mod.G * 1e24 / r[0]) - 1) < 0.02


@gcc
def test_two_galaxies_live(mod):
    c = _setting(0.5, 1.3)
    it = {q[0]: q for q in mod.S6.galaxies()}
    for name in ("NGC3917", "NGC5907"):
        st = mod.Start(it[name])
        for kind in ("loose", "glued"):
            v, old = mod.one(st, kind, tuple(c["setting"])), {q["name"]: q for q in c[kind]["rows"]}[name]
            assert abs(v["core_kpc"] / old["core_kpc"] - 1) < 0.02 and abs(v["star"] - old["star"]) < 0.005 and abs(v["error"]) < 1e-3


def test_light_sees_less_than_the_stars():
    r = _result("apres_coup")
    for k in ("loose", "glued"):
        assert 0.2 < r[k]["light_over_stars"]["10"] < r[k]["light_over_stars"]["20"] < 0.7
    assert all(q["core_over_r200"][2] < 0.1 for q in r["clusters"].values())
