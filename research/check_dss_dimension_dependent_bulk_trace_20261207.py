#!/usr/bin/env python3
"""Exact-rational checks for dimension-dependent DSS tail thresholds."""
from fractions import Fraction as Q


def bulk_threshold(d: int) -> Q:
    if d < 3:
        raise ValueError("the intended Navier-Stokes dimensions are d >= 3")
    return Q(d - 2, 2)


def momentum_threshold(d: int) -> Q:
    if d < 3:
        raise ValueError("the intended Navier-Stokes dimensions are d >= 3")
    return Q(d - 1)


def radial_l2_exponent(d: int, delta: Q) -> Q:
    # Integrand r^(d-1) * r^(-2-2 delta) = r^exponent.
    return Q(d - 3) - 2 * delta


def momentum_defect_exponent(d: int, delta: Q) -> Q:
    # R^d * d/dr(R f_1(R)), with f_1 ~ R^(-1-delta).
    return Q(d - 1) - delta


def check_dimension(d: int) -> None:
    b, m = bulk_threshold(d), momentum_threshold(d)
    assert b < m
    assert radial_l2_exponent(d, b) == -1  # logarithmic endpoint
    assert radial_l2_exponent(d, b + Q(1, 100)) < -1
    assert radial_l2_exponent(d, b - Q(1, 100)) > -1
    assert momentum_defect_exponent(d, m) == 0  # nonzero constant possible
    assert momentum_defect_exponent(d, m + Q(1, 100)) < 0
    assert momentum_defect_exponent(d, m - Q(1, 100)) > 0
    midpoint = (b + m) / 2
    assert radial_l2_exponent(d, midpoint) < -1
    assert momentum_defect_exponent(d, midpoint) > 0


def main() -> None:
    for d in range(3, 13):
        check_dimension(d)
        print(f"PASS d={d}: bulk>{bulk_threshold(d)}, momentum>{momentum_threshold(d)}")
    assert bulk_threshold(3) == Q(1, 2)
    assert momentum_threshold(3) == Q(2)
    print("PASS: strict bulk/trace gap in dimensions 3 through 12")


if __name__ == "__main__":
    main()
