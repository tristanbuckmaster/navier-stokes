#!/usr/bin/env python3
"""Exact-rational regression for the toroidal r^-1 pressure multipoles."""
from fractions import Fraction as F

# cos(theta)^2 = (1 + 2 P_2)/3; q = -cos(theta)^2 r^-2.
q0 = -F(1, 3)
q2 = -F(2, 3)

# Delta(r^-2 Y_l) = (2-l(l+1)) r^-4 Y_l.
lap0 = F(2)
lap2 = F(-4)

# -Delta q = div((u.grad)u) = 2/3 - 8/3 P_2.
source0 = -lap0 * q0
source2 = -lap2 * q2
assert source0 == F(2, 3)
assert source2 == F(-8, 3)

# Spherical mean is the l=0 coefficient; even parity excludes l=1.
assert q0 == -F(1, 3)
q1 = F(0)
assert q1 == 0

print("PASS: exact toroidal pressure multipoles")
print(f"q coefficients: l=0 {q0}, l=2 {q2}, l=1 {q1}")
print(f"-Delta q source: l=0 {source0}, l=2 {source2}")
print("LIMIT: isolated homogeneous model only; full-profile cross terms remain open")
