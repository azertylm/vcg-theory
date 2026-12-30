"""Note V99, round 49: staircases with real structures, the Solar System filter, newer masses, and the correction of round 47."""
import hashlib
import importlib.util
import json
import os
import shutil
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V99_TOUR_49_ESCALIER_REEL_ET_FILTRE.md")
COMPLEMENT = "11947fa55e1b5af46efd0b0d19f7fa6ded4c1fbb32e77b6e59c109d44b5a7288"
PROTOCOL = "d52eb09c1035cd2fa6d2e9171cc046145c8e27d2f9b47324241b4576c3a469e0"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour49_{name}_v99.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


@pytest.fixture(scope="module")
def smooth():
    return _load("t138t", "138_tour49_exemples_publies_v99.py")


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_staircases_are_ruled_out():
    r = _result("nappes")
    assert len(r["rows"]) == 14 and r["n_growth"] == 0 and r["verdict"] == "out" and max(q["t"] for q in r["rows"]) < 0.90
    assert r["odds"] == [89.5, 4.5, 3.0, 2.5, 0.5] and sum(r["odds"]) == 100
    assert _result("nappes_controles")["ok"] and all(q["bad_steps"] == 0 for q in r["rows"])


@pytest.mark.skipif(shutil.which("gcc") is None, reason="gcc is needed")
def test_solver_recovers_a_known_field(smooth):
    s = smooth.S
    n, dx, a = 256, 200.0 / 256, 0.6
    med = s.Medium(2.0, 3e-5, 0.03, 2.0)
    x = (np.arange(n) + 0.5) * dx
    nn = np.exp(1.2 + 0.9 * np.sin(2 * np.pi * x / 200))
    f = med.at(nn)[0]
    f = np.real(np.fft.ifft(np.fft.fft(f) * np.exp(-0.5 * (np.fft.fftfreq(n, dx) * 2 * np.pi * 6) ** 2)))
    nn, g = np.interp(f, med.s, med.n), (np.roll(f, -1) - f) / dx
    q = np.sign(g) * s.flux(np.abs(g) / (a * s.M.A0))[0] * a * s.M.A0
    ni = nn - (q - np.roll(q, 1)) / dx / (1.5 * s.M.H0**2 * s.M.OD * a**2)
    got = s.solve_s(med, np.zeros(n), ni, a, dx, float(np.sqrt(np.mean(g**2))), tol=1e-8)[1]
    assert np.max(np.abs(got - g)) < 1e-3 * np.sqrt(np.mean(g**2))


def test_sphere_and_tiny_waves(smooth):
    assert smooth.C.check_sphere()["ok"]
    a = smooth.CASES["round47_best"]
    k = 2 * np.pi / 200 * 6
    c, z = (smooth.S.run(m, single=(k, 1e-4), box=200.0, n=256, steps=600) for m in (smooth.Smooth(a), None))
    i = int(np.argmax(z["pk"]))
    assert np.sqrt(c["pk"][i] / z["pk"][i]) == pytest.approx(smooth.since_start(a, [k])[0], rel=0.01)


def test_filter_conditions():
    f = _load("t135t", "135_tour49_filtre_v99.py")
    r = _result("filtre")
    c = f.convexity()
    assert c["hb"]["convex"] and not c["mu2d"]["convex"] and c["mu2d"]["first_bad_x"] == pytest.approx(2 + 3**0.5, rel=1e-3)
    assert f.quadrupole(40 * f.PC) == pytest.approx(r["q2"]["aux_hb"], rel=1e-3) and r["margin"] > 1e3
    assert np.max(np.abs(f.disc_check() - 1)) < 1e-4
    assert r["conditions"] == {"convex": True, "cassini": True, "growth": True, "sparc": False} and not r["available"]
    w = _result("controles_apres_coup")["filter"]
    assert f.sparc(0.95 * w["max_length_pc"])["max"] < 0.01 < f.sparc(1.05 * w["max_length_pc"])["max"]
    assert w["min_length_pc"] < 1 < w["max_length_pc"] and w["worst_in_sigma"] < 0.5


def test_newer_masses_do_not_change_the_verdict():
    m = _load("t136t", "136_tour49_masses_v99.py")
    s, rows = m.apply()
    assert (s["right"], s["n"], s["verdict"]) == (18, 25, "failure") and not _result("masses")["verdict_changed"]
    assert rows["NGC 720"]["ratio"] > 1.5 and all(q["verdict"] == "failure" for q in _result("masses")["controls"].values())


def test_round_47_window_without_linearising():
    r = _result("dbi")
    ok = [q for q in r["rows"] if q["t_sheets"] >= 0.9]
    tidy = [q for q in ok if max(q["far"].values()) <= 1.10]
    assert r["n_window_equation_4_31"] == 3 and len(ok) == r["n_window_sheets"] == 11 and len(tidy) == r["n_tidy_since"]["0.0"] == 7
    assert r["n_tidy_since"]["0.5"] == 2 and r["n_tidy_since"]["1.0"] == 0 and max(q["galaxies"]["1.0"] for q in tidy) < 0.90
    assert all(abs(q["tiny_wave"] / q["equation_4_31"] - 1) < 0.01 and abs(q["cells_4096"] / q["cells_2048"] - 1) < 0.01 for q in r["verify"])


def test_microwave_background_complement():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 3. Complément"):t.index("## 4. Complément")].strip().encode()).hexdigest() == COMPLEMENT
    d = _result("cmb")
    m = d["models"]
    assert m["223 kpc, lambda 30"]["delta_chi2"] > 1000 and m["22.3 Mpc, lambda 1"]["without_low_l"]["delta_chi2"] > 1000
    assert all(abs(m[k]["delta_chi2"]) < 4 for k in ("16.9 Mpc, lambda 3.2e9", "5.4 Mpc, lambda 3.2e10"))
    assert min(q["lambda"] for q in d["scan"] if q["delta_chi2"] < 4) == 1e9
    assert all(q["delta_chi2"] > 25 for q in d["scan"] if q["lambda"] <= 1e7)
