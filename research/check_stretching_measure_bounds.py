#!/usr/bin/env python3
"""Exact-rational checks for vorticity-weighted stretching-measure bounds.

This checks the scalar probability inequality and eigenbasis identity only.
It does not validate a Navier–Stokes profile or a numerical certificate.
"""
from fractions import Fraction


def measure_lower_bound(mean: Fraction, strain_upper: Fraction, threshold: Fraction) -> Fraction:
    if not threshold < mean:
        raise ValueError("threshold must be below the certified stretching mean")
    if strain_upper <= threshold:
        raise ValueError("strain upper bound must exceed the threshold")
    if mean > strain_upper:
        raise ValueError("mean cannot exceed its pointwise upper bound")
    return (mean - threshold) / (strain_upper - threshold)


# Limiting conservative case m=1/2, Lambda=1: at least half the
# vorticity-weighted mass has positive normalized stretching.
assert measure_lower_bound(Fraction(1, 2), Fraction(1), Fraction(0)) == Fraction(1, 2)
# At threshold 1/4, the same data require at least one third of the mass.
assert measure_lower_bound(Fraction(1, 2), Fraction(1), Fraction(1, 4)) == Fraction(1, 3)
# A stronger mean and smaller strain cap improve the lower fraction.
assert measure_lower_bound(Fraction(3, 5), Fraction(9, 10), Fraction(1, 4)) == Fraction(7, 13)

# Exact eigenbasis identity:
# lambda_1 - sigma_omega = (lambda_1-lambda_2)c_2^2
#                       + (lambda_1-lambda_3)c_3^2.
lam1, lam2, lam3 = Fraction(2, 3), Fraction(-1, 3), Fraction(-1, 3)
c1, c2, c3 = Fraction(3, 5), Fraction(4, 5), Fraction(0)
assert c1*c1 + c2*c2 + c3*c3 == 1
sigma = lam1*c1*c1 + lam2*c2*c2 + lam3*c3*c3
alignment_deficit = lam1 - sigma
eigen_gap_form = (lam1-lam2)*c2*c2 + (lam1-lam3)*c3*c3
assert alignment_deficit == eigen_gap_form

print("Stretching-measure and eigenalignment rational checks passed")
print("m=1/2, Lambda=1: mu(g>0) >= 1/2; mu(g>1/4) >= 1/3")
print("eigenbasis alignment-deficit identity: exact")
