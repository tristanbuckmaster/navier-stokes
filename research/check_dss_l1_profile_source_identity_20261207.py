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

    # 256=4^4, so the fractional powers are represented by integer powers.
    base = Q(4)
    assert base**4 == 256
    assert base**-1 == Q(1, 4)       # 256^(-1/4)
    assert base**-4 == Q(1, 256)     # 256^(-1)
    assert base**-6 == Q(1, 4096)    # 256^(-3/2)
    print("PASS: l=1 radial Laplacian and averaged source/defect coefficients")


if __name__ == "__main__":
    main()
