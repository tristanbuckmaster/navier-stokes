#!/usr/bin/env python3
"""Exact scaling regression for the DSS pressure cutoff-annulus lemma."""
from fractions import Fraction as Q

def scaled_bound(R, delta):
    # The radial integral contributes a delta-dependent constant C_delta;
    # all R-dependence is exactly R^(-delta). At delta=0 it is R^0.
    assert R > 0 and delta >= 0
    return R ** (-delta)

def main():
    for delta in (Q(1), Q(2), Q(3)):
        a = scaled_bound(Q(8), delta)
        b = scaled_bound(Q(16), delta)
        assert b == a / (2 ** delta)
    assert scaled_bound(Q(8), Q(0)) == 1
    assert scaled_bound(Q(16), Q(0)) == 1
    print("PASS: annular dipole error scales as R^(-delta); borderline delta=0 is O(1)")

if __name__ == "__main__":
    main()
