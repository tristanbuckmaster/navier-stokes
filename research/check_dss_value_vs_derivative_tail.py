#!/usr/bin/env python3
"""Exact-rational exponent check for a value/derivative tail counterexample."""
from fractions import Fraction as Q


def main():
    # For f=r^-3 sin(r), bounded trigonometric factors give these
    # coefficientwise envelopes for r>=1.
    for r in (Q(1), Q(2), Q(4), Q(8), Q(16)):
        f_bound = r**-3
        fp_bound = 3*r**-4 + r**-3
        fpp_bound = 12*r**-5 + 6*r**-4 + r**-3
        assert f_bound <= r**-3
        assert fp_bound <= 4*r**-3
        assert fpp_bound <= 19*r**-3

    # At phase points sin(r)=0, cos(r)=1 (r=2*pi*n), f'=r^-3.
    # Hence the proposed r^-4 derivative seminorm equals r and diverges.
    ratios = [r**4 * r**-3 for r in (Q(2), Q(4), Q(8), Q(16), Q(32))]
    assert ratios == [Q(2), Q(4), Q(8), Q(16), Q(32)]
    assert all(ratios[i+1] > ratios[i] for i in range(len(ratios)-1))

    print("PASS: value, first derivative, and second derivative fit O(r^-3) envelopes")
    print("PASS: normalized r^4 first-derivative seminorm is unbounded")
    print("SCOPE: kinematic counterexample only; not a PDE solution")


if __name__ == "__main__":
    main()
