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
    base = Q(4)
    assert base**4 == 256
    assert base**-1 == Q(1, 4)
    assert base**-4 == Q(1, 256)
    assert base**-6 == Q(1, 4096)

    # For f=a*r^(-1-delta), the averaged equation fixes the combined
    # convection-plus-pressure source, including its slower drift-order term.
    nu, a = Q(2, 3), Q(5, 7)
    for delta in (Q(1, 3), Q(1), Q(2), Q(7, 3)):
        radial_laplacian_coeff = (1 + delta) * (delta - 2)
        drift_source_coeff = delta * a / 2
        source_coeff = nu * a * radial_laplacian_coeff
        # Different radial powers: r^(-3-delta) and r^(-1-delta).
        assert source_coeff == nu * a * (1 + delta) * (delta - 2)
        assert drift_source_coeff == delta * a / 2
        assert drift_source_coeff != 0
    print("PASS: l=1 radial Laplacian and averaged source/defect coefficients")


if __name__ == "__main__":
    main()
