"""Comparison shared by the tests: same structure and text, every float equal to 1e-9 in relative value.

The last bits of a float depend on the CPU (AVX-512, BLAS kernel), not on the code. Two values both below 1e-11 are
rounding noise around zero (a difference that vanishes exactly on some CPUs); a0, about 1e-10, stays checked.
"""
import math

REL, ZERO = 1e-9, 1e-11


def assert_close(a, b, path=""):
    if isinstance(a, dict):
        assert isinstance(b, dict) and a.keys() == b.keys(), path
        for k in a:
            assert_close(a[k], b[k], f"{path}/{k}")
    elif isinstance(a, list):
        assert isinstance(b, list) and len(a) == len(b), path
        for i, (x, y) in enumerate(zip(a, b)):
            assert_close(x, y, f"{path}[{i}]")
    elif isinstance(a, float) or isinstance(b, float):
        assert math.isclose(a, b, rel_tol=REL) or max(abs(a), abs(b)) <= ZERO, (path, a, b)
    else:
        assert a == b, (path, a, b)
