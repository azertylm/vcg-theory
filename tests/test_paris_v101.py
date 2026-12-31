"""Note V101, round 51: three-dimensional simulation of the khronon dust, Gemini's function, dust trapped before the wall."""
import hashlib
import importlib.util
import json
import math
import os
import shutil
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V101_TOUR_51_TROIS_DIMENSIONS.md")
PROTOCOL = "221f40171753abd23b4c44cdf40f35999b70f498c6b2e0061be4fa6d11935b1d"
BAND = "0.15-0.25"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour51_{name}_v101.json"), encoding="utf-8") as fh:
        return json.load(fh)


@pytest.fixture(scope="module")
def sim():
    s = importlib.util.spec_from_file_location("t147t", os.path.join(BASE, "scripts", "147_tour51_simulation_v101.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["t147t"] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_known_cases_passed():
    r = _result("controles")
    assert r["ok"] and all(r[k]["ok"] for k in ("zeldovich", "manufactured", "sphere", "two_fluids", "warm", "sheets"))


def test_growth_in_three_dimensions():
    r, f = _result("croissance"), _result("fine")
    for k in ("best_50", "form_1", "dbi_5.4", "gemini_51", "best_51"):
        assert r[k]["ok_growth"] and r[k]["cube"][BAND]["t"] > 0.90 and r[k]["cube"][BAND]["err"] < 0.005
    assert not r["log_best"]["ok_growth"] and all(abs(q["change"]) < 0.01 and q["256"][BAND]["t"] > 0.90 for q in f.values())


def test_gemini_function_passes_every_planned_test():
    r, d = _result("recherche"), _result("fond")["gemini_51"]
    g = r["gemini"]
    assert (r["n_grid"], r["n_static"], r["n_all"]) == (216, 168, 168)
    assert min(g["galaxies"].values()) >= 0.90 and max(g["far"].values()) <= 1.10 and d["ok_4"] and d["ok_5"] and d["ok_5b"]


def test_trapped_dust_contradicts_the_equilibrium():
    """Post hoc: what the box keeps around galaxies is far above the dust at rest."""
    b, x = _result("boite"), _result("calcul")
    for k in ("gemini_51", "best_51", "best_50"):
        assert 0.25 < b[k]["0.0"]["dust_over_cosmic"][1] < 0.65 and x[k]["dust_over_cosmic_at_rest"]["0.0"] < 0.01 and x[k]["share_median"] > 0.5


def test_function_numbers(sim):
    s = lambda n: float(sim.F.shape(sim.G.NEW, n))  # noqa: E731
    assert s(1) == pytest.approx(1.37e-7, rel=0.01) and s(7) - s(1) == pytest.approx(1.58e-6, rel=0.01) and s(27) == pytest.approx(1.75e-6, rel=0.01) and s(1e6) == pytest.approx(8.25e-6, rel=1e-6)


@pytest.mark.skipif(shutil.which("gcc") is None, reason="gcc is needed")
def test_solver_and_small_wave(sim):
    g, med = sim.Grid(16, 100.0), sim.medium(sim.BEST)
    k = 2 * np.pi / g.n
    q = sim.lattice(g.n) * k
    s0 = med.at(np.exp(1.0 + 0.8 * np.sin(q[:, 0]) * np.cos(q[:, 1]) + 0.5 * np.cos(q[:, 2])).reshape((g.n,) * 3))
    n0 = np.interp(s0, med.s, med.n)
    nin = n0 - sim.operator(g, s0, 0.7) / (1.5 * sim.M.H0**2 * sim.M.OD * 0.7**2)
    gr = g.gradient(s0)
    sc = math.sqrt(sum(float(np.mean(w**2)) for w in gr))
    s, nn = med.at(np.full(s0.shape, 0.7**-3)), nin.copy()
    sim.solve_s(med, g, s, nn, nin, 0.7, sim.Cosmo(), tol=1e-5, scale=sc)
    assert max(float(np.max(np.abs(u - w))) for u, w in zip(g.gradient(s), gr)) < 1e-3 * sc
    u = sim.wave(sim.Grid(32, 128.0), (1, 0, 0), 1e-3)
    g = sim.Grid(32, 128.0)
    o = sim.run(None, g, u, steps=60)[0.0]
    assert 2 * sim.mode(o, (1, 0, 0)) == pytest.approx(1e-3, rel=0.02)


def test_odds_are_left_unchanged_on_purpose():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    s = open(os.path.join(BASE, "docs", "NOTE_V44_PARIS_CHIFFRES.md"), encoding="utf-8").read()
    assert "**Je ne l'applique pas.**" in t and "| 89,5 % | 87,5 % |" in s
