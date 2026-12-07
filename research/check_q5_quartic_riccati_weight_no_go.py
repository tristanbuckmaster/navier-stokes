#!/usr/bin/env python3
"""Exact-rational algebra checks for the Q5 quartic-moment note.

This does not verify PDE integrations by parts or any blow-up hypothesis.
"""
from fractions import Fraction as F


def require(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)


# For f_p(x)=x^{-p}, x>0:
# 3 f f'' - 4(f')^2 = p(3-p) x^(-2p-2).
for p in (F(1, 4), F(1), F(2), F(3)):
    coefficient = p * (3 - p)
    require(coefficient >= 0, f"weight sign for p={p}")
require(F(4) * (3 - F(4)) < 0, "p>3 must fail the sufficient sign")

# Check the scalar Riccati comparison time for y'=y^2-C, y0>sqrt(C).
# The exact integral from y0 to infinity is
# (1/(2 sqrt(C))) log((y0+sqrt(C))/(y0-sqrt(C))).
# For C=1, y0=2, compare against the equivalent integral identity
# integral_2^infty dy/(y^2-1) = (1/2) log(3).
# Verify the rational partial-fraction coefficients exactly.
a, b = F(1, 2), F(-1, 2)
require(a + b == 0, "partial fractions cancel at infinity")
require(a - b == 1, "partial fractions reproduce 1/(y^2-1)")

# h=f^(-1/3): chain-rule numerator is 4(f')^2-3 f f''.
# The positivity condition makes this <=0, i.e. h concave.
for fp, fpp, f in [(F(-2), F(6), F(3)), (F(-1), F(2), F(1))]:
    numerator = 4 * fp * fp - 3 * f * fpp
    require(numerator <= 0, "concavity numerator sign under sufficient condition")

print("PASS: exact rational power-weight sign and Riccati comparison algebra")
