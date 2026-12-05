#!/usr/bin/env python3
"""Exact-rational regression for the vector-potential cutoff inequalities.

The proof is the algebraic factorization recorded in
VECTOR_POTENTIAL_CUTOFF_REPROOF_20261205.md.  This finite grid is a
regression check only; it is not a substitute for that proof.
"""
from fractions import Fraction
from itertools import product


def rational_grid():
    return sorted({Fraction(n, d) for d in range(1, 7) for n in range(13)})


def main():
    values = rational_grid()
    positive = [a for a in values if a > 0]
    sigmas = [s for s in values if s <= 1]
    checks = 0

    for rho, a, sigma in product(values, positive, sigmas):
        d1 = Fraction(1, rho + a) - sigma / (sigma * rho + a)
        f1 = a * (1 - sigma) / ((rho + a) * (sigma * rho + a))
        assert d1 == f1

        d2 = Fraction(1, (rho + a) ** 2) - sigma**2 / (sigma * rho + a) ** 2
        f2 = (
            a * (1 - sigma) * (2 * sigma * rho + a * (1 + sigma))
            / ((sigma * rho + a) ** 2 * (rho + a) ** 2)
        )
        assert d2 == f2

        d3 = Fraction(1, rho + a) - rho / (rho + a) ** 2
        f3 = a / (rho + a) ** 2
        assert d3 == f3
        checks += 3

    print(f"exact Fraction factorization regression: PASS ({checks:,} identities)")


if __name__ == "__main__":
    main()
