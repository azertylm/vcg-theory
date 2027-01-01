"""Note V102, round 52: does MOND form by itself around galaxies? Weak lensing of DES Y6 and KiDS-Legacy."""
import hashlib
import importlib.util
import json
import os
import shutil
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V102_TOUR_52_MOND_SE_FORME_T_IL.md")
PROTOCOL = "6b123783fb77fbeff0dd74d057552a76e5743ce6fd598c0aae7367b9f0d123c3"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour52_{name}_v102.json"), encoding="utf-8") as fh:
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


def test_known_cases_passed():
    r, w = _result("coquilles_controles"), _result("lentillage_controles")
    assert r["ok"] and all(r[k]["ok"] for k in ("top_hat", "free", "field", "equilibrium", "calibrate"))
    assert w["ok"] and abs(w["kids"]["chi2"] - 127.8) < 1 and abs(w["kids"]["S8"] - 0.815) < 0.01 and abs(w["des"]["S8"] - 0.803) < 0.015


def test_box_holds_almost_no_bare_dust():
    """The comparison of round 51 mixed two quantities: the total dust and the bare dust."""
    q = _result("boite")["gemini_51"]["0.0"]
    assert 0.3 < q["total"][1] < 0.5 and q["bare"][1] < 0.05 and q["mond"][1] > 3


def test_mond_does_not_form():
    s = _result("coquilles")["summary"]
    g, c = s["gemini_51"], s["cold"]
    assert g["n"] == c["n"] == 175 and g["verdict"] == "fails" and g["newton"] < g["median"] < -0.25
    assert abs(g["obs_over_mond"][0]) < 0.05 < 0.2 < g["obs_over_dyn"][0]


def test_friction_brings_mond_back():
    """Post hoc: dust that loses its motion within a few billion years ends on the law of MOND."""
    s = _result("coquilles_variantes")["summary"]
    assert s["friction_3.0_gyr"]["verdict"] == "forms" and s["reference"]["median"] < -0.25
    assert all(s[k]["verdict"] == "fails" for k in ("galaxy_in_place_at_z2", "double")) and s["free_gas"]["verdict"] == "open"


@pytest.mark.skipif(shutil.which("gcc") is None, reason="gcc missing")
def test_shell_code():
    """Two of the known cases, live: the field against a chosen profile, and the turnaround of a uniform sphere."""
    t = _module("t150t", "150_tour52_coquilles_v102.py")
    assert t.check_field()["ok"] and t.check_top_hat()["ok"]


def test_phantom_mass_is_the_dust_of_equilibrium():
    """At rest, the conserved dust around a galaxy is the mass that MOND adds, not zero."""
    m = _module("t129t", "129_tour47_un_champ_v97.py")
    gn = m.G * 1e10 / 0.2**2
    g = float(m.nu(gn / m.A0)) * gn
    u = g / m.A0
    assert np.isclose(g * (1 - float(m.mu2d(u))), g - gn, rtol=1e-3) and 40 < g / gn - 1 < 55


def test_weak_lensing_rejects_the_function():
    f, late = _result("lentillage"), _result("lentillage_apres_coup")
    assert f["official"]["verdict"] == "fail" and f["official"]["delta"] > 100 and f["fits"]["des_wide"]["delta"]["gemini_51"] < 4
    assert late["cut_0.3"]["delta"] > 9


def test_the_note_gives_these_numbers():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    fr = lambda x, d=0: f"{x:.{d}f}".replace(".", ",")  # noqa: E731
    s, f = _result("coquilles")["summary"], _result("lentillage")
    for q in (fr(100 * 10 ** s["gemini_51"]["median"]) + " %", fr(100 * 10 ** s["cold"]["median"]) + " %", fr(f["official"]["delta"])):
        assert q in t
