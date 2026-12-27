"""Note V79, round 29: a pair of spirals against one spiral twice as heavy, and the three-stack test."""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V79_TOUR_29_PAIRE_OU_GALAXIE_DOUBLE.md")
PROTOCOL = "226526d649ff9639556a638b8dbcc0e878f9be2fdbe8b0871f841bd133df60f5"


def _result(name):
    with open(os.path.join(BASE, "results", f"{name}_v79.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _text():
    with open(NOTE, encoding="utf-8") as fh:
        return fh.read()


def fr(v, n=2):
    return f"{v:.{n}f}".replace(".", ",")


@pytest.fixture(scope="module")
def m():
    s = importlib.util.spec_from_file_location("tr80t", os.path.join(BASE, "scripts", "80_tour29_paire_ou_double_v79.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["tr80t"] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    t = _text()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_checks(m):
    a, b = m.checks(), _result("tour29_controles")
    assert all(x == pytest.approx([1] * 4, abs=2e-3) for x in a["ratio_over_script_79"].values())
    assert a["covariance_monte_carlo_eigenvalues"] == pytest.approx([1, 1], abs=0.05) and max(a["same_model_gives_zero"].values()) < 1e-6
    assert max(a["table_interpolation_heavy_over_exact"].values()) < 0.01 and a["line"]["slope"] == pytest.approx(b["line"]["slope"], rel=1e-6)


def test_numbers_and_note(m):
    d, k = _result("tour29_paire_ou_double"), _result("tour29_controles_apres_coup")
    L = m.lenses()
    for x in ("single", "heavy"):
        assert L[x]["now"] == pytest.approx(d["lenses"][x]["now"], rel=1e-9)
    t = _text()
    t = t[t.index("## 2. Résultats"):]
    r, rel = d["ratios"], d["relations"]
    rows = (("MOND", r["MOND"]["true"]), ("VCG", r["VCG"]["true"]), ("ΛCDM, table de Mandelbaum (officiel)", r["LCDM"]["true"]), ("ΛCDM, droite sur les cinq points", rel["line"]["ratios"]["true"]), ("ΛCDM, Moster 2013 (tous types)", rel["moster"]["ratios"]["true"]))
    for n, v in rows:
        assert f"| {n} | " + " | ".join(fr(v[x]) for x in ("200", "300", "400", "500", "700")) + " |" in t, n
    P = d["power"]
    for n, p in (("P / D, Rubin", P["rubin"]["PD"]), ("P / D, Rubin, relation en droite", P["rubin_line"]["PD"]), ("**Trois piles, Rubin**", P["rubin"]["both"]), ("Trois piles, Rubin, masses étalées de 0,2 dex (prévu)", P["rubin_realistic"]["both"]),
                 ("\\* Trois piles, Rubin, masses étalées de 0,13 dex", k["mixed_0.13"]["rubin"]["both"])):
        q = p["MOND_vs_LCDM"]
        assert f"| {n} | {fr(q['LCDM_true'], 1)}σ | {fr(q['MOND_true'], 1)}σ |" in t, n
    for c in ("now", "rubin", "infinite", "rubin_line", "rubin_moster"):                                                  # two ratios together never do worse than one
        for s in ("LCDM_true", "MOND_true"):
            a = [P[c][u]["MOND_vs_LCDM"][s] for u in ("PD", "PS", "both")]
            assert a[2] >= max(a[:2]) - 0.02, (c, s)
    assert rel["line"]["ratios"]["true"]["300"] - rel["moster"]["ratios"]["true"]["300"] > 0.4                             # the LCDM prediction hangs on the halo relation
    one, two = P["rubin_mass_0.0"]["PD"]["MOND_vs_LCDM"]["LCDM_true"], P["rubin_mass_0.12"]["PD"]["MOND_vs_LCDM"]["LCDM_true"]
    assert one > P["rubin"]["PD"]["MOND_vs_LCDM"]["LCDM_true"] > two


def test_significance_recomputed(m):
    """P / D for MOND against LCDM with Rubin, from freshly built stacks."""
    d = _result("tour29_paire_ou_double")
    ex = lambda n, le, s=0.0: np.array([[m.heavy(n, le, 0.0, x, s, "table")] for x in m.DG])  # noqa: E731
    T = {}
    for n in ("LCDM", "MOND"):
        g = m.LEG if n == "MOND" else m.LEG[m.IE:m.IE + 1]
        q = [m._pair_job((n, float(x), 0.0, 200.0, "table"))[1] for x in g]
        T[n] = {"P": np.array([a[0] for a in q]), "S": np.array([a[1] for a in q]), "common": np.array([a[2] for a in q]), "D": np.array([ex(n, float(x)) for x in g])}
    n = {"pairs": d["lenses"]["pairs"], "single": d["lenses"]["single"]["now"], "heavy": d["lenses"]["heavy"]["now"]}
    z = m.Stacks(T, n, d["false_pairs"], "PD", gain=m.T.source_gain() * m.P28["power"]["pairs_gain_rubin"]).z("LCDM", "MOND")
    assert z == pytest.approx(d["power"]["rubin"]["PD"]["MOND_vs_LCDM"]["LCDM_true"], abs=0.01)
