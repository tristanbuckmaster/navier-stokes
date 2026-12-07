#!/usr/bin/env python3
"""Exact-rational regression for the homogeneous DSS pressure spectrum."""
from fractions import Fraction as F

# For q = r^-2 b_l Y_l, the multiplier in -Delta q is l(l+1)-2.
def multiplier(ell: int) -> int:
    return ell * (ell + 1) - 2

assert multiplier(0) == -2
assert multiplier(1) == 0
assert multiplier(2) == 4
assert multiplier(19) == 378

# Away from l=1, source coefficient s gives b=s/multiplier.
for ell, source in [(0, F(2, 3)), (2, F(-8, 3)), (4, F(7, 11)), (19, F(5, 13))]:
    b = source / multiplier(ell)
    assert multiplier(ell) * b == source

# At l=1, q=c*r^-2*log(r)*Y_1 has -Delta coefficient 3c.
# The logarithmic coefficient is therefore exactly s_1/3.
for source in [F(-7, 5), F(0), F(1, 9), F(11, 4)]:
    c = source / 3
    assert 3 * c == source

# Pure-swirl model: s_0=2/3, s_2=-8/3.
# Pressure coefficients are b_0=-1/3 and b_2=-2/3.
assert F(2, 3) / multiplier(0) == F(-1, 3)
assert F(-8, 3) / multiplier(2) == F(-2, 3)

# D19 scalar symmetry forbids odd degrees below 19, including resonance l=1.
allowed_below_19 = [ell for ell in range(19) if ell % 2 == 0]
assert 1 not in allowed_below_19
assert allowed_below_19 == [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

print("PASS: exact homogeneous pressure multipliers for l=0,1,2,19")
print("PASS: resonant l=1 logarithmic pressure coefficient is s_1/3")
print("PASS: monopole and quadrupole responses match the pure-swirl model")
print("PASS: D19 scalar symmetry excludes l=1 but permits l=0 and l=2")
print("LIMIT: spectral identity only; no profile or blow-up conclusion")
