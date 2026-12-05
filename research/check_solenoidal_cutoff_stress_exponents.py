#!/usr/bin/env python3
"""Exact rational exponent audit for the solenoidal-cutoff stress estimate."""
from fractions import Fraction as F

# Assumed scaling exponents:
# ||B||_2 ~ R^(1/2), ||grad B||_2 ~ R^(-1/2),
# ||U||_infinity ~ R^(-1).
b2 = F(1, 2)
grad_b2 = F(-1, 2)
u_inf = F(-1, 1)

# Sobolev: ||B||_6 <= C ||grad B||_2.
b6 = grad_b2
# Interpolation: ||B||_4 <= ||B||_2^(1/4) ||B||_6^(3/4).
b4 = b2 / 4 + 3 * b6 / 4
assert b4 == F(-1, 4), b4

u_b = u_inf + b2
bb = 2 * b4
tail_stress = F(-1, 2)  # sqrt(integral_R^infinity r^(-2) dr)

assert u_b == F(-1, 2), u_b
assert bb == F(-1, 2), bb
assert tail_stress == F(-1, 2)
assert max(u_b, bb, tail_stress) == F(-1, 2)

print("PASS: exact exponents; all nonlinear stress errors are O(R^-1/2)")
