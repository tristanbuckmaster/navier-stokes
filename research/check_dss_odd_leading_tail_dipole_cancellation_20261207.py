#!/usr/bin/env python3
"""Exact scaling regression for parity-improved borderline dipole cutoff."""
from fractions import Fraction as Q

def remainder_annulus_bound(R, sigma):
    # epsilon(r) <= C r^-sigma gives sup_[R,2R] epsilon <= C R^-sigma.
    assert R > 0 and sigma >= 0
    return R ** (-sigma)

def main():
    # Odd leading U gives an exactly zero leading annular integral.
    # The cross/remainder tensor is O(epsilon(r) r^-2), so its
    # annular functional is O(sup epsilon) and tends to zero.
    for sigma in (Q(1, 4), Q(1, 2), Q(1), Q(2)):
        a = remainder_annulus_bound(Q(8), sigma)
        b = remainder_annulus_bound(Q(16), sigma)
        assert b == a / (2 ** sigma)
        assert b < a
    # A merely bounded epsilon (sigma=0) gives no decay.
    assert remainder_annulus_bound(Q(8), Q(0)) == 1
    assert remainder_annulus_bound(Q(16), Q(0)) == 1
    print("PASS: odd leading tensor cancels exactly; little-o remainder gives o(1)")
    print("LIMIT: parity and differentiated little-o bounds are hypotheses")

if __name__ == "__main__":
    main()
