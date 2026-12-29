"""Note V96, round 46: bursts seen by both Ulysses and BATSE, the figure of Marani et al. 1999, blazars behind two dwarfs."""
import hashlib
import importlib.util
import json
import math
import os
import sys

import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V96_TOUR_46_ARCHIVES_DES_SONDES.md")
PROTOCOL = "bbad3869718d9676f80d54285f8ed36b3a87ca1d4c75db47e8442a74f9e748a6"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour46_{name}_v96.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_figure_of_1999():
    d, med = _load("t127t", "127_tour46_figure_v96.py").ratios()
    r = _result("figure")
    assert len(d) == r["marks"] == 61 and med == pytest.approx(r["median_ratio"]) and 48 < med < 52          # median line of the article: 50
    assert 10 ** max(abs(d)) == pytest.approx(r["largest_ratio"]) and 2 < r["largest_ratio"] < 3 and r["beyond_3.5"] == 0
    assert min(v for k in ("1.0", "10.0") for v in r["real_limits"][k].values()) > 1 and not r["odds_move"]   # nothing is excluded by the real data


def test_limits():
    m, u, c, k = _load("t126t", "126_tour46_ulysses_v96.py"), _result("ulysses"), _result("ulysses_checks"), _result("controles")
    assert c["point_source"]["value"] == pytest.approx(c["point_source"]["expected"], rel=0.03)
    assert m.background_limit(1.0, 0.0) == pytest.approx(-math.log(0.05)) and m.background_limit(1.0, 14.0) > 5
    assert m.as_difference(3.0) == pytest.approx(1.0)
    x = u["limits"]
    assert x["x3_1.0"]["60"]["3e+22"] > 1 > x["x3_1.0"]["700"]["3e+22"] > x["x3_1.0"]["700"]["1e+23"] > 0.3
    assert min(x["x3_10.0"]["700"][l] for l in ("1e+21", "1e+22", "3e+22", "1e+23", "3e+23")) > 1
    assert u["false_cases_700"]["0.02"]["1e+23"] > 1 and u["bursts_needed_for_a_tenth_at_1e23"] > 3000
    assert 1 < k["limit_700_by_size"]["3e+22"]["largest_size_with_a_limit"] < 2 and k["blazars"]["inside_0.2"] == {"Willman_1": 0, "Carina_III": 0}


def test_note_and_odds():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert "Les archives déjà comparées ne disent rien" in t and "7 sur 7 pour moi, 1 sur 2 pour Gemini" in t and "### Ma correction" in t
    assert "particules 88,0 %, hybride 6,0 %, MOND 3,0 %, trous noirs du Big Bang 2,5 %, autre 0,5 %" in t
