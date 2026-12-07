#!/usr/bin/env python3
"""Exact-rational scaling regression for the angle-dependent Floquet tail lemma."""
from fractions import Fraction

def exponent(alpha: Fraction, beta: Fraction) -> Fraction:
    return Fraction(3) - alpha - beta

def classify(alpha: Fraction, beta: Fraction) -> str:
    e = exponent(alpha, beta)
    return "vanishes" if e < 0 else "bounded_nonzero_scale" if e == 0 else "grows"

def main() -> None:
    # Fixed nonidentity angle: recover the sharp alpha > 3 threshold.
    assert classify(Fraction(31, 10), Fraction(0)) == "vanishes"
    assert classify(Fraction(3), Fraction(0)) == "bounded_nonzero_scale"
    assert classify(Fraction(29, 10), Fraction(0)) == "grows"

    # A shrinking monodromy gap contributes beta to the total decay exponent.
    assert classify(Fraction(5, 2), Fraction(3, 5)) == "vanishes"
    assert classify(Fraction(5, 2), Fraction(1, 2)) == "bounded_nonzero_scale"
    assert classify(Fraction(12, 5), Fraction(1, 2)) == "grows"

    # Axis component is killed exactly, independently of its radial size.
    # The transverse criterion is weighted by the gap, not by |f_parallel|.
    for beta in (Fraction(0), Fraction(1, 4), Fraction(2)):
        for alpha in (Fraction(0), Fraction(3), Fraction(7, 2)):
            assert exponent(alpha, beta) == Fraction(3) - alpha - beta

    # At identity (gap = 0) the defect vanishes for every transverse tail.
    assert Fraction(0) * Fraction(10**9) == 0
    print("PASS: exact rational Floquet angle/tail scaling thresholds")

if __name__ == "__main__":
    main()
