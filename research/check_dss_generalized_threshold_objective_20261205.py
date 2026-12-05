#!/usr/bin/env python3
"""Exact-rational regression for generalized threshold objective."""
from fractions import Fraction as Q

# For each positive integer pair, theta*=a/(a+b) maximizes
# theta**a * (1-theta)**b. Compare against rational grid points.
for a in range(1, 9):
    for b in range(1, 9):
        theta_star = Q(a, a + b)
        optimum = theta_star**a * (1-theta_star)**b
        assert 0 < theta_star < 1
        for k in range(1, 1000):
            theta = Q(k, 1000)
            value = theta**a * (1-theta)**b
            assert value <= optimum, (a, b, theta, value, optimum)

# Symmetric case recovers the previous half-threshold optimum.
assert Q(1, 2)**1 * Q(1, 2)**1 == Q(1, 4)
assert Q(1, 2) == Q(1, 1 + 1)
# Asymmetric examples: amplitude-squared x measure and amplitude x measure^2.
assert Q(2, 3) == Q(2, 2 + 1)
assert Q(1, 3) == Q(1, 1 + 2)

print("PASS: 64 exponent pairs; 999 exact rational comparisons each; symmetric and asymmetric optimizers")

# Physical local-L3 amplitude A=alpha^(1/3): objective A^p |E|^q
# has alpha exponent a=p/3 and optimal theta=p/(p+3q).
for p in range(1, 5):
    for q in range(1, 5):
        theta_star = Q(p, p + 3*q)
        a = Q(p, 3)
        optimum = theta_star**a * (1-theta_star)**q
        for k in range(1, 1000):
            theta = Q(k, 1000)
            assert theta**a * (1-theta)**q <= optimum
assert Q(3, 3 + 3) == Q(1, 2)  # cube-amplitude x measure
assert Q(1, 1 + 3) == Q(1, 4)  # amplitude x measure
