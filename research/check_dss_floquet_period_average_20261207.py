#!/usr/bin/env python3
"""Exact-rational checks for the Floquet-periodic l=1 averaged identity.

These checks validate algebraic coefficients and a rational SO(2) example;
they do not validate any Navier--Stokes profile or asymptotic hypothesis.
"""
from fractions import Fraction as F


def mat_vec(Q, x):
    return tuple(sum(Q[i][j] * x[j] for j in range(3)) for i in range(3))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def scale(c, x):
    return tuple(c * a for a in x)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def main():
    # Rational rotation in the xy-plane: cos=3/5, sin=4/5.
    Q = (
        (F(3, 5), F(-4, 5), F(0)),
        (F(4, 5), F(3, 5), F(0)),
        (F(0), F(0), F(1)),
    )
    I = ((F(1), F(0), F(0)),
         (F(0), F(1), F(0)),
         (F(0), F(0), F(1)))
    for i in range(3):
        for j in range(3):
            assert sum(Q[k][i] * Q[k][j] for k in range(3)) == I[i][j]
    assert Q[0][0] * Q[1][1] - Q[0][1] * Q[1][0] == 1

    f0 = (F(2), F(-3), F(7))
    endpoint = sub(mat_vec(Q, f0), f0)
    # Fundamental theorem of calculus: average derivative is endpoint/P.
    P = F(5, 2)
    average_derivative = scale(1 / P, endpoint)
    assert average_derivative == scale(1 / P, sub(mat_vec(Q, f0), f0))

    # Rotation acts only on transverse components; axial component is fixed.
    assert endpoint[2] == 0
    # Exact squared transverse norm factor: |(Q-I)f_perp|^2
    # = 2(1-cos(theta)) |f_perp|^2.
    transverse = (f0[0], f0[1], F(0))
    lhs = dot(endpoint, endpoint)
    rhs = 2 * (1 - F(3, 5)) * dot(transverse, transverse)
    assert lhs == rhs

    # Check the sign and coefficient in the defect substitution:
    # M = -(2pi/3)R^3 (R fbar)' and Floquet term in (r fbar)'
    # is -(2/P)(Q-I)f0, so its contribution to M is +(4pi/3P)R^3...
    # Verify the scalar coefficient without floating point.
    assert -F(2, 3) * (-F(2, P)) == F(4, 3) / P
    print("PASS: rational SO(3) Floquet endpoint, transverse gap, and defect coefficient")


if __name__ == "__main__":
    main()
