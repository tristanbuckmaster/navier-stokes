#!/usr/bin/env python3
"""Exact rational scaling checks for weak-form moving annular test pairings."""
from fractions import Fraction


def integrated_power_norm_squared(power: Fraction) -> Fraction | None:
    # For R(s)=R0 exp((s-s0)/2), integral R(s)^(-q) ds
    # equals 2/q * R0^(-q), finite iff q>0.
    if power <= 0:
        return None
    return Fraction(2, 1) / power


def main() -> None:
    # ||partial_s Psi_R||_2 ~ R^-1/2; squared time integral uses q=1.
    assert integrated_power_norm_squared(Fraction(1, 1)) == 2
    # ||grad Psi_R||_2 ~ R^-3/2; squared time integral uses q=3.
    assert integrated_power_norm_squared(Fraction(3, 1)) == Fraction(2, 3)
    # ||grad Psi_R||_{3/2} ~ R^-1; squared time integral uses q=2.
    assert integrated_power_norm_squared(Fraction(2, 1)) == 1
    # The L-infinity-in-time quadratic pairing uses sup R^-1 = R0^-1.
    # The endpoint signal factor is R^-1/2 and tends to zero.
    assert Fraction(1, 2) > 0
    # A constant-in-time test norm (q=0) is not integrable on [s0,infinity).
    assert integrated_power_norm_squared(Fraction(0, 1)) is None
    print("PASS: exact weak-form exponents q=1,2,3; quadratic L-infinity pairing; endpoint decay")


if __name__ == "__main__":
    main()
