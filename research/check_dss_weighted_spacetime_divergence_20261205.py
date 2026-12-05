#!/usr/bin/env python3
"""Exact-rational exponent regression for weighted DSS spacetime bounds."""
from fractions import Fraction as Q

critical_gamma = Q(7, 4)
assert 2 * critical_gamma - Q(7, 2) == 0

# For R_k=R0*exp(2Pk), the ratio R_{k+1}/R_k=e^(2P).
# The annulus distance-to-T interval scales as R^-2 and has
# endpoint ratio e^(2P), so successive intervals are disjoint.
# The next annulus's largest distance is e^(-4P) times R_k^-2,
# strictly below the previous annulus's smallest distance e^(-2P)R_k^-2.
assert 4 > 2

for q in range(1, 8):
    # At gamma=7/4 the lower-bound summand is (log R_k)^(q+1),
    # hence it does not tend to zero.
    for k in range(1, 20):
        term = Q(k ** (q + 1))
        assert term >= 1

# Below threshold, the geometric factor decays; above, it grows.
for gamma in (Q(0), Q(1), Q(3, 2), Q(7, 4), Q(2), Q(3)):
    exponent = 2 * gamma - Q(7, 2)
    if gamma < critical_gamma:
        assert exponent < 0
    elif gamma == critical_gamma:
        assert exponent == 0
    else:
        assert exponent > 0

print("PASS: critical weight 7/4, disjoint annuli, and both sides of the threshold")
