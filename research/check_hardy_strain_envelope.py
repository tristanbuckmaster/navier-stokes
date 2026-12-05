#!/usr/bin/env python3
"""Exact-rational regression for the Hardy-enhanced weighted-strain envelope.

This verifies the scalar optimization and ratio-bracket algebra only. It does
not verify the Navier–Stokes enstrophy identity or a candidate profile.
"""
from fractions import Fraction


def weighted_strain_floor(x: Fraction) -> Fraction:
    if x <= 0:
        raise ValueError("B^2/A^2 must be positive for a nonzero profile")
    return Fraction(1, 4) + max(x, Fraction(1, 16) / x)


def ratio_bracket(lambda_upper: Fraction):
    a = lambda_upper - Fraction(1, 4)
    if a < Fraction(1, 4):
        return None
    return Fraction(1, 16) / a, a


assert weighted_strain_floor(Fraction(1, 4)) == Fraction(1, 2)
for x in (
    Fraction(1, 1000),
    Fraction(1, 16),
    Fraction(1, 4),
    Fraction(1, 2),
    Fraction(1),
    Fraction(1000),
):
    assert weighted_strain_floor(x) >= Fraction(1, 2)

assert ratio_bracket(Fraction(1, 2)) == (
    Fraction(1, 4),
    Fraction(1, 4),
)
assert ratio_bracket(Fraction(1, 4)) is None
assert ratio_bracket(Fraction(1, 1)) == (
    Fraction(1, 12),
    Fraction(3, 4),
)

print("Hardy weighted-strain envelope: exact rational checks passed")
print("minimum Lambda = 1/2 at B^2/A^2 = 1/4")
print("Lambda_upper=1 gives B^2/A^2 in [1/12, 3/4]")
