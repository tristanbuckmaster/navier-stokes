#!/usr/bin/env python3
"""Exact-rational checks for the rotating-DSS axis-tail necessary condition."""
from fractions import Fraction as F


def matvec(a, x):
    return [sum(a[i][k] * x[k] for k in range(3)) for i in range(3)]


Q = [[F(0), F(-1), F(0)],
     [F(1), F(0), F(0)],
     [F(0), F(0), F(1)]]
I = [[F(i == j) for j in range(3)] for i in range(3)]

def fixed(v):
    qv = matvec(Q, v)
    return all(qv[i] == v[i] for i in range(3))

# For this exact quarter-turn, the fixed subspace is precisely span(e_3).
assert fixed([F(0), F(0), F(7)])
assert not fixed([F(1), F(0), F(7)])
assert not fixed([F(0), F(-2), F(7)])
assert not fixed([F(1), F(-2), F(0)])

# Directly check the leading-order implication: r*(Q-I)*(a/r) is
# constant and can tend to zero only when (Q-I)a=0.
for a in ([F(0), F(0), F(7)], [F(1), F(0), F(7)]):
    qa = matvec(Q, a)
    leading_defect = [qa[i] - a[i] for i in range(3)]
    if fixed(a):
        assert leading_defect == [F(0), F(0), F(0)]
    else:
        assert any(leading_defect)

print("PASS: exact fixed-space test; transverse r^-1 dipoles violate the necessary condition")
