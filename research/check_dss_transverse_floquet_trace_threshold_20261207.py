#!/usr/bin/env python3
"""Exact rational regression for the transverse rotating-DSS trace threshold."""
from fractions import Fraction as F


def mat_vec(c, s, v):
    x, y = v
    return (c*x - s*y - x, s*x + c*y - y)


def norm2(v):
    return v[0]*v[0] + v[1]*v[1]


def check_rotation(c, s, v):
    assert c*c + s*s == 1
    qv = mat_vec(c, s, v)
    lhs = norm2(qv)
    rhs = 2*(1-c)*norm2(v)
    assert lhs == rhs


def trace_power(beta, R):
    # The exact geometric factor R^3 * R^(-beta) for integer beta.
    return F(R**3, R**beta)


def main():
    rotations = [
        (F(3, 5), F(4, 5)),
        (F(5, 13), F(12, 13)),
        (F(0), F(1)),
        (F(-3, 5), F(4, 5)),
    ]
    vectors = [(F(1), F(0)), (F(2, 3), F(-5, 7)), (F(-4), F(9))]
    for c, s in rotations:
        for v in vectors:
            check_rotation(c, s, v)

    # For power-law transverse tails, classify the trace factor exactly.
    assert trace_power(2, 10) == 10       # grows
    assert trace_power(3, 10) == 1        # constant
    assert trace_power(4, 10) == F(1, 10) # decays
    assert trace_power(5, 10) == F(1, 100)
    print("PASS: exact SO(2) singular-value identity and beta=3 trace threshold")


if __name__ == "__main__":
    main()
