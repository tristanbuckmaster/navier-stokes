#!/usr/bin/env python3
"""Exact finite-mode regression for fractional angular compactness."""
from fractions import Fraction as Q


def norm_sq(coeff):
    return sum((v * v for v in coeff.values()), Q(0))


def hs_sq(coeff, s):
    return sum(((1 + ell * (ell + 1)) ** s * v * v
                for ell, v in coeff.items()), Q(0))


def tail_sq(coeff, cutoff):
    return sum((v * v for ell, v in coeff.items() if ell > cutoff), Q(0))


def main():
    cases = [
        ({0: Q(1, 3), 2: Q(1, 5), 6: Q(2, 7), 11: Q(1, 13)}, 1),
        ({1: Q(2, 5), 4: Q(3, 11), 9: Q(1, 17)}, 2),
        ({0: Q(1, 7), 5: Q(2, 9), 12: Q(1, 19)}, 1),
    ]
    checks = 0
    for coeff, s in cases:
        for cutoff in (0, 2, 5):
            threshold = 1 + (cutoff + 1) * (cutoff + 2)
            assert tail_sq(coeff, cutoff) <= hs_sq(coeff, s) / (threshold ** s)
            checks += 1
    # s=0 counterexample: unit mass escapes to increasing angular degree.
    # For each fixed cutoff, all sufficiently late projections vanish,
    # while the full L2 norm remains exactly one.
    for cutoff in (0, 1, 3, 8):
        for degree in (cutoff + 1, cutoff + 7, cutoff + 19):
            coeff = {degree: Q(1)}
            assert norm_sq(coeff) == 1
            assert tail_sq(coeff, cutoff) == 1
            checks += 2
    print(f"PASS: {checks} exact rational fractional-tail and s=0 checks")


if __name__ == "__main__":
    main()
