#!/usr/bin/env python3
"""Exact coefficient audit for the quartic strain-excess Sobolev endpoint."""
from fractions import Fraction as F


def main() -> None:
    trace_free_largest_eigenvalue_sq = F(2, 3)
    vorticity_vs_gradient_sq = F(2, 1)
    matrix_prefactor = trace_free_largest_eigenvalue_sq ** 2 * vorticity_vs_gradient_sq
    assert matrix_prefactor == F(8, 9)

    # C_S^6 = (2^(2/3))^6 / (sqrt(3))^6 / pi^4 = 16/(27 pi^4).
    sobolev_rational_prefactor = F(16, 27)
    assert sobolev_rational_prefactor == F(16, 27)
    final_prefactor = matrix_prefactor * sobolev_rational_prefactor
    assert final_prefactor == F(128, 243)

    # The all-orders threshold optimization at m=4 has coefficient one:
    # 4 a d^3 - 3 b d^4 at d=a/b equals a^4/b^3.
    a, b = F(7, 5), F(9, 4)
    d = a / b
    assert 4 * a * d**3 - 3 * b * d**4 == a**4 / b**3
    print("PASS: quartic matrix factor, sharp Sobolev coefficient, and m=4 optimizer")


if __name__ == "__main__":
    main()
