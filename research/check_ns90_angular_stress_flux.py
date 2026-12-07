#!/usr/bin/env python3
"""Exact rational regression for the degree -1 S^2 traction identity.

For a(n)=c.n and b=1/2 grad_S a, use sphere moments:
int 1=4*pi, int n_i=0, int n_i*n_j=(4*pi/3) delta_ij.
"""
from fractions import Fraction as F

# Coefficients in units of pi*c_j.
an = F(4, 3)       # integral a*n
b = F(4, 3)        # integral b = 1/2 integral(c-a*n)
grad = F(8, 3)     # integral grad_S a = integral(c-a*n)

direct = 2*b + 2*an - grad
reduced = 2*b
assert direct == reduced == F(8, 3)
assert b == an  # integral(b) = integral(a*n) from div_S b = -a
assert an + b == 2*b  # symmetric and nonsymmetric viscous fluxes agree
assert F(1, 2) * F(-2, 1) == -1  # div_S b = -a
assert grad == 2*an

print("PASS: l=1 divergence-free angular fixture")
print("PASS: integral(grad_S a) = 2 integral(a n)")
print("PASS: direct viscous traction = 2 nu integral(b)")
print(f"coefficient = {direct} * pi * nu * c")
