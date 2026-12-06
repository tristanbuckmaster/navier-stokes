#!/usr/bin/env python3
"""Exact-rational regression checks for local similarity-gradient scaling."""
from fractions import Fraction


def exponent(p: Fraction) -> Fraction:
    return Fraction(-1) + Fraction(3, 2) / p


def main() -> None:
    assert exponent(Fraction(1)) == Fraction(1, 2)
    assert exponent(Fraction(3, 2)) == 0
    assert exponent(Fraction(2)) == Fraction(-1, 4)
    assert exponent(Fraction(3)) == Fraction(-1, 2)
    # The p=2 rate squared is integrable in time near tau=0.
    assert 2 * (-exponent(Fraction(2))) == Fraction(1, 2)
    # Reverse-triangle lower bound with an error at most half the signal.
    c0 = Fraction(7, 5)
    err = c0 / 2
    assert c0 - err == c0 / 2
    assert c0 / 2 > 0
    print("PASS: exact scaling exponents, threshold, and local lower-bound constants")


if __name__ == "__main__":
    main()
