"""Note V108, round 58: do light and gas feel the same gravity in spiral lenses?"""
import hashlib
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = os.path.join(BASE, "docs", "NOTE_V108_TOUR_58_LA_LUMIERE_ET_LE_GAZ.md")
PROTOCOL = "7c61cd6697832fbe078fb6c1ef46a189d65e7ad96c566a7324577a00ee5ea1fa"


def test_protocol_is_frozen():
    with open(NOTE, encoding="utf-8") as fh:
        t = fh.read()
    assert hashlib.sha256(t[t.index("## 1. Protocole"):t.index("## 2. Résultats")].strip().encode()).hexdigest() == PROTOCOL
