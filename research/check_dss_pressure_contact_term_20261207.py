#!/usr/bin/env python3
"""Exact algebra regression for the double-Riesz pressure contact term."""
from fractions import Fraction as F


def verify():
    # For x != 0, sum_i (3*x_i^2 - |x|^2) = 0 exactly.
    samples = ((1, 0, 0), (1, 2, 3), (-4, 5, 2), (7, -3, 11))
    for x in samples:
        r2 = sum(v * v for v in x)
        assert sum(3 * v * v - r2 for v in x) == 0

    # Distributional Hessian contact term: -delta_ij/3 * delta_0.
    # Contracting with c I gives -c, not zero.
    for c in (F(1), F(-3, 7), F(11, 5)):
        contact = sum(-F(1, 3) * c for _ in range(3))
        assert contact == -c

    # The Fourier trace of the double-Riesz multiplier is -1 at xi != 0.
    for xi in ((1, 0, 0), (1, 2, 3), (-4, 5, 2)):
        denom = sum(v * v for v in xi)
        multiplier_trace = -sum(F(v * v, denom) for v in xi)
        assert multiplier_trace == -1

    print("PASS: off-origin kernel trace is zero")
    print("PASS: distributional contact term contracts cI to -c")
    print("PASS: Fourier double-Riesz trace is -1")


if __name__ == "__main__":
    verify()
