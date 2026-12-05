#!/usr/bin/env python3
"""Exact-rational checks for the sharp trace-free 3x3 spectral factor."""
from fractions import Fraction as F
from itertools import product


def verify():
    checked = 0
    values = (F(-4), F(-3), F(-2), F(-1), F(0),
              F(1), F(2), F(3), F(4))
    for a, b in product(values, repeat=2):
        c = -a - b
        norm_sq = a*a + b*b + c*c
        largest_sq = max(a, b, c)**2
        assert 3 * largest_sq <= 2 * norm_sq, (a, b, c)
        checked += 1

    # Equality family: eigenvalues (2a,-a,-a), a >= 0.
    for a in (F(1, 7), F(1), F(5), F(19, 3)):
        eigs = (2*a, -a, -a)
        norm_sq = sum(x*x for x in eigs)
        assert 3 * max(eigs)**2 == 2 * norm_sq

    # The 2/3 factor cannot be decreased using trace-free symmetry alone.
    sharp = (F(2), F(-1), F(-1))
    assert 3 * max(sharp)**2 == 2 * sum(x*x for x in sharp)
    print(f"PASS: {checked} exact-rational trace-free eigenvalue triples")
    print("PASS: sharp equality family (2a,-a,-a)")
    print("SCOPE: algebraic regression only; no PDE profile is certified")


if __name__ == "__main__":
    verify()
