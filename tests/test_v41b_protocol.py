"""Amendement B (V41) : loi H_B gelée, moteur sans effet sur les fichiers gelés V41, contrôle reproductible,
format standard des jeux indépendants, convertisseurs sans calcul de résidu. Fichier gelé avec l'amendement."""
import csv
import glob
import hashlib
import importlib.util
import json
import os
import shutil

import numpy as np
import pytest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOC = os.path.join(BASE, "docs", "PROTOCOL_V41_AMENDMENT_B.md")
CONTROL = os.path.join(BASE, "results", "v41b_control.json")
FROZEN_V41 = ["docs/PROTOCOL_INDEPENDENT_V41.md", "scripts/11_run_v41_independent.py", "tests/test_v41_protocol.py",
              "results/EXCLUSIONS_LOG_V41.csv", "results/ZENODO_21768240_INSPECTION.md", "results/V41_INDEPENDENT_REPORT.md",
              "results/v41_independent_results.json"]
VERDICTS = {"cohérent", "échec clair", "non concluant", "non concluant (moins de 8 galaxies)"}


@pytest.fixture(scope="module")
def m14():
    spec = importlib.util.spec_from_file_location("v41b", os.path.join(BASE, "scripts", "14_run_v41b.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _sha(rel):
    return hashlib.sha256(open(os.path.join(BASE, rel), "rb").read()).hexdigest()


def test_amendment_states_frozen_constants_and_rules():
    t = open(DOC, encoding="utf-8").read()
    for v in ("1,071", "0,01", "1,59362", "2,53964", "0,64761", "20261218", "2 000", "échec clair", "−10",
              "V41B_SOURCES_LOG.csv", "ne calcule aucun résidu", "non relu", "5ce2c44", "0201182", "28f3d43"):
        assert v in t, v


def test_HB_constants_match_formula_and_law_is_stable(m14):
    assert abs(m14.T_STAR - 1.59362) < 1e-5 and abs(m14.Y_STAR - 2.53964) < 1e-5 and abs(m14.D_MAX - 0.64761) < 1e-5
    assert m14.A0_B == 1.071e-10 and m14.EPS_B == 0.01
    y = np.geomspace(1e-6, 1e6, 200001)
    g = y * m14.nu_B(y)
    assert (np.diff(g) / np.diff(y) >= 1 - 1e-9).all()
    low = y[y <= m14.Y_STAR]
    assert np.allclose(m14.nu_B(low), 1 / (1 - np.exp(-np.sqrt(low))), rtol=1e-12)
    e = 1e-9 * m14.Y_STAR
    assert abs(float(m14.nu_B(m14.Y_STAR - e)) - float(m14.nu_B(m14.Y_STAR + e))) < 1e-6


def test_engine_and_control_leave_frozen_v41_files_untouched(m14):
    before = {f: _sha(f) for f in FROZEN_V41}
    m14.control(n_boot=5)
    assert {f: _sha(f) for f in FROZEN_V41} == before


def test_control_point_metrics_are_reproducible(m14):
    stored = json.load(open(CONTROL, encoding="utf-8"))
    fresh = m14.control(n_boot=5)
    for rule in ("M1", "M2a"):
        for k in ("bias", "rms", "m2lnL", "sigma_int", "chi2_red", "delta_m2lnL_vs_mu2D_0.77"):
            assert abs(fresh[rule]["H_B"][k] - stored[rule]["H_B"][k]) < 1e-9, (rule, k)
        assert stored["consistency_with_v41_1_max_abs_diff"][rule] < 1e-12
    payload = {k: v for k, v in stored.items() if k != "results_sha256"}
    assert hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest() == stored["results_sha256"]


def _standard_copy(m14, tmp, names):
    m11 = m14._load("11_run_v41_independent.py")
    tab = m11.read_table(os.path.join(BASE, "data", "sparc", "SPARC_Lelli2016c.mrt"))
    os.makedirs(tmp, exist_ok=True)
    json.dump({"source": "copie SPARC (test)", "band": "3.6um", "helium_included": True, "kind": "spirals"},
              open(os.path.join(tmp, "MANIFEST.json"), "w"))
    with open(os.path.join(tmp, "galaxies.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["name", "inc_deg", "L36_1e9Lsun", "Rd_kpc", "MHI_1e9Msun"])
        for n in names:
            t = tab[n]
            w.writerow([n, t["inc"], t["L"], t["Rd"], t["MHI"]])
            shutil.copy(os.path.join(BASE, "data", "sparc", f"{n}_rotmod.dat"), tmp)


def test_standard_format_pipeline(m14, tmp_path):
    names = ["NGC2403", "NGC3198", "NGC2841", "NGC6503", "NGC7331", "UGC02953", "NGC5055", "NGC3521",
             "NGC2903", "NGC0024", "NGC3893", "UGC06786"]
    d = str(tmp_path / "standard")
    _standard_copy(m14, d, names)
    default = m14.score(d, n_boot=5)
    assert default["principal"]["n_retained"] == 0          # recouvrement SPARC : contrôle seulement
    assert all(r == "sparc_overlap" for _, r in default["principal"]["excluded"])
    assert m14.decide_law([default]).startswith("non concluant")
    allowed = m14.score(d, n_boot=5, allow_sparc_overlap=True)   # mécanique seulement, jamais en usage réel
    assert allowed["principal"]["n_retained"] >= 8
    blk = allowed["principal"]["M1"]
    assert blk["verdict_H_B"] in VERDICTS and blk["verdict_mu2D"] in VERDICTS
    assert m14.decide_law([allowed]) and m14.decide_law_robust([allowed])


def test_refuses_to_overwrite_control(m14):
    before = _sha("results/v41b_control.json")
    import sys
    argv = sys.argv
    sys.argv = ["14_run_v41b.py", "--control", "--n-boot", "2000"]
    try:
        assert m14.main() == 0
    finally:
        sys.argv = argv
    assert _sha("results/v41b_control.json") == before


def test_converters_compute_no_residual():
    for f in glob.glob(os.path.join(BASE, "scripts", "*convert*v41b*.py")) + glob.glob(os.path.join(BASE, "scripts", "*v41b*convert*.py")):
        src = open(f, encoding="utf-8").read()
        for token in ("nu_B", "mu2d", "residuals", "mcgaugh_nu", "simple_nu", "14_run_v41b", "11_run_v41"):
            assert token not in src, (f, token)
