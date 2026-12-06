#!/usr/bin/env python3
"""Exact-rational checks for the moving-annulus signal-margin exponents."""
from fractions import Fraction


def residual_to_signal_exponent(beta: Fraction) -> Fraction:
    # H R0^(1-beta) divided by the signal c_* R0^(-1/2).
    return Fraction(3, 2) - beta


def is_asymptotically_small(beta: Fraction) -> bool:
    return residual_to_signal_exponent(beta) < 0


def main() -> None:
    assert residual_to_signal_exponent(Fraction(3, 2)) == 0
    assert not is_asymptotically_small(Fraction(3, 2))
    assert residual_to_signal_exponent(Fraction(7, 4)) == Fraction(-1, 4)
    assert is_asymptotically_small(Fraction(7, 4))
    assert residual_to_signal_exponent(Fraction(2, 1)) == Fraction(-1, 2)
    assert is_asymptotically_small(Fraction(2, 1))
    # The non-residual terms in the margin condition are B R0^-1/2
    # and D R0^-1 relative to the signal; both vanish as R0 -> infinity.
    print("PASS: exact beta=3/2, 7/4, 2 signal-margin exponents")


if __name__ == "__main__":
    main()
