"""Tests V40.3 : reproductibilité du test de gradient de M/L (scripts/09_sparc_ml_gradient_v40_3.py)."""
import importlib.util
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data", "sparc")


def load():
    spec = importlib.util.spec_from_file_location("v403", os.path.join(BASE, "scripts", "09_sparc_ml_gradient_v40_3.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_audit_is_reproducible_with_fixed_seed():
    m = load()
    a = m.audit(DATA, n_boot=20)
    b = m.audit(DATA, n_boot=20)
    assert json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)
    assert (a["n_galaxies"], a["n_points"], a["seed"]) == (145, 2696, 20261218)


def test_m1_reproduces_v40_2_and_m3_prior_behaviour():
    m = load()
    a = m.audit(DATA, n_boot=20)
    t = a["models"]["M1"]["sigma0_slopes"]["precise_distance_TRGB_Cepheid"]["all_points"]
    assert t["N"] == 37 and abs(t["slope"] - 0.109) < 0.002          # même nombre que la V40.2
    assert abs(a["models"]["M3"]["upsilon_disk_mean"] - 0.5) < 0.1   # le prior tient le M/L moyen près de 0,5
    assert a["models"]["M3"]["rms_dex"] < a["models"]["M1"]["rms_dex"]


def test_committed_json_matches_script_fingerprint():
    m = load()
    p = json.load(open(os.path.join(BASE, "results", "sparc_v40_3_ml_audit.json"), encoding="utf-8"))
    assert p["data_sha256"] == m.fingerprint(DATA)
    assert p["audit"]["n_boot"] == 2000 and p["audit"]["seed"] == 20261218
