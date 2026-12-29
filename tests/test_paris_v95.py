"""Note V95, round 45: the dark matter of the dwarfs redone, known sources behind, gamma-ray bursts seen by two satellites."""
import hashlib
import importlib.util
import json
import math
import os
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V95_TOUR_45_WILLMAN_1_ET_SURSAUTS_GAMMA.md")
PROTOCOL = "67aeaabfcd56b5dfbe47b1bd26d8b98064daca7f4e580b2b20b00a6ace5b45d9"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour45_{name}_v95.json"), encoding="utf-8") as fh:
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


def test_dark_matter_redone():
    m, o, c, k = _load("t122t", "122_tour45_facteurs_j_v95.py"), _result("facteurs_j"), _result("facteurs_j_checks"), _result("controles")["dwarfs"]
    assert c["carina_3_as_published"]["mine"] == pytest.approx(19.70, abs=0.02) and c["unchanged_J_gives_round_44"] == pytest.approx(17.196, abs=0.01)
    d = m.F.load()
    new, rows, pop = m.redo(d["names"], d["logj"])
    assert new[list(d["names"]).index("Willman_1")] == pytest.approx(o["galaxies"]["Willman_1"]["new"]) and pop["mean_km_s"] == pytest.approx(3.02, abs=0.01)
    a = o["official"]
    assert o["verdict"] == "does not hold" and a["p_shuffle"] > 0.01 and a["S_over_C"] < 20
    assert k["same_changes_given_at_random"]["share_that_keep_the_verdict"] < 0.1                  # the verdict of round 44 hung on one table of J
    assert 10 < k["recipe_raised_to_match_well_measured"]["S_over_C"] < 20                       # close to the rule, still outside


def test_no_known_gamma_source_behind():
    for v in _result("catalogue_fermi")["catalogues"].values():
        assert v["Willman_1"]["inside_the_circle"] == v["Carina_III"]["inside_the_circle"] == 0 and v["Willman_1"]["degrees"] > 0.8


def test_bursts():
    m, o, c, k = _load("t124t", "124_tour45_sursauts_v95.py"), _result("sursauts"), _result("sursauts_checks"), _result("controles")["bursts"]
    assert m.disc(0.0, 2.0) == pytest.approx(math.sqrt(2)) and m.disc(1.0, 0.01) == pytest.approx(3 / math.sqrt(5), rel=1e-3)
    assert c["table_error"] < 1e-3 and not c["accepted"]                                          # partial failure of the validation, stated in the note
    assert m.projected_radius(3e22, 1.5, 0.65) == pytest.approx(4.9e6, rel=0.01)
    assert m.optical_depth(1.0) == pytest.approx(0.056, abs=0.001) and m.optical_depth(1.0, 1e24) == pytest.approx(m.optical_depth(1.0, 1e20))
    e = o["events_300_bright"]
    assert e["10.0"]["3e+22"] < 1 < e["1.0"]["3e+22"] < 7 < e["0.1"]["3e+22"] and max(o["events_existing"]["1.0"].values()) < 3
    q = k["calibration_3e22"]
    assert q["0.0"] > 5 * q["0.05"] > 5 * q["0.1"]
    g = {a: b[:200] for a, b in m.bursts(400).items()}
    assert np.all(g["quality"] > 5)                                                               # every burst is bright enough to be seen


def test_note_and_odds():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert "ne tient pas" in t and "5 sur 7 pour moi, 2 sur 4 pour Gemini" in t and "Ma validation a échoué en partie" in t
    assert "particules 88,0 %, hybride 6,0 %, MOND 3,0 %, trous noirs du Big Bang 2,5 %, autre 0,5 %" in t
