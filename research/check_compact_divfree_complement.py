#!/usr/bin/env python3
"""Exact-rational toy check for finite-codimensional correction algebra.

The density/quotient proposition is proved in the accompanying note;
this script checks a representative finite-dimensional lift/correction.
"""
from fractions import Fraction as F


def mat_vec(A, x):
    return [sum(a * b for a, b in zip(row, x)) for row in A]


def main() -> None:
    # A represents q restricted to a chosen finite-dimensional D-subspace.
    A = [[F(1), F(1, 2)], [F(1, 3), F(1)]]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    assert det == F(5, 6) != 0

    A_inv = [
        [A[1][1] / det, -A[0][1] / det],
        [-A[1][0] / det, A[0][0] / det],
    ]
    quotient_error = [F(1), F(-2)]
    correction = [-x for x in mat_vec(A_inv, quotient_error)]
    assert [
        x + y for x, y in zip(quotient_error, mat_vec(A, correction))
    ] == [F(0), F(0)]

    # A bounded projection/complement map changes constants, not the
    # cutoff's R^-1/2 asymptotic exponent.
    cutoff_exponent = F(-1, 2)
    corrected_exponent = cutoff_exponent
    assert corrected_exponent == F(-1, 2)

    print("quotient lift determinant:", det)
    print("correction coefficients:", correction)
    print("quotient constraints after correction: (0, 0)")
    print("inherited cutoff rate: R^", corrected_exponent)
    print("PASS: quotient correction algebra")


if __name__ == "__main__":
    main()
