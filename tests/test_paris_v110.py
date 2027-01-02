"""Note V110, round 60: the repulsion that holds large galaxies, in the young Universe."""
import hashlib
import json
import os

import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V110_TOUR_60_LA_REPULSION_DANS_L_UNIVERS_JEUNE.md")
PROTOCOL = "ee671a064d5027bd73e76bdec917ebdf02cbeafc4c061820185bec8879fd69b8"


def _result(name):
    with open(os.path.join(BASE, "results", f"tour60_{name}_v110.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _round():
    with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
        return yaml.safe_load(fh)["round60"]


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL
