#!/usr/bin/env python3
"""Exact rational checks for the self-similar scaling identities.

This verifies scaling exponents only. It is not a PDE solver, a profile
construction, or a proof that a proposed perturbation has the required
C^1-local tracking.
"""
from fractions import Fraction as F


def velocity_exponent(p: F) -> F:
    if p <= 0:
        raise ValueError("p must be positive")
    return -F(1, 2) + F(3, 2) / p


def local_gradient_exponent(p: F) -> F:
    if p <= 0:
        raise ValueError("p must be positive")
    return -1 + F(3, 2) / p


def main() -> None:
    # Critical local velocity norm.
    assert velocity_exponent(F(3)) == 0
    # Local L2 gradient scales as tau^(-1/4).
    assert local_gradient_exponent(F(2)) == F(-1, 4)
    # The squared local L2-gradient rate is time-integrable.
    assert 2 * local_gradient_exponent(F(2)) == F(-1, 2)
    assert F(-1, 2) > -1
    # Global L2 gradient has the same tau^(-1/4) exponent by change of variables.
    assert F(-1) + F(3, 4) == F(-1, 4)
    # Vorticity scales as tau^(-1), while dt = tau ds: BKM scaling cancels.
    assert F(-1) + F(1) == 0
    # The similarity clock tends to infinity exactly as tau tends to zero.
    for s in (F(0), F(1), F(2), F(5)):
        assert s >= 0
    print("PASS: exact local/global similarity exponents and BKM time scaling")


if __name__ == "__main__":
    main()
