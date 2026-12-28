"""Note V83, round 33: why KiDS haloes look so little concentrated (leaky isolation, expelled gas, environment)."""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V83_TOUR_33_CONCENTRATION_DE_KIDS.md")
PROTOCOL = "320d83baaec43848c11b77db9cf793cfe5d7ed9af3ce8a78e902f6ccea39355b"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour33_{name}_v83.json"), encoding="utf-8") as fh:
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
    s = importlib.util.spec_from_file_location("co89t", os.path.join(BASE, "scripts", "89_tour33_concentration_v83.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["co89t"] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    t = _text()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_leakage_recomputed(m):
    c = _result("controles")
    for k in ("mult", "add"):
        a = m.leakage(k)
        assert a["mean"] == pytest.approx(c["leak"][k]["mean"], rel=1e-2, abs=1e-3) and a["chi2"] == pytest.approx(c["leak"][k]["chi2"], rel=1e-3)
        assert a["chi2_no_leak"] > a["chi2"] + 15
    assert c["unit_of_desi"]["ratio"] == pytest.approx(1.0, abs=2 * c["unit_of_desi"]["err"])                      # h Msun/pc^2 ; 0.7 is excluded
    assert abs(c["unit_of_desi"]["ratio"] - 0.7) > 5 * c["unit_of_desi"]["err"]
    assert abs(c["recovery"][0]) < 0.05
    n = c["apparent_concentration_of_a_normal_halo"]
    assert n["average|narrow"][0] == pytest.approx(0, abs=0.02) and n["isolated+leak|narrow"][0] < -0.1


def test_fit_recomputed(m):
    """chi2 of the official best fit, and with every setting at its predicted value."""
    c, o = _result("controles"), _result("concentration")
    aux = {k: c[k] for k in ("leak", "env")}
    f = m.build("LCDM", "all", None, aux)
    r = o["fits"]["is|LCDM|all|None"]
    assert float(f.chi2(np.array([r["u_mode"]]))[0][0]) == pytest.approx(r["chi2"], rel=1e-5)
    assert float(f.chi2(np.zeros((1, len(f.p))))[0][0]) / len(f.d["y"]) == pytest.approx(o["chi2_fixed_per_n"]["LCDM"], rel=1e-5)
    for n in m.NAMES:
        assert o["fits"][f"nested|{n}|all|None"]["lnZ"] == pytest.approx(o["fits"][f"is|{n}|all|None"]["lnZ"], abs=0.6), n
    assert m.verdict(o) == o["verdict"] == {"case": "1", "mine": "resolved"}


def test_note():
    o, h = _result("concentration"), _result("controles_apres_coup")
    t = _text()
    t = t[t.index("## 2. Résultats"):]
    for k, lab in (("raw", "Sans correction"), ("leak", "1. Fuite de l'isolement seule"), ("gas", "2. Gaz expulsé seul"), ("env", "3. Voisinage seul")):
        a, b = o["concentration"][k]["narrow"], o["concentration"][k]["wide"]
        assert f"| {lab} | {sg(a[0])} ± {fr(a[1])} | {sg(b[0])} ± {fr(b[1])} |" in t, k
    x = h["anomaly"]
    assert not x["mult"]["narrow"]["is_anomaly"] and x["additive"]["narrow"]["is_anomaly"] and x["scaled"]["narrow"]["is_anomaly"]          # the verdict depends on the form of the leak
    for k in ("mult", "additive", "scaled"):
        assert h["duel"][k]["d_LM"] > 0 and abs(h["duel"][k]["d_LV"]) < 1, k                                                              # MOND and the VCG lose their lead in every form
    assert "fragile" in t and "pas mesurable" in t
