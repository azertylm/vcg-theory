"""Portable companion of the frozen tests/test_v41b_protocol.py (not frozen, the frozen file is unchanged).

test_refuses_to_overwrite_control compares a SHA-256 of unrounded floats: it also requires the CPU that produced the
control. Here every stored number of the control (2000 bootstrap draws) is recomputed and compared to 1e-9 (relative).
"""
import contextlib
import hashlib
import importlib.util
import io
import json
import os
import sys

from numeric_close import assert_close

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTROL = os.path.join(BASE, "results", "v41b_control.json")


def test_full_control_is_reproduced_and_never_overwritten(monkeypatch):
    spec = importlib.util.spec_from_file_location("v41b_p", os.path.join(BASE, "scripts", "14_run_v41b.py"))
    m14 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m14)
    raw = open(CONTROL, "rb").read()
    fresh = m14.control(2000)
    stored, new = json.loads(raw), json.loads(json.dumps(fresh))
    stored.pop("results_sha256")      # hash of unrounded floats: only comparable on the original CPU
    new.pop("results_sha256")
    assert_close(stored, new)
    monkeypatch.setattr(m14, "control", lambda n_boot: fresh)
    monkeypatch.setattr(sys, "argv", ["14_run_v41b.py", "--control"])
    with contextlib.redirect_stdout(io.StringIO()) as out:
        m14.main()
    assert "rien n'est écrit" in out.getvalue()
    assert hashlib.sha256(open(CONTROL, "rb").read()).digest() == hashlib.sha256(raw).digest()
