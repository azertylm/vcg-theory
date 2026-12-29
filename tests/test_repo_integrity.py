"""Intégrité du dépôt : doublons de PDF dans notes/ et liens Markdown internes."""
import glob
import hashlib
import os
import re
import urllib.parse
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = ["README.md", "README_EN.md", "SUMMARY_FR.md", "SUMMARY_EN.md", "docs/README.md", "docs/BILAN.md", "docs/GALERIE.md", "docs/GALLERY_EN.md", "docs/VCG_EN_COURS.md", "docs/DETAILS_TECHNIQUES.md", "CORPUS_INTEGRAL_V1_V40_2.md", "HISTORY_V1_V40_2.md", "notes/README.md", "notes/reflexions_v41/README.md", "archive/notes_historiques/README.md", "docs/PREPRINT_VCG_SYNTHESIS.md", "docs/NOTE_V42_ACTION_SELLE1.md", "docs/NOTE_V43_MATIERE_ENERGIE_NOIRES.md", "docs/NOTE_V44_PARIS_CHIFFRES.md", "docs/PROTOCOL_V41_AMENDMENT_B.md", "results/V41B_CONTROL_REPORT.md"] + \
       [os.path.relpath(p, BASE) for p in glob.glob(os.path.join(BASE, "docs", "versions", "*.md")) + glob.glob(os.path.join(BASE, "docs", "NOTE_V*_TOUR_*.md")) + [os.path.join(BASE, "docs", "TOURS_EN.md")]]


def test_no_duplicate_pdf_in_notes():
    pdfs = glob.glob(os.path.join(BASE, "notes", "**", "*.pdf"), recursive=True) + \
        glob.glob(os.path.join(BASE, "archive", "notes_historiques", "**", "*.pdf"), recursive=True)
    assert len(pdfs) == 119  # 111 historiques V1-V40.2 (archive) + 8 réflexions V41 (notes)
    c = Counter(hashlib.sha256(open(p, "rb").read()).hexdigest() for p in pdfs)
    assert [h for h, n in c.items() if n > 1] == []


def _links(path):
    text = open(os.path.join(BASE, path), encoding="utf-8").read()
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    for target in re.findall(r"\]\(([^)\s]+)\)", text):
        if re.match(r"^(https?:|mailto:|#)", target):
            continue
        yield target.split("#")[0]


def test_no_broken_internal_links():
    broken = []
    for doc in DOCS:
        base = os.path.dirname(os.path.join(BASE, doc))
        for t in _links(doc):
            if t and not os.path.exists(os.path.normpath(os.path.join(base, urllib.parse.unquote(t)))):
                broken.append((doc, t))
    assert broken == []


def test_landing_pages():
    """L'accueil renvoie vers la page vivante, le bilan et l'index ; l'index est à jour ; les images existent."""
    import subprocess
    import sys
    for p in ("README.md", "README_EN.md"):
        t = open(os.path.join(BASE, p), encoding="utf-8").read()
        assert "BILAN.md" in t and "DETAILS_TECHNIQUES.md" in t and "docs/img/vcg_idee_" in t
        assert len(t) < 9000                                             # l'accueil reste court
    assert "docs/VCG_EN_COURS.md" in open(os.path.join(BASE, "README.md"), encoding="utf-8").read()
    assert subprocess.run([sys.executable, os.path.join(BASE, "scripts", "index_notes.py"), "check"]).returncode == 0


def test_gallery():
    """Quinze images par langue, toutes présentées dans leur page."""
    for lang, page in (("fr", "docs/GALERIE.md"), ("en", "docs/GALLERY_EN.md")):
        shown = re.findall(r"!\[[^\]]+\]\((img/galerie/\d\d_\w+_" + lang + r"\.png)\)", open(os.path.join(BASE, page), encoding="utf-8").read())
        assert len(shown) == len(set(shown)) == 15 and all(os.path.exists(os.path.join(BASE, "docs", p)) for p in shown)
