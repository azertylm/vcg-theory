"""Note V85, round 35: the KiDS analysis applied to the simulated universe MICE2."""
import hashlib
import importlib.util
import json
import os
import sys

import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V85_TOUR_35_UNIVERS_SIMULE.md")
PROTOCOL = "1d44a03e725a2a925711490a2a84555b9637d887a020d8b9dc17f8fbba22e119"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour35_{name}_v85.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _text():
    with open(NOTE, encoding="utf-8") as fh:
        return fh.read()


@pytest.fixture(scope="module")
def m():
    s = importlib.util.spec_from_file_location("mi93t", os.path.join(BASE, "scripts", "93_tour35_mice_v85.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["mi93t"] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    t = _text()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_direct_tests_recomputed(m):
    o = _result("mice")
    for k, (kind, rng, free) in {"official": ("noisy", "official", False), "outer_free": ("noisy", "outer", True), "true_outer_free": ("true", "outer", True)}.items():
        r = m.kids_against(kind, rng, free)
        assert r["chi2"] == pytest.approx(o["direct"][k]["chi2"], rel=1e-6) and r["n"] == o["direct"][k]["n"], k
    q = m.direct_leak()
    assert q["k"] == pytest.approx(o["direct_leak"]["k"], abs=1e-6) and q["mean_ratio_outer"] == pytest.approx(o["direct_leak"]["mean_ratio_outer"], rel=1e-6)
    assert o["direct"]["outer_free"]["p"] < 0.01 < 0.05 < o["direct"]["true_outer_free"]["p"]


def test_blur_alone_passes_the_threshold():
    """The criterion of -0.10 dex was met by blurred normal haloes, before any MICE profile was read."""
    b = _result("controles")["apparent_concentration_of_blurred_normal_haloes"]
    assert abs(b["sharp|official|narrow"][0]) < 0.01
    assert all(b[f"{s}|official|narrow"][0] < -0.25 for s in ("softening", "softening+0.43arcmin", "softening+0.85arcmin"))
    assert _result("mice")["verdict"] == {"mice_biased": True, "gemini_case": "2", "mine": "unchanged"}


def test_note():
    t = _text()
    t = t[t.index("## 2. Résultats"):]
    assert "Le critère de Gemini (−0,10 dex) était donc franchi d'avance" in t and "Aucune n'est à citer comme un résultat" in t
