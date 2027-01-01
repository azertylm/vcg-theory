"""Note V106, round 56: superfluid dark matter. Calm haloes, stars, light and energy."""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np
import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V106_TOUR_56_MATIERE_NOIRE_SUPERFLUIDE.md")
PROTOCOL = "7d7a1517ee7bcce387a446b368cc8b87670d3edfe43c82ed614c4d5e809d6c3a"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour56_{name}_v106.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _round():
    with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
        return yaml.safe_load(fh)["round56"]


def _module():
    s = importlib.util.spec_from_file_location("t162t", os.path.join(BASE, "scripts", "162_tour56_superfluide_v106.py"))
    x = importlib.util.module_from_spec(s)
    sys.modules["t162t"] = x
    s.loader.exec_module(x)
    return x


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_known_cases():
    r = _result("controles")
    assert r["ok"] and r["mass_kept"]["worst"] < 0.01
    for g in r["published_galaxies"].values():
        assert abs(g["small_core_kpc"] / g["published_kpc"] - 1) < 0.10 and abs(g["small_core_mass"] - g["published_mass"]) < 0.06


def test_cores_live():
    """Four galaxies again: same mass as the ordinary halo, and energy to bring."""
    m, p = _module(), _round()["published"]
    S = m.Sample(m.galaxies()[::50])
    mod = m.Model(p["m2_over_alpha"], p["a0"] / 1e-10)
    rows = m.score(S, mod, S.both(mod)[0])
    old = {q["name"]: q for q in _result("coeurs")["published"]["rows"]}
    for q in rows:
        assert q["ok"] and abs(q["mass_error"]) < 1e-3 and q["energy"] > 0
        assert abs(q["star"] - old[q["name"]]["star"]) < 1e-3 and abs(q["energy"] - old[q["name"]]["energy"]) < 1e-3


def test_virial_theorem_of_the_ordinary_halo():
    m = _module()
    S = m.Sample(m.galaxies()[::50])
    vol = 4 * np.pi * S.r**3 * np.gradient(np.log(S.r), axis=1)
    k, dm = 1.5 * (S.pn * vol).sum(1), np.diff(S.mn, axis=1, prepend=0)
    w = -(m.G * (S.mn + S.mb) / S.r * dm).sum(1)
    assert np.all(np.abs((2 * k + w - 4 * np.pi * S.r[:, -1] ** 3 * S.pn[:, -1]) / w) < 0.01)


def test_the_verdict_follows_the_rule():
    a, c, x = _result("calme"), _result("coeurs"), _result("apres_coup")
    good = [q for q in c["scan"] if q["B1"] and q["B2"]]
    assert a["pass"] and a["window"][0][1] <= _round()["calm"]["bullet"][0]
    assert good and not any(q["B3"] for q in c["scan"])                                # partial
    assert x["ordinary_halo"]["B1"]                                                    # the witness passes too
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert "« partielle »" in t and f"{len(good)} réglages sur {len(c['scan'])}" in t and "n'est pas une réfutation" in t


def test_overlap_of_the_waves():
    o = _result("calme")["overlap"]
    assert 1 < o["m_min_clusters"] < 2 and 5 < o["m_max_galaxies"] < 10
