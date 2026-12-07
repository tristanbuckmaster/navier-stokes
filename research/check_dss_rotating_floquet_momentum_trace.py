#!/usr/bin/env python3
"""Exact-rational regression for rotating-DSS degree-one Floquet algebra."""
from fractions import Fraction as F


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)]
            for i in range(3)]


def matvec(a, x):
    return [sum(a[i][k] * x[k] for k in range(3)) for i in range(3)]


I = [[F(i == j) for j in range(3)] for i in range(3)]
# Exact 90-degree rotation around e_3.
Q = [[F(0), F(-1), F(0)],
     [F(1), F(0), F(0)],
     [F(0), F(0), F(1)]]
f0 = [F(2), F(-3), F(5)]

power = I
orbit_sum = [[F(0) for _ in range(3)] for _ in range(3)]
for _ in range(4):
    for i in range(3):
        for j in range(3):
            orbit_sum[i][j] += power[i][j]
    power = matmul(power, Q)

assert power == I, "Q must have exact order four"
assert orbit_sum == [[F(0), F(0), F(0)],
                     [F(0), F(0), F(0)],
                     [F(0), F(0), F(4)]], "four-period sum must be axis projection"

# One-period integration has a nonzero Floquet boundary term (Q-I) f(0).
qf = matvec(Q, f0)
boundary_defect = [qf[i] - f0[i] for i in range(3)]
assert boundary_defect == [F(1), F(5), F(0)]

# Laboratory-frame four-period average erases the transverse components.
projected = [v / F(4) for v in matvec(orbit_sum, f0)]
assert projected == [F(0), F(0), F(5)]

print("PASS: exact quarter-turn monodromy, nonzero one-period defect, "
      "and four-period projection onto the rotation axis")
