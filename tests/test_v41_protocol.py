"""Tests V41 : protocole pré-enregistré présent et gelé, script d'inspection importable, aucun résidu calculé."""
import importlib.util
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_protocol_frozen_parameters():
    t = open(os.path.join(BASE, "docs", "PROTOCOL_INDEPENDENT_V41.md"), encoding="utf-8").read()
    for v in ("0,77", "1,062", "1,20", "20261218", "EXCLUSIONS_LOG_V41.csv"):
        assert v in t


def test_inspection_script_imports_and_normalises_names():
    spec = importlib.util.spec_from_file_location("z", os.path.join(BASE, "scripts", "10_inspect_zenodo_v41.py"))
    z = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(z)
    assert z.norm("NGC 2403") == z.norm("NGC2403") == "NGC2403"
    assert z.norm("UGC 02885") == "UGC2885" and z.norm("DDO 154") == "DDO154"
    assert "UGCA444" in z.keys("WLM")
    src = open(os.path.join(BASE, "scripts", "10_inspect_zenodo_v41.py"), encoding="utf-8").read()
    assert "nu_2d" not in src and "mu_2d" not in src   # étape 2 : aucun calcul de résidu


def test_sparc_neutral_hq_count():
    spec = importlib.util.spec_from_file_location("z", os.path.join(BASE, "scripts", "10_inspect_zenodo_v41.py"))
    z = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(z)
    _, hq, c = z.sparc_audit(os.path.join(BASE, "data", "sparc"))
    assert c["Q1"] == 99 and len(hq) == c["Q1_npts10_inc"] == 62
