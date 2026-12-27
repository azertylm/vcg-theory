#!/usr/bin/env python3
"""Découpage de l'ancienne Note V44 : une note par tour, V(50 + tour), de V51 (tour 1) à V77 (tour 27).

    python scripts/notes_tours.py    # recolle les 27 notes et vérifie l'empreinte du texte d'origine

Le texte des tours est figé : chaque note contient un en-tête, un repère, puis les sections d'origine, sans aucun changement.
Recollées dans l'ordre des sections, les 27 notes redonnent la Note V44 du commit df657df, octet pour octet.
"""
import glob
import hashlib
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = "<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->\n"
SHA256 = "01c1f63dea97ca953aab4dfcfebeaf6b578ef1d930c4fc39c16c6bd8ca0a75d1"                                                   # docs/NOTE_V44_PARIS_CHIFFRES.md at commit df657df
FIRST, LAST = 51, 77


def files():
    """{note number: path} of the frozen notes."""
    out = {}
    for p in glob.glob(os.path.join(BASE, "docs", "NOTE_V*_TOUR_*.md")):
        n = int(re.match(r"NOTE_V(\d+)_TOUR_(\d+)", os.path.basename(p)).group(1))
        if FIRST <= n <= LAST:
            out[n] = p
    return dict(sorted(out.items()))


def sections():
    """{section number: (note number, text)} ; section 0 is the original title of the Note V44."""
    out = {}
    for n, p in files().items():
        with open(p, encoding="utf-8") as fh:
            t = fh.read().split(MARK, 1)[1]
        for piece in re.split(r"(?m)^(?=## \d+\. )", t):
            m = re.match(r"## (\d+)\. ", piece)
            if piece:
                k = int(m.group(1)) if m else 0
                assert k not in out, (k, p)
                out[k] = (n, piece)
    return dict(sorted(out.items()))


def text():
    """The whole original text, in the order of the sections."""
    return "".join(x for _, x in sections().values())


if __name__ == "__main__":
    h = hashlib.sha256(text().encode()).hexdigest()
    print(len(files()), "notes,", len(sections()) - 1, "sections, texte d'origine", "intact" if h == SHA256 else "MODIFIÉ")
    raise SystemExit(h != SHA256)
