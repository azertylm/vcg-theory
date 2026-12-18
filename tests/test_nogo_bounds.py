"""Tests de scripts/verify_nogo_bounds.py : statuts honnêtes des 10 no-go, aucune valeur inventée."""
import hashlib
import importlib.util
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _mod():
    spec = importlib.util.spec_from_file_location("verify_nogo_bounds", os.path.join(BASE, "scripts", "verify_nogo_bounds.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_ten_nogo_all_pass_and_counts():
    p = _mod().run()
    assert p["n_nogo"] == 10 and p["all_passed"]
    assert p["counts"] == {"recomputed": 1, "bound_in_repo": 3, "documentary_only": 6, "numeric_check_total": 4}


def test_only_nogo10_is_recomputed():
    items = {d["n"]: d for d in _mod().run()["items"]}
    assert [n for n, d in items.items() if d["kind"] == "recomputed"] == [10]
    assert abs(items[10]["recomputed"] - 217.0) < 1.0
    assert {n for n, d in items.items() if d["status"] == "documentary_only"} == {1, 2, 4, 5, 7, 9}
    assert {n for n, d in items.items() if d["kind"] == "bound_in_repo"} == {3, 6, 8}


def test_derived_values_are_flagged_not_independent():
    for d in _mod().run()["items"]:
        if d["kind"] == "bound_in_repo":
            assert "derived_not_independent" in d and "reported" in d or "bound_in_constants" in d


def test_documentary_items_carry_no_numeric_claim():
    for d in _mod().run()["items"]:
        if d["status"] == "documentary_only":
            assert "recomputed" not in d and "derived_not_independent" not in d


def test_payload_hash_matches_and_file_written():
    m = _mod()
    assert m.main() == 0
    p = json.load(open(os.path.join(BASE, "results", "nogo_bounds_check.json"), encoding="utf-8"))
    h = p.pop("payload_sha256")
    assert hashlib.sha256(json.dumps(p, sort_keys=True, ensure_ascii=False).encode()).hexdigest() == h
