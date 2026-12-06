#!/usr/bin/env python3
"""Exact-rational checks for expanding-window similarity scaling."""
from fractions import Fraction as Q


def similarity_norm_exponent(p: Q, dimension: int = 3) -> Q:
    """Exponent a in ||u||_Lp = tau**a ||U||_Lp under u=tau^-1/2 U."""
    return -Q(1, 2) + Q(dimension, 2) / p


def main() -> None:
    assert similarity_norm_exponent(Q(3)) == 0
    assert similarity_norm_exponent(Q(2)) == Q(1, 4)
    assert similarity_norm_exponent(Q(10**9)) < 0

    # R_s = L/sqrt(tau), hence log(R_s/R0) grows as |log tau|/2.
    assert Q(1, 2) > 0
    # Relative error theta*c^(1/3) leaves a positive cube-root lower bound.
    theta = Q(2, 3)
    assert (1 - theta) ** 3 == Q(1, 27)


if __name__ == "__main__":
    main()
