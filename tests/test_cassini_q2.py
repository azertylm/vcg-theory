"""Note V45 (scripts/27_cassini_q2_qumond_v45.py) : calibration du solveur QUMOND, convergence, verdict mécanique.

Aucun test gelé V41 n'est touché. Les sections 1 à 8 de la note sont gelées par empreinte (Commit 1, 49ee429).
"""
import hashlib
import importlib.util
import json
import os

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V45_CASSINI_Q2.md")
RES = os.path.join(BASE, "results", "cassini_q2_v45.json")
PREREG_SHA256 = "e3c8c1212f980079ced0ba32b08d0999f564ebdfaf5b9b5e67d08ff0bbadbb65"
PREREG_LEN = 10240


@pytest.fixture(scope="module")
def m():
    spec = importlib.util.spec_from_file_location("cassini_v45", os.path.join(BASE, "scripts", "27_cassini_q2_qumond_v45.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_preregistered_sections_frozen():
    text = open(NOTE, encoding="utf-8").read()
    head = text.split("\n## 9. Résultats et verdict")[0]
    assert len(head) == PREREG_LEN
    assert hashlib.sha256(head.encode("utf-8")).hexdigest() == PREREG_SHA256


def test_null_test_constant_nu(m):
    ref = m.q2_qumond(m.nm1_mls, 1.02e-10, 1.643)
    q0 = m.q2_qumond(m.const_nm1(0.4), 1.02e-10, 2.0)
    assert abs(q0) < 1e-4 * abs(ref)


def test_reproduces_park_2026_rar_qumond(m):
    q = m.q2_qumond(m.nm1_mls, 1.02e-10, 1.643)
    assert abs(q / 3.387e-26 - 1) < 0.02
    assert abs(m.q2_park(m.nm1_mls, 1.02e-10, 1.643) / q - 1) < 0.01          # formule indépendante


@pytest.mark.parametrize("name,aqual", [("mu1", 3.8e-26), ("mu2", 2.2e-26)])
def test_blanchet_novak_ratio_qumond_over_aqual(m, name, aqual):
    a0 = 1.2e-10
    e = m.e_newton(m.LAWS[name], 1.9e-10 / a0)
    q = m.q2_qumond(m.LAWS[name], a0, e)
    assert 0.5 <= q / aqual <= 1.1
    assert abs(m.q2_park(m.LAWS[name], a0, e) / q - 1) < 0.01


def test_quadrature_convergence_mu2d(m):
    e = m.e_newton(m.nm1_2d, m.G_EXT_GAIA / m.A0_FROZEN)
    q, conv_grid, conv_range = m.converged(m.nm1_2d, m.A0_FROZEN, e)
    assert conv_grid < 1e-2 and conv_range < 1e-2


def test_mu2d_helpers_match_frozen_module(m):
    xs = np.array([0.5, 1, 3, 10, 30])
    assert np.max(np.abs(m.delta_2d(xs) - (1 - m.audit.mu2d(xs)))) < 1e-14
    ys = np.array([1e-3, 0.1, 1, 10, 1e3, 1e5])
    assert np.max(np.abs((m.nm1_2d(ys) + 1) / m.audit.nu2d(ys) - 1)) < 1e-9


def test_results_and_mechanical_verdict():
    with open(RES, encoding="utf-8") as f:
        r = json.load(f)
    assert r["C"]["pass_all"]
    d = r["D"]
    ns = d["verdict_inputs"]["n_sigma_park2026"]
    rad = d["verdict_inputs"]["radial_compatible"]
    expected = "EXCLU" if min(ns) > 3 else ("COMPATIBLE" if max(ns) < 2 and rad else "TENSION")
    assert d["verdict_mecanique"] == expected
    assert all(p["conv_grid"] < 1e-2 and p["conv_range"] < 1e-2 for p in d["points"].values())
    text = open(NOTE, encoding="utf-8").read()
    assert d["verdict_mecanique"] in text.split("\n## 9. Résultats et verdict")[1]
