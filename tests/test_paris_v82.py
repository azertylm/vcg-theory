"""Note V82, round 32: DESI lensing with the hot gas measured by eROSITA."""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V82_TOUR_32_GAZ_CHAUD_DES_GROUPES.md")
PROTOCOL = "87610b734160922b26f62a700c7c06b9f6d5ed3434b16f5b99640ea385c36daf"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour32_{name}_v82.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _text():
    with open(NOTE, encoding="utf-8") as fh:
        return fh.read()


def fr(v, n=1):
    return f"{v:.{n}f}".replace(".", ",").replace("-", "−")


@pytest.fixture(scope="module")
def m():
    s = importlib.util.spec_from_file_location("ga87t", os.path.join(BASE, "scripts", "87_tour32_gaz_chaud_v82.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["ga87t"] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    t = _text()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_gas(m):
    """The published fractions are recovered inside Rvir, and the gas is spread out."""
    g, z = m.Gas(), m.Z
    for ms, mv, f, red in zip(z["mstar"], z["mvir"], z["baryon_fraction"], z["z"]):
        rv = m.rvir(mv, red)
        assert (float(g.mass(np.array([rv]), np.log10(ms))[0]) + ms) / mv == pytest.approx(f, rel=1e-3)
        assert 250 < rv < 600
    assert float(g.mass(np.array([500.0]), 9.9)[0]) == 0
    a, o = m.gas_numbers()["official"], _result("gaz_chaud")["gas"]["official"]
    for x, y in zip(a, o):
        assert x["gas_within_500"] == pytest.approx(y["gas_within_500"], rel=1e-6) and x["share_150_over_500"] < 0.14
    c = _result("controles")
    assert c["no_gas_against_round31_max"] < 0.01 and c["table_against_direct_max"] < 0.01
    assert max(c["power"]["MOND_true"]["d_LM"]) < 0 < min(c["power"]["LCDM_true"]["d_LM"])


def test_fit_recomputed(m):
    """chi2 of the published best fits on the heavy bins, from the data; importance and nested sampling agree."""
    o = _result("gaz_chaud")
    d = m.data("heavy")
    for n in ("LCDM", "MOND"):
        f = o["fits"]["heavy"][n]
        assert float(m.Fit(n, d).chi2(np.array([f["u_mode"]]))[0][0]) == pytest.approx(f["chi2"], rel=1e-5), n
    for n in m.NAMES:
        assert o["nested"][n]["lnZ"] == pytest.approx(o["fits"]["official"][n]["lnZ"], abs=0.6), n
    v = m.verdict(o)
    assert v["case"] == o["verdict"]["case"] == "3a" and not v["failure"]


def test_note():
    o, h = _result("gaz_chaud"), _result("controles_apres_coup")
    t = _text()
    t = t[t.index("## 2. Résultats"):]
    for lab, k in (("Sans gaz chaud", "none"), ("Gaz arrêté à 500 kpc (borne basse)", "low"), ("Gaz prolongé à 2 Mpc (borne haute)", "high"), ("Tout le gaz au centre", "point"), ("Autre mesure du gaz (Popesso)", "popesso")):
        assert f"| {lab} | {fr(o[k]['d_LM'])} |" in t, k
    assert f"**{fr(o['official']['d_LM'])}**" in t
    assert min(o["verdict"]["d_LM_by_gas"].values()) > 5 and o["none"]["d_LM"] > o["official"]["d_LM"] + 5             # the gas helps, never enough
    q = h["kids"]
    assert f"| MOND | 0,0 | {fr(q['d_VM'])} |" in t and f"| ΛCDM | 5,6 | {fr(-q['d_LV'])} |" in t
    assert h["gas_fixed"]["MOND"]["chi2_per_n"] > 1.5 > o["official"]["chi2_per_n"]["MOND"]                             # why the chi2 threshold was a poor judge
