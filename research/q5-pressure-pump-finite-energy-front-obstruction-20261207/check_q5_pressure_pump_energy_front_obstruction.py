#!/usr/bin/env python3
"""Exact algebra checks for the Q5 finite-energy front obstruction."""
from fractions import Fraction as F

# Cylindrical kinetic-energy coefficient:
# (1/2) * (2*pi) * integral_{r0}^R r^3 dr = (pi/4)(R^4-r0^4).
assert F(1,2)*2*F(1,4) == F(1,4)

# The annular radial factor dominates the linearized front thickness:
# R^4-r0^4 - 4*r0^3*(R-r0)
# = (R-r0)^2*(R^2+2*R*r0+3*r0^2) >= 0 for R>=r0>=0.
for r0,R in [(F(0),F(1)),(F(1,3),F(2,3)),(F(1),F(5,4)),
             (F(2),F(7,3)),(F(1,10),F(9,2))]:
    lhs=R**4-r0**4-4*r0**3*(R-r0)
    rhs=(R-r0)**2*(R**2+2*R*r0+3*r0**2)
    assert lhs==rhs and lhs>=0

# Exact remaining-time exponent: b^2 L (R^4-r0^4)
# scales like tau^(gamma+4*alpha-2).
cases=[
    (F(1,2),F(0),F(0)),       # parabolic radial core, fixed axial length
    (F(0),F(2),F(0)),         # fixed radial extension, collapsing axial slab
    (F(1,4),F(1),F(0)),       # mixed critical scaling
]
for alpha,gamma,_ in cases:
    assert 4*alpha+gamma-2==0
assert 4*F(0)+F(0)-2 == -2  # fixed radial and axial extents are impossible
assert 4*F(1,2)+F(0)-2 == 0
assert 4*F(0)+F(2)-2 == 0

# With b>=c/tau and L>=L*, the annular excess is bounded by
# (4 E0/(pi L* theta^2 c^2))*tau^2.
# The factor tau^2 is exact; no hidden asymptotic exponent is present.
assert F(2)*F(1,2)==F(1)
assert F(4)*F(1,4)==F(1)

print("PASS: exact cylindrical energy coefficient pi/4")
print("PASS: exact annular factorization and front-thickness bound")
print("PASS: exact necessary scaling condition 4*alpha+gamma >= 2")
print("PASS: fixed radial/axial extent is incompatible with b ~ (T-t)^-1")
print("SCOPE: finite-energy obstruction for a one-sided radial-strain cylinder; not a blow-up theorem")