"""Note V84, round 34: the shape of the leakage (DESI satellites) and the blue galaxies alone."""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V84_TOUR_34_BLEUES_SEULES.md")
PROTOCOL = "13c2236fd29c0b9f6b1dba129dbbee741cfd38aeb46e568d9805c1f1c7d40c50"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour34_{name}_v84.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _text():
    with open(NOTE, encoding="utf-8") as fh:
        return fh.read()


def fr(v, n=2):
    return f"{v:.{n}f}".replace(".", ",").replace("-", "−")


def sg(v, n=2):
    return ("+" if v >= 0 else "−") + fr(abs(v), n)


@pytest.fixture(scope="module")
def m():
    s = importlib.util.spec_from_file_location("bl91t", os.path.join(BASE, "scripts", "91_tour34_bleues_v84.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["bl91t"] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    t = _text()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_part_a_recomputed(m):
    a, o = m.part_a(), _result("bleues")["part_a"]
    assert a["form"] == o["form"] == "additive"
    for g in ("kids_range", "all_bins"):
        for k, v in o[g].items():
            assert a[g][k]["k"] == pytest.approx(v["k"], abs=1e-4) and a[g][k]["err"] == pytest.approx(v["err"], rel=1e-3), k
            if k != "central":
                assert v["k"] < 0.3, k                                                                       # every definition says additive


def test_part_b_recomputed(m):
    """chi2 of the published best fit and with every setting at its predicted value, for LCDM ; importance and nested sampling agree."""
    o = _result("bleues")
    f, r = m.make_blue("LCDM", "official", "additive"), o["fits"]["is|LCDM|official|additive"]
    assert len(f.d["y"]) == 9
    assert float(f.chi2(np.array([r["u_mode"]]))[0][0]) == pytest.approx(r["chi2"], rel=1e-5)
    assert float(f.chi2(np.zeros((1, len(f.p))))[0][0]) / 9 == pytest.approx(o["blue"]["chi2_fixed_per_n"]["official"]["LCDM"], rel=1e-5)
    for n in m.NAMES:
        for l in ("official", "no_gas"):
            assert o["fits"][f"nested|{n}|{l}|additive"]["lnZ"] == pytest.approx(o["fits"][f"is|{n}|{l}|additive"]["lnZ"], abs=0.6), (n, l)
    assert m.state(o["blue"]["official_nested"]) == o["blue"]["official_state"] == "undecided" and o["verdict"]["case"] == "2b"
    c = _result("controles")
    assert c["table_against_direct_max"] < 0.03


def test_note():
    o, h = _result("bleues"), _result("controles_apres_coup")
    t = _text()
    t = t[t.index("## 2. Résultats"):]
    z = o["blue"]["official_nested"]
    assert f"**{sg(z['d_VL'], 1)}** | **{sg(z['d_ML'], 1)}** | **{sg(z['d_VM'], 1)}**" in t
    for l, lab in (("other_form", "Fuite proportionnelle"), ("no_leak", "Aucune fuite"), ("discs", "Disques au lieu de bleues")):
        q = o["blue"][l]
        assert f"| {lab} | {sg(q['d_VL'], 1)} | {sg(q['d_ML'], 1)} | {sg(q['d_VM'], 1)} |" in t, l
    d = h["draws"]
    assert d["LCDM"]["n_above_observed"] == 0 and d["LCDM"]["max"] < z["d_VL"] < d["VCG"]["mean"]
    assert h["concentration_prior"]["0.4"]["d_VL"] < 0 < h["concentration_prior"]["0.15"]["d_VL"]                  # the lead depends on the prior on the concentration
    assert "MICE" in t and "pas propre à la VCG" in t
