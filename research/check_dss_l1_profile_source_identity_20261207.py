#!/usr/bin/env python3
"""Exact-rational algebra checks for the projected l=1 mode identity."""
from fractions import Fraction as Q


def main():
    expected = {Q(-1): Q(-2), Q(-2): Q(-2), Q(-3): Q(0),
                Q(1): Q(4), Q(2): Q(10)}
    for m, coefficient in expected.items():
        assert m * (m + 3) == coefficient
    c = Q(7, 5)
    assert -Q(2, 3) * (-2*c) == Q(4, 3) * c
    for eps in (Q(1, 4), Q(1), Q(3, 2)):
        assert Q(4)**(-eps) < 1
    print("PASS: l=1 radial Laplacian and averaged source/defect coefficients")


if __name__ == "__main__":
    main()
