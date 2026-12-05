#!/usr/bin/env python3
"""Regression check for the minimizer in the sharpened profile threshold.

This checks only the one-variable calculus/algebra. The exact sharp 1/sqrt(6)
matrix gain is checked separately by check_trace_free_gradient_stretching_bound.py.
It does not certify the Gagliardo–Nirenberg constant or any profile.
"""
from math import isclose, sqrt


def threshold_factor(nu: float) -> float:
    if nu <= 0:
        raise ValueError("viscosity must be positive")
    r = sqrt(3.0 / (4.0 * nu))
    return nu * sqrt(r) + 0.25 * r ** (-1.5)


def closed_form_factor(nu: float) -> float:
    if nu <= 0:
        raise ValueError("viscosity must be positive")
    return nu ** 0.75 * ((3.0 / 4.0) ** 0.25 + 1.0 / (sqrt(2.0) * 3.0 ** 0.75))


def main() -> None:
    for nu in (0.01, 0.1, 1.0, 2.0, 10.0, 100.0):
        r = sqrt(3.0 / (4.0 * nu))
        derivative = 0.5 * nu * r ** -0.5 - 0.375 * r ** -2.5
        assert isclose(derivative, 0.0, rel_tol=1e-12, abs_tol=1e-12)
        assert isclose(threshold_factor(nu), closed_form_factor(nu),
                       rel_tol=1e-12, abs_tol=1e-12)
    for invalid in (0.0, -1.0):
        try:
            threshold_factor(invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("nonpositive viscosity accepted")
    print("PASS: periodic-profile amplitude threshold minimizer algebra")


if __name__ == "__main__":
    main()
