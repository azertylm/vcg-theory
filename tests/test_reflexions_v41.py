"""Notes de réflexion post-V41 : présence, empreintes, décompte 111 + 8 = 119, liens."""
import glob
import hashlib
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REFL = os.path.join(BASE, "notes", "reflexions_v41")
NAMES = ["note_vcg_khronon_mecanisme.pdf", "note_vcg_caustiques_pression_quantique.pdf", "note_vcg_origine_a0_horizon.pdf",
         "note_vcg_04_lentillage_faible.pdf", "note_vcg_05_stabilite_trous_noirs.pdf", "note_vcg_06_contraintes_locales_ppn.pdf",
         "note_vcg_07_audit_interne_action_sigma_mu.pdf", "note_vcg_08_preprint_unique_nettoyage.pdf"]


def _sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def test_eight_reflection_pdfs_present():
    assert sorted(os.path.basename(p) for p in glob.glob(os.path.join(REFL, "*.pdf"))) == sorted(NAMES)


def test_readme_hashes_match_files():
    txt = open(os.path.join(REFL, "README.md"), encoding="utf-8").read()
    for n in NAMES:
        assert _sha(os.path.join(REFL, n)) in txt
        assert f"({n})" in txt


def test_readme_states_exploratory_status():
    txt = open(os.path.join(REFL, "README.md"), encoding="utf-8").read()
    assert "non relues par des pairs" in txt and "non recalculés" in txt


def test_counts_historic_vs_reflections_and_no_duplicate():
    hist = glob.glob(os.path.join(BASE, "archive", "notes_historiques", "**", "*.pdf"), recursive=True)
    refl = glob.glob(os.path.join(REFL, "*.pdf"))
    allp = hist + refl
    assert len(hist) == 111 and len(refl) == 8 and len(allp) == 119
    assert not glob.glob(os.path.join(BASE, "notes", "v*", "*.pdf"))   # plus de PDF historique hors archive
    assert len({_sha(p) for p in allp}) == 119


def test_root_and_notes_readme_link_to_reflexions():
    for rel in ("README.md", "notes/README.md"):
        assert "reflexions_v41/README.md" in open(os.path.join(BASE, rel), encoding="utf-8").read()
