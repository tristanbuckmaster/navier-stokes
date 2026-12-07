#!/usr/bin/env python3
"""Exact-rational regression for rotation-twisted DSS vector-mean constraints.

Checks only the finite-dimensional monodromy fixed-subspace algebra. It does
not verify a Navier--Stokes profile or the angular integrations by parts.
"""
from fractions import Fraction as Q


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3))
             for j in range(3)] for i in range(3)]


def matvec(a, x):
    return [sum(a[i][j] * x[j] for j in range(3)) for i in range(3)]


def matsub(a, b):
    return [[a[i][j] - b[i][j] for j in range(3)] for i in range(3)]


def main():
    identity = [[Q(int(i == j)) for j in range(3)] for i in range(3)]
    rz = [
        [Q(3, 5), Q(-4, 5), Q(0)],
        [Q(4, 5), Q( 3, 5), Q(0)],
        [Q(0),    Q(0),     Q(1)],
    ]
    rx = [
        [Q(1), Q(0),    Q(0)],
        [Q(0), Q(3, 5), Q(-4, 5)],
        [Q(0), Q(4, 5), Q( 3, 5)],
    ]

    for rotation in (rz, rx):
        assert matmul([[rotation[j][i] for j in range(3)]
                       for i in range(3)], rotation) == identity

    # Rz m = m forces m to lie on the z axis.
    for m in ([Q(0), Q(0), Q(7, 3)], [Q(0), Q(0), Q(-2, 9)]):
        assert matvec(rz, m) == m
    assert matvec(matsub(rz, identity), [Q(1), Q(0), Q(0)]) != [Q(0)] * 3
    assert matvec(matsub(rz, identity), [Q(0), Q(1), Q(0)]) != [Q(0)] * 3

    # A vector fixed by both nonparallel-axis rotations must be zero.
    for m in ([Q(1), Q(0), Q(0)], [Q(0), Q(1), Q(0)],
              [Q(0), Q(0), Q(1)], [Q(2, 7), Q(-3, 5), Q(4, 9)]):
        if matvec(rz, m) == m and matvec(rx, m) == m:
            assert m == [Q(0), Q(0), Q(0)]

    print("PASS: exact rational orthogonality for two nontrivial rotations")
    print("PASS: single-axis fixed space and nonparallel-axis intersection")


if __name__ == "__main__":
    main()
