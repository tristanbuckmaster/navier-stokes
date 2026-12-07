#!/usr/bin/env python3
"""Exact-rational regression for the rotation-twisted DSS moment telescoping law.

This checks only the finite-dimensional orthogonal monodromy algebra, not a
Navier--Stokes profile or the analytic angular integrations.
"""
from fractions import Fraction as Q


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3))
             for j in range(3)] for i in range(3)]


def matvec(a, x):
    return [sum(a[i][j] * x[j] for j in range(3)) for i in range(3)]


def matsub(a, b):
    return [[a[i][j] - b[i][j] for j in range(3)] for i in range(3)]


def vecsub(a, b):
    return [x - y for x, y in zip(a, b)]


def norm2(x):
    return sum(v * v for v in x)


def transpose(a):
    return [[a[j][i] for j in range(3)] for i in range(3)]


def main():
    identity = [[Q(int(i == j)) for j in range(3)] for i in range(3)]
    # Exact rational rotation about the third axis: 3-4-5 Pythagorean triple.
    rotation = [
        [Q(3,  5), Q(-4, 5), Q(0)],
        [Q(4,  5), Q( 3, 5), Q(0)],
        [Q(0),     Q(0),     Q(1)],
    ]
    mean = [Q(2, 7), Q(-3, 11), Q(5, 13)]
    assert matmul(transpose(rotation), rotation) == identity

    one_period_increment = matvec(matsub(rotation, identity), mean)
    for periods in range(1, 41):
        power = identity
        accumulated = [Q(0), Q(0), Q(0)]
        for _ in range(periods):
            accumulated = [
                x + y for x, y in zip(
                    accumulated, matvec(power, one_period_increment)
                )
            ]
            power = matmul(rotation, power)

        expected = vecsub(matvec(power, mean), mean)
        assert accumulated == expected, f"telescoping failed at N={periods}"
        assert norm2(expected) <= 4 * norm2(mean), (
            f"orthogonal bound failed at N={periods}"
        )

    print("PASS: exact rational rotation-twisted telescoping for N=1..40")
    print("PASS: squared Cesaro numerator bound ||(R^N-I)m||^2 <= 4||m||^2")


if __name__ == "__main__":
    main()
