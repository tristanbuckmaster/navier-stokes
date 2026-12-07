#!/usr/bin/env python3
"""Exact-rational checks for the p=1 and p=2 weighted invariant defect sums."""
from fractions import Fraction as F


def weighted_sum(n, p):
    return sum(((F(1, k ** p) * (1 - F(k, n))) for k in range(1, n)), F(0))


def harmonic(n):
    return sum((F(1, k) for k in range(1, n + 1)), F(0))


def main():
    for n in (8, 32, 128, 512):
        assert weighted_sum(n, 1) == harmonic(n - 1) - F(n - 1, n)
    # For p=2, the finite weighted sums increase and remain below
    # the partial zeta sum, which itself increases to zeta(2).
    previous = F(0)
    for n in (8, 32, 128, 512):
        value = weighted_sum(n, 2)
        partial_zeta = sum((F(1, k * k) for k in range(1, n)), F(0))
        assert value > previous
        assert value < partial_zeta
        previous = value
    print("PASS: exact p=1 logarithmic formula and p=2 convergent bounded drift")


if __name__ == "__main__":
    main()
