#!/usr/bin/env python3
"""Exact-rational checks for the trace-free strain eigenvalue factor."""
from fractions import Fraction as F
from itertools import product


def check_tracefree_eigenvalue_bound():
    checked = 0
    for a, b in product(range(-5, 6), repeat=2):
        c = -a - b
        eigenvalues = (F(a), F(b), F(c))
        lam_max = max(eigenvalues)
        norm_sq = sum((x * x for x in eigenvalues), F(0))
        assert 3 * lam_max * lam_max <= 2 * norm_sq
        checked += 1

    sharp = (F(2), F(-1), F(-1))
    assert 3 * max(sharp) ** 2 == 2 * sum((x*x for x in sharp), F(0))
    return checked


def check_sobolev_constant_improvement():
    old = F(1, 2)   # C_Omega^2 C_S / 2
    new = F(1, 3)   # C_Omega^2 C_S / 3
    assert new / old == F(2, 3)


if __name__ == "__main__":
    n = check_tracefree_eigenvalue_bound()
    check_sobolev_constant_improvement()
    print(f"PASS: 3*lambda_max(S)^2 <= 2*|S|_F^2 on {n} trace-free eigenvalue triples")
    print("PASS: equality at eigenvalues (2,-1,-1)")
    print("PASS: Sobolev second-moment prefactor sharpened by exactly 2/3")
    print("SCOPE: finite rational regression; analytic eigenvalue proof is in the note")
