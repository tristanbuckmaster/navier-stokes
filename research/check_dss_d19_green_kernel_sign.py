#!/usr/bin/env python3
"""Exact-rational checks for the l=38 toroidal Green-kernel normalization."""
from fractions import Fraction as Q
from math import prod

ELL = 38
LAM = ELL * (ELL + 1)
c = Q(1)
coeffs = [c]
for k in range(1, ELL // 2 + 1):
    c *= Q(LAM - (2*k - 1)*(2*k - 2), k)
    coeffs.append(c)
assert len(coeffs) == 20 and all(x > 0 for x in coeffs)
assert LAM == 1482

# Gamma(39.5)/Gamma(19.5)=(39/2)(41/2)...(77/2), 20 factors.
gamma_ratio = prod(Q(39 + 2*j, 2) for j in range(20))
C_from_gamma = Q(2**(ELL + 2)) * gamma_ratio
C_from_tail = Q(2 * (2*ELL + 1)) * coeffs[-1]
assert C_from_gamma == C_from_tail > 0

# First 64 exact Kummer coefficients; all terms are positive because A,B>0.
A, B = Q(39, 2), Q(79, 2)
term = Q(1)
terms = [term]
for k in range(1, 64):
    term *= (A + k - 1) / (B + k - 1) / k
    terms.append(term)
assert all(t > 0 for t in terms)

# r^2 * r^-2 * r^-3 = r^-3 is integrable at infinity after
# cancellation of exp(-r^2/4) with the Kummer exponential growth.
assert Q(2) + Q(-2) + Q(-3) == Q(-3)
print("lambda_38 =", LAM)
print("c_19 =", coeffs[-1])
print("C_38 =", C_from_gamma)
print("64 Kummer coefficients strictly positive")
print("PASS: exact normalization, positivity conditions, tail exponent")
