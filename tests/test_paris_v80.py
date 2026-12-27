"""Note V80, round 30: the k = 141 phase rule on 57 dwarf galaxies."""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V80_TOUR_30_REGLE_K141_NAINES.md")
PROTOCOL = "5c2f7c0941a7890662d359421022a298a400978b08012282aca01aa586c70f70"


def _result(name):
    with open(os.path.join(BASE, "results", f"{name}_v80.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _text():
    with open(NOTE, encoding="utf-8") as fh:
        return fh.read()


def fr(v, n=1):
    return f"{v:.{n}f}".replace(".", ",").replace("-", "−")


def sg(v):
    return ("+" if v >= 0 else "−") + fr(abs(v))


@pytest.fixture(scope="module")
def m():
    s = importlib.util.spec_from_file_location("ve83t", os.path.join(BASE, "scripts", "83_tour30_verdict_v80.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["ve83t"] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    t = _text()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_phases_recomputed(m):
    """Every phase again, without any dispersion."""
    F, A = m.F, _result("tour30_phases")
    O = F.objects()
    assert len(O) == 57 and not any("s" in o for o in O)
    for o in O:
        v = A["dwarfs"][f"{o['set']}/{o['key']}"]
        for n, a in F.VARIANTS.items():
            k = F.critical_k(o, **a)
            assert k == pytest.approx(v["k_critical"][n], rel=1e-6) and int(k <= 141.0) == v["phase"][n], (o["key"], n)
    c, d = F.checks(), _result("tour30_controles")
    assert c["round27_share_phi1_at_k141"] == pytest.approx(d["round27_share_phi1_at_k141"]) and c["round27_share_phi1_at_k141"]["cluster"] == 0 and c["round27_share_phi1_at_k141"]["sparc"] > 0.93
    assert F.ellipticals()["median_kpc"] == pytest.approx(A["ellipticals"]["median_kpc"])


def test_verdict_and_note(m):
    """The published verdict follows from the published evidences; the known totals of rounds 15 to 17 come back."""
    A, d, k = _result("tour30_phases"), _result("tour30_verdict"), _result("tour30_controles_apres_coup")
    with open(os.path.join(BASE, "results", "tour17_controles_v44.json"), encoding="utf-8") as fh:
        q = json.load(fh)
    with open(os.path.join(BASE, "results", "tour17_duel_v44.json"), encoding="utf-8") as fh:
        w = json.load(fh)
    z = d["all_phi0_minus_all_phi1"]
    assert z["m31"] == pytest.approx(q["model_A_m31"]["minus_phi1"], abs=0.01) and z["mw"] == pytest.approx(w["main"]["A_minus_B"], abs=1e-6)
    o = d["official"]
    assert o["d1"] - o["d0"] == pytest.approx(z["all"], abs=1e-9) and o["case"] == 4 and o["d0"] < 3 and o["share_phi1"] > 0.10
    assert k["d0_from_these_tables"] == pytest.approx(o["d0"], abs=0.1) and k["power"]["rule_true"]["chance_success"] > 0.6 and k["h0_67.4"]["phases_changed"] == []
    assert {v["name"] for v in d["dwarfs"].values() if v["phase"]} == set(sum(A["phi1"]["official"].values(), []))
    assert not any(x["d0"] >= 3 and x["jackknife_min"] >= 1.5 for x in d["scan_of_k"])
    t = _text()
    t = t[t.index("## 2. Résultats"):]
    for v in d["dwarfs"].values():
        if v["phase"]:
            assert f"| {v['name']} | {fr(v['sigma_obs'])} | {fr(v['sigma_phi0'])} | {fr(v['sigma_phi1'])} | {sg(v['phi1_minus_phi0'])} |" in t, v["name"]
    for n, c in (("Rayon 3D", "radius_3d"), ("Halos de Behroozi 2019", "behroozi"), ("Loi de McGaugh dans φ = 1", "phi1_with_mcgaugh_law")):
        assert f"| {n} | {d['controls'][c]['n_phi1']} | {sg(d['controls'][c]['d0'])} | 4 |" in t


def test_decision_table_has_no_gap(m):
    """One dwarf evidence table with free numbers: every outcome falls in exactly one of the four cases."""
    keys = [f"isolated/{i}" for i in range(20)]
    rng = np.random.default_rng(80)
    seen = set()
    for _ in range(400):
        s = rng.choice([0.05, 0.3, 1.0, 4.0])
        z0, z1 = dict(zip(keys, rng.normal(0, s, 20))), dict(zip(keys, rng.normal(0, s, 20)))
        best, share = rng.random() < 0.3, rng.choice([0.02, 0.5, 0.98])                                                      # drawn once per trial
        one = {k for k in keys if (z1[k] > z0[k] if best else rng.random() < share)}
        seen.add(m.judge(z0, z1, one, keys, rng.choice([40.0, 60.0]))["case"])
    assert seen == {1, 2, 3, 4}
