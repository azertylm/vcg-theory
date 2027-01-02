"""Note V109, round 59: is dark energy really constant? Who will settle it, and under which condition."""
import hashlib
import json
import os

import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V109_TOUR_59_L_ENERGIE_NOIRE_EST_ELLE_CONSTANTE.md")
PROTOCOL = "e8999d6d8b27617ec4a0dd54f63dfbb8388791851ed5b82fc8e02d74a61cbd41"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour59_{name}_v109.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _round():
    with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
        return yaml.safe_load(fh)["round59"]


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_known_cases():
    r, p = _result("controles"), _round()["published"]
    assert abs(r["desi_dr2_cmb"]["gain"] - p["desi_cmb_gain"]) < 0.5
    w = r["with_dovekie"]["w0wa"]
    assert abs(w[0] - p["dovekie_w0wa"][0]) < 0.06 and abs(w[1] - p["dovekie_w0wa"][2]) < 0.3


def test_the_frozen_rule_does_not_decide():
    r, s = _result("marche"), _round()["step"]
    assert r["n"] == 1659 and r["near"] == 186 and s["small"] <= abs(r["step_mmag"]) < s["large"]
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert "**Verdict de la règle gelée : « pas tranché »**" in t and "la VCG met l'énergie noire à la main" in t


def test_predictions():
    r, s, t = _result("marche"), _round()["step"], _result("tableau")["systematics_stay"]
    b1 = s["expected"][0] <= abs(r["step_mmag"]) <= s["expected"][1]
    b2 = r["step_mmag"] < 0
    b3 = r["gain"]["share_explained"] >= 0.5
    c1 = all(w["30"]["free"]["five_sigma"] < 0.5 for w in t.values())
    g1 = sum(w["10"]["5"]["five_sigma"] >= 0.5 for w in t.values()) >= 2
    assert [b1, b2, b3, c1, g1] == [False, True, True, False, True]


def test_2027_will_probably_not_be_enough():
    a, k = _result("pari")["per_tracer"], _result("sachant")
    assert all(u["five_sigma"] == 0 for u in a.values())
    for name in _round()["published"]["with_supernovae_sigmas"]:
        assert k[name]["varying"]["five_sigma_full"] <= 0.02 and k[name]["constant"]["five_sigma_full"] <= 0.02
        m = _result("marche")["gain"]
        assert name not in ("DES-Dovekie", "DESY5") or abs(k[name]["today"]["gain"] - m["DES-Dovekie" if name == "DES-Dovekie" else "DES-SN5YR"]) < 0.01


def test_the_review_of_the_second_agent():
    r, m = _result("relecture"), _result("marche")
    e = r["announced_common_error_mmag"]
    assert abs(e["step"] - m["step_mmag"]) < 1e-3 and abs(m["step_mmag"]) < 0.5 * e["on_the_step"] and e["end_to_end"] < e["on_end_to_end"]
    s = r["share_of_the_drop"]
    assert 0.4 < s["same_supernovae_all_new_distances"] < s["reverse_path"] < s["step"] < 0.8
    f = r["false_alarm_common_errors_stay"]
    assert all(f[f"{c}_30x"]["sigmas"] < 3 for c in ("DES-Dovekie", "DES-SN5YR"))


def test_the_slope_sits_inside_des():
    w = _result("sachant")["where_the_slope_sits_mmag"]
    (a, ea, *_), (b, eb, *_) = w["other_telescopes_below_0.1_minus_DES_0.1_0.3"], w["inside_DES_below_0.3_minus_above"]
    assert abs(a) < ea and abs(b) > 4 * eb


def test_bets_given_before_the_data():
    r, t = _round(), _result("pari")["per_tracer"]
    c, b, d = t["constant"], t["varying_desi_cmb"], t["varying_dovekie"]
    w = ((0.73, c), (0.14, b), (0.13, d))                                    # constant and another explanation ; varying, half each ; coupled black holes with the first
    up, down = (sum(p * u[k] for p, u in w) for k in ("grows", "melts"))
    assert [round(100 * x) for x in (up, 1 - up - down, down)] == r["bets_2027"]["claude"]
    assert all(abs(sum(v) - 100) < 1e-9 for v in r["bets_2027"].values())
