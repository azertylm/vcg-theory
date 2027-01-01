"""Note V103, round 53: what could calm the dust? The c2 term, collisions that lose energy, and weak lensing with an ideal friction."""
import hashlib
import importlib.util
import json
import os
import shutil
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V103_TOUR_53_CE_QUI_CALME_LA_POUSSIERE.md")
PROTOCOL = "37d137c40ceeaadfc1b56724a62cf9133fe8c90e13f204062d41f2a5c3f44d8b"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour53_{name}_v103.json"), encoding="utf-8") as fh:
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


def test_known_cases():
    r, f = _result("collisions_controles"), _result("frottement_controles")
    assert all(r[k]["ok"] for k in ("cooling", "smooth_flow", "same_as_round_52", "deep_well")) and f["ok"]
    assert abs(r["cold_clusters"]["median"][1]) < 0.10 < abs(r["cold_clusters"]["median"][0]) < 0.13                     # the centre of the clusters just misses the tolerance: said in the note


def test_c2_makes_the_dust_unstable():
    r = _result("terme_c2")
    assert r["dispersion"]["ok"] and 1e-9 < r["bound"]["positive"] < 1e-7 and r["canonical"]["over_bound"] > 1e4
    assert 0.30 < r["uniform_brake_loss"] < 0.40


def test_c2_growth_live():
    t = _module("t154t", "154_tour53_terme_c2_v103.py")
    a = t.grow(None, 0.2, 0.0, 1.0)
    assert abs(t.grow(None, 0.2, 1e-7, 1.0) / a - 1) < 0.10 and t.grow(None, 0.2, 2e-3, 1.0) > 1e6 * a


def test_collisions_do_not_make_mond():
    q = _result("collisions")
    assert not q["verdict"]["success"] and len(q["points"]) == 12
    assert all(p["galaxies"]["verdict"] != "forms" for p in q["points"].values())


@pytest.mark.skipif(shutil.which("gcc") is None, reason="gcc missing")
def test_collision_code():
    """Live: a hot layer cools as it must, a smooth flow feels nothing, and a deep well gives no energy."""
    t = _module("t153t", "153_tour53_collisions_v103.py")
    assert t.check_cooling()["ok"] and t.check_smooth_flow()["ok"] and t.check_deep_well(1e12)["ok"]


def test_lensing_with_ideal_friction():
    r = _result("lentillage")
    assert r["official"]["verdict"] == "fail" and 9 < r["official"]["delta"] < r["official"]["round_52"] and 0.5 < r["ratio_k1"]["0.5"] < 0.65


def test_the_note_gives_these_numbers():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    fr = lambda x, d=0: f"{x:.{d}f}".replace(".", ",")  # noqa: E731
    q, f = _result("collisions")["points"], _result("lentillage")
    for s in (fr(100 * 10 ** q["none"]["galaxies"]["median"]) + " %", fr(100 * 10 ** q["single_flow"]["galaxies"]["median"]) + " %", fr(f["official"]["delta"])):
        assert s in t
    assert np.isclose(f["official"]["delta"], 61.2, atol=0.5)
