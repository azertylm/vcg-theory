"""Note V78, round 28: two neighbouring spirals against the sum of two single ones."""
import hashlib
import importlib.util
import json
import math
import os
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V78_TOUR_28_PAIRES_DE_GALAXIES.md")
PROTOCOL = "e76adbd3ad8ffd1aa9d6496eb3c029cbf4936a21ffa12d76684b2469a67e982b"


def _result(name):
    with open(os.path.join(BASE, "results", f"{name}_v78.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _text():
    with open(NOTE, encoding="utf-8") as fh:
        return fh.read()


@pytest.fixture(scope="module")
def m():
    s = importlib.util.spec_from_file_location("pa78t", os.path.join(BASE, "scripts", "78_tour28_paires_v78.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["pa78t"] = x
    s.loader.exec_module(x)
    return x


def fr(v, n=2):
    return f"{v:.{n}f}".replace(".", ",")


def test_protocol_is_frozen():
    t = _text()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_checks(m):
    a, b = m.checks(), _result("tour28_controles")
    for k in ("isothermal_off_centre_over_formula", "newton_pair_over_sum", "coincident_masses_over_single_MOND", "coincident_masses_over_single_VCG", "convergence_phantom"):
        assert a[k] == pytest.approx([1] * len(a[k]), abs=2e-3) and a[k] == pytest.approx(b[k]), k
    assert a["deep_limit_pair_over_sum_times_sqrt2"] == pytest.approx(1, abs=2e-3) and a["dust_conserved_at_5_mpc"] == pytest.approx(1, abs=1e-6)
    assert a["false_pairs_quadrature_over_monte_carlo"] == pytest.approx([1, 1], abs=0.01) and a["merged_bubble_kpc"] == pytest.approx(308.7, abs=0.5)


def test_ratios_and_note(m):
    d, k = _result("tour28_paires"), _result("tour28_controles_apres_coup")
    q, r = d["q"]["200"], np.array([200.0, 300.0, 600.0])
    for n in ("MOND", "LCDM", "VCG"):
        assert m.q_curve(n, 200.0, 0.01, r) == pytest.approx([q[n]["at"][str(int(x))] for x in r], rel=6e-3), n                # tables are read between grid points
    t = _text()
    t = t[t.index("## 2. Résultats"):]
    for n, label in (("MOND", "MOND"), ("LCDM", "ΛCDM, halo commun"), ("VCG", "VCG, bulle commune de 309 kpc")):
        assert f"| {label} | " + " | ".join(fr(q[n]["at"][str(x)]) for x in (200, 300, 400, 600, 1000)) + " |" in t
    P = d["power"]
    for label, p in (("Avec Rubin", P["rubin"]), ("Avec Rubin, ΛCDM connu à 0,03 près", P["rubin_lcdm_0.03"]), ("\\* Rubin, échantillon réaliste", k["realistic_sample"]["100_300"]["power_rubin"])):
        assert f"| {label} | " + " | ".join(fr(p[x]["min"], 1) + "σ" for x in ("MOND_vs_LCDM", "VCG_vs_LCDM", "VCG_vs_MOND")) + " |" in t
    assert P["rubin_lcdm_0.03"]["MOND_vs_LCDM"]["min"] == pytest.approx(P["rubin"]["MOND_vs_LCDM"]["min"])                      # the external field is what hides MOND
    n = m.counts()
    assert n["now"] == pytest.approx(d["counts"]["now"]) and m.projection(300.0)["false"] == pytest.approx(d["false_pairs"]["300"]["false"])
    x = m.Test({"LCDM": {"q": [np.ones(len(m.S.RT))], "single": np.ones(len(m.S.RT))}, "MOND": {"q": [np.full(len(m.S.RT), 0.75)] * len(m.LEG), "single": np.ones(len(m.S.RT))}}, 1e12, 0.0, lcdm=(1.0, 0.0))
    w = 0.03 * np.sqrt(1 / np.linalg.inv(x.c).sum())
    assert x.z("MOND", "LCDM") == pytest.approx(0.25 / 0.75 / w, rel=0.02)                                                      # closed form without statistical errors


def test_one_galaxy_twice_as_heavy():
    """Post-hoc: this ratio does not depend on the external field, unlike Q."""
    k = _result("tour28_controles_apres_coup")
    a, q = k["against_one_galaxy_twice_as_heavy"], k["mond_q_by_external_field"]
    v = [x["300"] for x in a["MOND_by_external_field"].values()]
    assert max(v) - min(v) < 0.02 < 0.2 < q["0.1"]["300"] - q["0.001"]["300"] and a["LCDM"]["300"] < 0.7
    assert k["vcg_back_to_0.95_kpc"] == pytest.approx(767, abs=1) and math.isclose(sum(k["realistic_sample"]["100_300"]["weights"]), 1)
