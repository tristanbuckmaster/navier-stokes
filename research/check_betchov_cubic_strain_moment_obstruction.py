#!/usr/bin/env python3
"""Exact-rational checks for the Betchov cubic-strain obstruction."""
from fractions import Fraction as F
from itertools import product
import random


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3))
             for j in range(3)] for i in range(3)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def trace(a):
    return sum(a[i][i] for i in range(3))


def cube_trace(a):
    return trace(matmul(matmul(a, a), a))


def square_trace(a):
    return trace(matmul(a, a))


def mean(values):
    return sum(values, F(0)) / len(values)


def check_betchov_matrix_algebra(samples=2000):
    rng = random.Random(20261205)
    for _ in range(samples):
        a = [[F(rng.randint(-5, 5), rng.randint(1, 5))
              for _ in range(3)] for _ in range(3)]
        a[2][2] = -a[0][0] - a[1][1]
        s = [[(a[i][j] + a[j][i]) / 2 for j in range(3)]
             for i in range(3)]
        omega = (
            a[2][1] - a[1][2],
            a[0][2] - a[2][0],
            a[1][0] - a[0][1],
        )
        s_omega = [sum(s[i][j] * omega[j] for j in range(3))
                   for i in range(3)]
        omega_s_omega = sum(omega[i] * s_omega[i] for i in range(3))
        assert trace(s) == 0
        assert cube_trace(a) == cube_trace(s) + F(3, 4) * omega_s_omega
        assert 6 * cube_trace(s) ** 2 <= square_trace(s) ** 3

    # Equality in the trace-free symmetric cubic inequality.
    s = [[F(2), F(0), F(0)],
         [F(0), F(-1), F(0)],
         [F(0), F(0), F(-1)]]
    assert 6 * cube_trace(s) ** 2 == square_trace(s) ** 3
    return samples


def check_time_average_bound():
    # Every entry is a rational square, so all 3/2 powers remain rational.
    values = (F(0), F(1, 16), F(1, 4), F(1))
    roots = {
        F(0): F(0),
        F(1, 16): F(1, 4),
        F(1, 4): F(1, 2),
        F(1): F(1),
    }
    checked = 0
    for x in product(values, repeat=3):
        b = mean([v * v for v in x])
        sx = [roots[v] for v in x]
        for y in product(values, repeat=3):
            a = mean([v * v for v in y])
            sy = [roots[v] for v in y]
            moment = mean([sx[i] ** 3 * sy[i] ** 3 for i in range(3)])
            assert moment ** 4 <= b * a ** 3
            assert moment ** 4 <= b ** 3 * a
            checked += 1
    assert checked == 4 ** 6
    return checked


def check_sharp_time_distributions():
    # b >= a: x=1, y=1/4 on mass b=3/4; zero outside.
    b, a, moment = F(3, 4), F(3, 64), F(3, 32)
    assert moment ** 4 == b * a ** 3
    assert moment ** 4 <= b ** 3 * a

    # a >= b: y=1, x=1/4 on mass a=3/4; zero outside.
    a, b, moment = F(3, 4), F(3, 64), F(3, 32)
    assert moment ** 4 == b ** 3 * a
    assert moment ** 4 <= b * a ** 3


def check_constant_and_universal_product_bound():
    old_coefficient = F(9, 4)  # multiplies sqrt(3) * pi^2
    new_coefficient = F(81, 32)
    assert new_coefficient / old_coefficient == F(9, 8)

    # Equality in nu^2 r + nu/2 + 1/(16 r) >= nu at r=1/(4 nu).
    nu, r = F(2, 3), F(3, 8)
    expression = nu * nu * r + nu / 2 + F(1, 16) / r
    assert expression == nu


def check_peak_strain_eigenvalue_bound():
    checked = 0
    for first, second in product(range(-5, 6), repeat=2):
        eigenvalues = (F(first), F(second), F(-first - second))
        peak = max(eigenvalues)
        assert sum(value * value for value in eigenvalues) <= 6 * peak * peak
        checked += 1
    extremal = (F(1), F(1), F(-2))
    peak = max(extremal)
    assert sum(value * value for value in extremal) == 6 * peak * peak

    for nu in (F(1, 2), F(2, 3), F(1)):
        for ratio in (F(1, 16), F(1, 4), F(1), F(4)):
            peak_lower_bound = F(3, 2) * (nu * ratio + F(1, 4))
            assert peak_lower_bound > F(3, 8)
    return checked


def main():
    matrices = check_betchov_matrix_algebra()
    averages = check_time_average_bound()
    strain_cases = check_peak_strain_eigenvalue_bound()
    check_sharp_time_distributions()
    check_constant_and_universal_product_bound()
    print(
        "PASS: "
        f"{matrices} exact-rational trace-free matrices; "
        f"{averages} exact-rational time-average pairs; "
        f"{strain_cases} trace-free eigenvalue triples; "
        "sharp extremizers and universal product bound"
    )


if __name__ == "__main__":
    main()
