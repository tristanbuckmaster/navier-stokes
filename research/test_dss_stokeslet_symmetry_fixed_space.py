#!/usr/bin/env python3
"""Exact rational audit of the Stokeslet mode and symmetry fixed spaces."""
from fractions import Fraction as F
from test_dss_global_pressure_dipole_nonaxisymmetric import (
    add, const, dot, mul, scale, sphere_average, var,
)


def matmul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def eye(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]


def rank(matrix):
    a = [[F(v) for v in row] for row in matrix]
    m, n = len(a), len(a[0])
    r = 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c] != 0), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        q = a[r][c]
        a[r] = [v / q for v in a[r]]
        for i in range(m):
            if i != r and a[i][c] != 0:
                q = a[i][c]
                a[i] = [a[i][j] - q * a[r][j] for j in range(n)]
        r += 1
        if r == m:
            break
    return r


def stacked_fixed_rank(generators):
    rows = []
    for R in generators:
        rows.extend([[R[i][j] - F(int(i == j)) for j in range(3)]
                     for i in range(3)])
    return rank(rows)


def stokeslet_profile(a):
    omega = [var(0), var(1), var(2)]
    A = {}
    for i in range(3):
        A = add(A, scale(omega[i], a[i]))
    V = [scale(add(const(a[i]), mul(A, omega[i])), F(1, 2))
         for i in range(3)]
    B = [scale(add(const(a[i]), scale(mul(A, omega[i]), -1)), F(1, 2))
         for i in range(3)]
    return A, B, V, omega


def check_stokeslet_moments(a):
    A, B, V, omega = stokeslet_profile(a)
    projection = tuple(
        sphere_average(add(V[i], mul(A, omega[i]))) for i in range(3)
    )
    if projection != tuple(a):
        raise ArithmeticError(f"projection moment {projection} != {a}")
    V2 = dot(V, V)
    dipole = tuple(
        -sphere_average(add(mul(omega[i], V2), scale(mul(A, B[i]), 2)))
        for i in range(3)
    )
    if dipole != (F(0), F(0), F(0)):
        raise ArithmeticError(f"Stokeslet nonlinear dipole is not zero: {dipole}")


def main():
    Rz = [[F(0), F(-1), F(0)],
          [F(1), F(0), F(0)],
          [F(0), F(0), F(1)]]
    Rx_pi = [[F(1), F(0), F(0)],
             [F(0), F(-1), F(0)],
             [F(0), F(0), F(-1)]]
    vertical_reflection = [[F(1), F(0), F(0)],
                           [F(0), F(-1), F(0)],
                           [F(0), F(0), F(1)]]

    for R in (Rz, Rx_pi, vertical_reflection):
        if matmul(transpose(R), R) != eye(3):
            raise ArithmeticError("test generator is not orthogonal")

    if stacked_fixed_rank([Rz]) != 2:
        raise ArithmeticError("a single axial rotation must leave a 1D fixed space")
    if stacked_fixed_rank([Rz, vertical_reflection]) != 2:
        raise ArithmeticError("a vertical reflection still fixes the axial Stokeslet")
    if stacked_fixed_rank([Rz, Rx_pi]) != 3:
        raise ArithmeticError("a second generator that flips the axis must kill the Stokeslet")

    check_stokeslet_moments((F(1), F(0), F(0)))
    check_stokeslet_moments((F(0), F(-2, 3), F(5, 7)))
    check_stokeslet_moments((F(1, 2), F(-3, 5), F(7, 9)))

    print("PASS: exact Stokeslet projection moment")
    print("PASS: nonlinear global pressure dipole vanishes for Stokeslet mode")
    print("PASS: axial rotation alone leaves a 1D fixed space")
    print("PASS: vertical reflection still allows axial Stokeslet")
    print("PASS: second generator flipping the axis eliminates the equality mode")


if __name__ == "__main__":
    main()
