"""Note V111, round 61: can a repulsion be switched off by cooling it?"""
import hashlib
import json
import os

import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V111_TOUR_61_ETEINDRE_LA_REPULSION_PAR_LE_FROID.md")
PROTOCOL = "c94d2e78baf58d90d4a4cc18cf809ca9285a7a2c64bc66d893e4e608e6c7c848"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour61_{name}_v111.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _round():
    with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
        return yaml.safe_load(fh)["round61"]


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL
