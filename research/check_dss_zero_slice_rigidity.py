#!/usr/bin/env python3
"""Exact-rational coefficient regression for DSS zero-slice energy identity.

This checks the algebraic dimension-dependent drift coefficient only; it does
not verify PDE regularity, integration by parts, or existence of a profile.
"""
from fractions import Fraction


def drift_coefficient(dimension: int) -> Fraction:
    # (1/2) * integral (y . grad W) . W = -d/4 ||W||_2^2
    # plus the similarity zeroth-order term +1/2 ||W||_2^2.
    return Fraction(1, 2) - Fraction(dimension, 4)


def gronwall_growth_coefficient(dimension: int) -> Fraction:
    # From (1/2) E' + nu D + c E = 0, infer E' <= -2 c E.
    return -2 * drift_coefficient(dimension)


def main() -> None:
    assert drift_coefficient(3) == Fraction(-1, 4)
    assert gronwall_growth_coefficient(3) == Fraction(1, 2)
    assert drift_coefficient(2) == Fraction(0)
    assert drift_coefficient(4) == Fraction(-1, 2)
    for d in range(1, 9):
        c = drift_coefficient(d)
        g = gronwall_growth_coefficient(d)
        print(f"d={d}: energy coefficient={c}, Gronwall growth coefficient={g}")
    print("PASS: exact-rational similarity drift coefficients")


if __name__ == "__main__":
    main()
