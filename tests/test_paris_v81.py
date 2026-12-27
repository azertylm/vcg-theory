"""Note V81, round 31: how lensing grows with baryonic mass, on KiDS and (blind) on DESI."""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V81_TOUR_31_PENTE_DU_LENTILLAGE.md")
PROTOCOL = "f519fc9237a92ac059a3ad902801b59997bb5845f90c86d0ea53e34690bceb47"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour31_{name}_v81.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _text():
    with open(NOTE, encoding="utf-8") as fh:
        return fh.read()


def fr(v, n=2):
    return f"{v:.{n}f}".replace(".", ",").replace("-", "−")


def sg(v, n=1):
    return ("+" if v >= 0 else "−") + fr(abs(v), n)


@pytest.fixture(scope="module")
def m():
    s = importlib.util.spec_from_file_location("pe85t", os.path.join(BASE, "scripts", "85_tour31_pente_v81.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["pe85t"] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    t = _text()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_theory_and_synthetic_data(m):
    c, t = _result("controles"), m.theory()
    for n in ("MOND", "LCDM"):
        assert t[n]["slope"] == pytest.approx(c["theory"][n]["slope"], abs=1e-4) and t[n]["bend"] == pytest.approx(c["theory"][n]["bend"], abs=1e-4)
    assert 0.49 < t["MOND"]["slope"] < 0.53 < t["LCDM"]["slope"]
    for k, v in c["recovery"].items():
        assert max(v, key=v.get) == k.split("_")[1], k                                               # the true model wins on synthetic data
    assert np.abs(c["marginalisation_error"]).max() < 1e-9


@pytest.mark.parametrize("lab", ["kids", "desi"])
def test_fits_recomputed(m, lab):
    """chi2 of every published best fit, from the data files; importance and nested sampling agree; the case follows from ln Z."""
    r, d = _result(lab), {"kids": m.kids, "desi": m.desi}[lab](*m.R["range_kpc"])
    o = r["official"]
    for n, f in o["fits"].items():
        assert float(m.Fit(n, d).chi2(np.array([f["u_mode"]]))[0][0]) == pytest.approx(f["chi2"], rel=1e-6), n
        assert f["ess"] > 1000 and r["nested"][n]["lnZ"] == pytest.approx(f["lnZ"], abs=0.6), n
    assert m.case(o) == o["case"] == {"kids": "5a", "desi": "2a"}[lab]
    a = m.slope_and_bend(m.amplitude(d))
    assert a["slope"] == pytest.approx(r["slope"]["slope"], rel=1e-3)


def test_note():
    k, d, h = _result("kids"), _result("desi"), _result("controles_apres_coup")
    t = _text()
    t = t[t.index("## 2. Résultats"):]
    top = {x: max(f["lnZ"] for f in x_["official"]["fits"].values()) for x, x_ in (("k", k), ("d", d))}
    for n, lab in (("MOND", "MOND"), ("VCG", "VCG"), ("LCDM", "ΛCDM")):
        assert f"| {lab} | {fr(top['k'] - k['official']['fits'][n]['lnZ'], 1)} | {fr(top['d'] - d['official']['fits'][n]['lnZ'], 1)} |" in t, n
    V = h["variants"]
    for lab, n in (("Mêmes masses que KiDS (cinq tranches)", "desi_same_masses_as_kids"), ("Sans les trois plus lourdes", "desi_without_three_heaviest"), ("Les trois plus lourdes seules", "desi_three_heaviest")):
        assert f"| {lab} | {sg(V[n]['LCDM_minus_MOND'])} |" in t, n
    assert abs(V["desi_same_masses_as_kids"]["LCDM_minus_MOND"]) < 2 < 5 < d["official"]["LCDM_minus_MOND"]            # the DESI verdict comes from the heaviest galaxies
    assert abs(V["kids_concentration_0.25"]["LCDM_minus_MOND"]) < 1 < 5 < -k["official"]["LCDM_minus_MOND"]            # the KiDS one from the prior on the concentration
    s = h["sum_of_both"]
    assert s["VCG_minus_LCDM"] == pytest.approx(-k["official"]["LCDM_minus_VCG"] - d["official"]["LCDM_minus_VCG"], abs=1e-9)
