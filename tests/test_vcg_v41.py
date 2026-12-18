"""Tests V41 : reproductibilité du script 11 et intégrité des fichiers externes versionnés."""
import hashlib
import importlib.util
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load():
    spec = importlib.util.spec_from_file_location("v41", os.path.join(BASE, "scripts", "11_run_v41_independent.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_frozen_parameters_and_control_sample():
    m = load()
    assert {k: a for k, (_, a) in m.MODELS.items()} == {"mu2D_0.77": 0.77e-10, "McGaugh_1.062": 1.062e-10,
                                                        "MOND_simple_1.20": 1.20e-10, "MOND_MLS_1.20": 1.20e-10}
    assert len(m.sparc_control()) == 62


def test_run_is_reproducible():
    m = load()
    a, b = m.run(n_boot=20), m.run(n_boot=20)
    assert a["results_sha256"] == b["results_sha256"]
    assert abs(a["control"]["M1"]["McGaugh_1.062"]["delta_m2lnL_vs_McGaugh_1.062"]) < 1e-9


def test_external_checksums():
    for d in ("flynn_zenodo_21768240", "oh2015_little_things", "deblok2008_things"):
        p = os.path.join(BASE, "data", "external", d, "CHECKSUMS.sha256")
        if not os.path.exists(p):
            continue
        for line in open(p, encoding="utf-8"):
            h, name = line.split(None, 1)
            assert hashlib.sha256(open(os.path.join(os.path.dirname(p), name.strip()), "rb").read()).hexdigest() == h


def test_committed_results_match_script():
    p = json.load(open(os.path.join(BASE, "results", "v41_independent_results.json"), encoding="utf-8"))
    assert p["n_boot"] == 2000 and p["seed"] == 20261218 and p["control"]["n_gal"] == 62
