"""Note V112, round 62: what if all the dark matter repels?"""
import hashlib
import json
import os

import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V112_TOUR_62_ET_SI_TOUT_SE_REPOUSSE.md")
PROTOCOL = "1107d70449ce07b070301b109ce7a6e069decc9dce164ee9efac7a5aa70a137f"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour62_{name}_v112.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _round():
    with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
        return yaml.safe_load(fh)["round62"]


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL


def test_known_cases():
    r = _result("controles")
    assert r["ok"] and all(v["ok"] for v in r.values() if isinstance(v, dict))
    assert abs(r["round57"]["covers"] - 0.88) < 0.006 and abs(r["cold_ball"]["density^3"][0] / 71.04 - 1) < 0.01
