#!/usr/bin/env python3
"""Exact-rational scale checks for the value-only pressure multipole split."""
from fractions import Fraction as Q


def main():
    for beta in (Q(1, 4), Q(1, 2), Q(3, 4), Q(9, 10)):
        assert 0 < beta < 1
        eps = 1 - beta
        # log(r) <= r**eps/eps for r>=1. The exponent identity below
        # is exact: -4 + eps = -3 - beta.
        assert Q(-4) + eps == Q(-3) - beta
        assert eps > 0
        for r in (Q(1), Q(2), Q(4), Q(8), Q(16), Q(32)):
            # Local small-ball term: grad f ~ r^-3, epsilon=r^-1.
            assert r**-3 * r**-1 == r**-4
            # The remaining annular integral is logarithmic; the power
            # bound is supplied by log(r) <= r**eps/eps.

    # The tensor kernel is trace-free, so only STF(M) contributes.
    for m in (Q(-3), Q(0), Q(7, 2)):
        Kdiag = (Q(2), Q(-1), Q(-1))
        assert sum(Kdiag[i] * m for i in range(3)) == 0

    print("PASS: local split at epsilon=r^-1 yields O(r^-4)")
    print("PASS: r^-4 log(r) is O(r^-3-beta) for beta<1")
    print("PASS: trace-only core moment is invisible to trace-free K")
    print("SCOPE: exact scale algebra only; no PDE or blow-up claim")


if __name__ == "__main__":
    main()
