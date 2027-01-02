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
