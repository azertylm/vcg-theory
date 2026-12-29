"""Note V97, round 47: the one-field VCG (equation of Blanchet and Skordis 2024) against galaxies, clusters and the growth of structure."""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V97_TOUR_47_UN_SEUL_CHAMP.md")
PROTOCOL = "55edd38a68a695a2a9314cd82eeadf1e606de15ef87b153b06175fa04fbc2c57"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour47_{name}_v97.json"), encoding="utf-8") as fh:
        return json.load(fh)


@pytest.fixture(scope="module")
def m():
    s = importlib.util.spec_from_file_location("t129t", os.path.join(BASE, "scripts", "129_tour47_un_champ_v97.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["t129t"] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_known_cases(m):
    c = m.checks()
    assert c["ok"] and _result("controles")["ok"]


def test_growth_of_the_published_examples_and_of_the_window(m):
    r = _result("un_champ")
    for q in r["published_examples"]:
        t = m.transfer(m.DBI(q["inverse_mu_mpc"], q["lambda"] ** -0.5), [0.2])[0]
        assert t == pytest.approx(q["t"]["0.2"], rel=1e-4) and t < 0.3
    b = r["best"]
    assert m.transfer(m.DBI(b["inverse_mu_mpc"], b["s_max"]), [0.2])[0] == pytest.approx(b["t"]["0.2"], rel=1e-4)


def test_verdict_follows_the_frozen_rule():
    r = _result("un_champ")
    both = [q for q in r["grid"] if q["galaxies"]["share_ok"] >= 0.9 and q["t"]["0.2"] >= 0.9 and q["drift"] <= 0.02]
    assert len(r["grid"]) == 435 and len(both) == r["n_both"] == 3 and r["largest_full_set"] == 0
    assert r["verdict"] == "narrow" and r["odds"] == [88.0, 6.0, 3.0, 2.5, 0.5] and sum(r["odds"]) == 100


def test_the_window_closes_in_the_past():
    c = _result("controles_apres_coup")
    h = c["history"]["by_redshift"]
    assert h["0.0"]["n_window"] > 0 and all(h[z]["n_window"] == 0 for z in ("0.5", "1.0", "2.0"))
    assert all(q["share_held"]["1.0"] < 0.5 for q in c["window"])
    w = c["wells"]
    assert len(w["galaxies"]) == 175 and len(w["clusters"]) == 12 and min(w["clusters"]) > 7 * max(w["galaxies"])


def test_law_of_gravity(m):
    x = np.geomspace(1e-3, 1e3, 40)
    y = x * m.mu2d(x)
    assert np.allclose(m.nu(y) * y, x, rtol=1e-4)
