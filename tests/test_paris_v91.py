"""Note V91, round 41: does the Hubble test of one dwarf galaxy exclude black holes born in the Big Bang?"""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V91_TOUR_41_LE_TEST_DE_HUBBLE.md")
PROTOCOL = "9bd58c9025ca4c87b82633fb63314d0da8bdfb93a2882cb5a151c414cca940cc"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour41_{name}_v91.json"), encoding="utf-8") as fh:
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


def test_capture():
    m, o, c = _load("t109t", "109_tour41_capture_v91.py"), _result("capture"), _result("capture_checks")
    q = c["phase_space_coefficient_over_pi2"]
    assert abs(q["measured"] - 8) < 3 * q["error"]                                                 # and not the 4 written in the protocol
    x = m.capture(0.8, 0.76, 1e19, 100.0, 4.9497, 1.28e10)
    assert x["N"] == pytest.approx(o["capture"]["0.8"]["N"], rel=1e-6)
    assert m.capture(0.8, 0.76, 1e19, 100.0, 4.9497, 1.28e10, stars_move=False)["N"] / x["N"] == pytest.approx(2**1.5)
    assert 1 < o["capture"]["0.8"]["ratio"] < 1.2 < 3 < o["capture"]["0.8"]["ratio_stars_at_rest"]
    assert min(c[k]["density_kept"] for k in ("cloud_slow", "cloud_free_fall")) > 0.95


def test_destruction_depends_on_the_regime():
    m, o = _load("t109u", "109_tour41_capture_v91.py"), _result("capture")
    assert m.bondi_years(146.0, 5.11e7, 1e20, 1.0) == pytest.approx(5.2e6, rel=0.02)              # published value for the Sun
    d = o["destruction"]["1e+19"]
    assert max(v["bondi"] for v in d.values()) < 1e9 < 1.28e10 < min(v["braked"] for v in d.values())
    assert o["smallest_destructive_mass_g"]["bondi"]["0.8"] == pytest.approx(2e17, rel=0.1)       # 1e-16 Msun in arXiv:2606.02726


def test_triangulum_and_halo():
    m, o, c = _load("t110t", "110_tour41_naines_v91.py"), _result("naines"), _result("naines_checks")
    rho, eta = m.merit(3.4, 16.0)
    assert rho == pytest.approx(161, rel=0.01) and eta == pytest.approx(0.95, rel=0.01)
    assert m.merit(0.13, 16.0, 562.0)[1] == 0 and m.merit(1.0, 16.0, 562.0)[1] > eta                # slower is stronger, until the galaxy is empty
    assert o["part_c"]["P1"]["bayes_factor_against_f1"] > 20 > o["part_c"]["P2"]["bayes_factor_against_f1"]
    assert c["eddington_plummer_worst_error"] < 1e-4 and c["cusp_slope_in_energy"]["measured"] == pytest.approx(-2.5, abs=1e-3)
    v = list(c["cusp_converges_for_large_halo"].values())
    assert max(v) / min(v) < 1.01 and v[-1] < o["part_c"]["halo"]["cusp_rs_1000"] < o["part_c"]["halo"]["published"]
    assert m.halo_merit(3.4, 16.0, 300, n=5000) == pytest.approx(o["part_c"]["halo"]["cusp_rs_300"], rel=0.05)


def test_slopes_and_verdict():
    o, c, k = _result("naines"), _result("naines_checks"), _result("controles")
    a, b = c["simulated_dwarfs"]
    assert a["best_f"] < 0.2 and b["best_f"] == pytest.approx(1.0, abs=0.2) and a["chi2_f1"] > 9 < b["chi2_f0"]
    assert o["part_d"]["eight"]["chi2_f1"] < 2.71 < o["part_d"]["ten"]["chi2_f1"]
    assert k["triangulum"]["cusp_rs_300"]["sigmas_at_f1_if_3.4_km_s"] < 3 < k["triangulum"]["published_chain"]["sigmas_at_f1_if_3.4_km_s"]
    d = _result("capture")["destruction"]["1e+19"]["0.8"]
    confirmed = d["braked"] < 6e9 and o["part_c"]["P2"]["bayes_factor_against_f1"] >= 20
    assert not confirmed and np.isfinite(d["bondi"])
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert "affaibli, pas renversé" in t and "6 sur 8" in t
