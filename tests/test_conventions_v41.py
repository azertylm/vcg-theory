"""Conventions : signe de σ, limites asymptotiques de μ₂D/ν, écart a₀ vs cH_Λ/(2π), empreintes gelées V41."""
import hashlib
import importlib.util
import json
import math
import os

import numpy as np
import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _mu2d():
    spec = importlib.util.spec_from_file_location("mu2d_sparc", os.path.join(BASE, "scripts", "mu2d_sparc.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_mu2d_asymptotics():
    m = _mu2d()
    x = np.array([1e-4, 1e-3])
    approx = x - (2 * math.sqrt(2) / 3) * x ** 1.5          # développement en s = sqrt(2x) : mu = s^2/2 - s^3/3 + ...
    assert np.allclose(m.mu_2d(x), approx, rtol=3e-2)
    assert abs(float(m.mu_2d(np.array([1e-12]))[0]) / 1e-12 - 1.0) < 1e-3   # mu ~ x quand x -> 0
    assert 1.0 - float(m.mu_2d(np.array([2000.0]))[0]) < 1e-9                 # mu -> 1 quand x -> infini
    xs = np.logspace(-6, 3, 400)
    mu = m.mu_2d(xs)
    assert np.all(np.diff(mu) >= 0) and np.all(np.diff(mu[:250]) > 0) and mu[0] > 0 and mu[-1] < 1.0 + 1e-12     # monotone, dans (0, 1]


def test_nu_limits_deep_mond_and_newton():
    m = _mu2d()
    y = np.array([1e-8, 1e-6])
    assert np.allclose(m.nu_2d(y), y ** -0.5, rtol=2e-2)       # g -> sqrt(g_bar a0)
    assert abs(float(m.nu_2d(np.array([1e6]))[0]) - 1.0) < 1e-5  # g -> g_bar


def test_sigma_sign_convention_from_audit_json():
    """σ = (pente − valeur attendue) / erreur bootstrap : positif quand la pente mesurée est AU-DESSUS du modèle."""
    a = json.load(open(os.path.join(BASE, "results", "sparc_v40_2_real_audit.json"), encoding="utf-8"))["a0_main"]
    checked = 0
    for reg in a["sigma0_slopes"].values():
        for b in reg.values():
            if not b:
                continue
            assert abs(b["sigma_vs_mu2d"] - (b["slope"] - b["expected_mu2d"]) / b["se_boot"]) < 1e-6
            assert abs(b["sigma_vs_lcdm"] - (b["slope"] - b["expected_lcdm"]) / b["se_boot"]) < 1e-6
            assert (b["sigma_vs_mu2d"] > 0) == (b["slope"] > b["expected_mu2d"])
            checked += 1
    assert checked >= 8


def test_a0_vs_horizon_scale_gap_is_11_percent():
    c = yaml.safe_load(open(os.path.join(BASE, "constants.yaml"), encoding="utf-8"))
    a0 = c["fundamental_constants"]["a0_2d_si"]
    a_h = 299792458.0 * c["reference_systems"]["h_lambda_s1"] / (2 * math.pi)
    gap = (a_h - a0) / a_h
    assert 0.10 < gap < 0.12      # coïncidence d'ordre de grandeur, pas une dérivation (registre, Rés. 282)


def test_v41_frozen_sha256sums():
    lines = [l.split() for l in open(os.path.join(BASE, "V41_SHA256SUMS.txt"), encoding="utf-8") if l.strip()]
    assert {p for _, p in lines} == {"docs/PROTOCOL_INDEPENDENT_V41.md", "scripts/11_run_v41_independent.py", "tests/test_v41_protocol.py"}
    for h, p in lines:
        assert hashlib.sha256(open(os.path.join(BASE, p), "rb").read()).hexdigest() == h, p


def test_v41b_frozen_sha256sums():
    lines = [l.split() for l in open(os.path.join(BASE, "V41B_SHA256SUMS.txt"), encoding="utf-8") if l.strip()]
    assert {p for _, p in lines} == {"docs/PROTOCOL_V41_AMENDMENT_B.md", "scripts/14_run_v41b.py", "tests/test_v41b_protocol.py",
                                     "results/v41b_control.json", "results/V41B_CONTROL_REPORT.md"}
    for h, p in lines:
        assert hashlib.sha256(open(os.path.join(BASE, p), "rb").read()).hexdigest() == h, p
