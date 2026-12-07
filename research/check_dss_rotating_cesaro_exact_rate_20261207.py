#!/usr/bin/env python3
"""Small deterministic regression for the exact SO(3) Cesaro multiplier."""
import math
import unittest


def rotation_z(theta):
    c, s = math.cos(theta), math.sin(theta)
    return ((c, -s, 0.0), (s, c, 0.0), (0.0, 0.0, 1.0))


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def cesaro(theta, n):
    q = rotation_z(theta)
    power = tuple(tuple(float(i == j) for j in range(3)) for i in range(3))
    total = [[0.0] * 3 for _ in range(3)]
    for _ in range(n):
        for i in range(3):
            for j in range(3):
                total[i][j] += power[i][j] / n
        power = matmul(power, q)
    return tuple(tuple(row) for row in total)


class ExactCesaroRate(unittest.TestCase):
    def test_closed_form_matches_direct_matrix_sum(self):
        for theta in (0.17, 0.7, 1.2, math.pi / 2, math.pi):
            for n in (1, 2, 7, 31, 100):
                c = cesaro(theta, n)
                # The transverse 2x2 block is a complex scalar a+ib.
                a, b = c[0][0], c[1][0]
                measured = math.hypot(a - 0.0, b - 0.0)
                exact = abs(math.sin(n * theta / 2) /
                            (n * math.sin(theta / 2)))
                self.assertAlmostEqual(measured, exact, places=12)
                self.assertAlmostEqual(c[2][2], 1.0, places=12)
                self.assertAlmostEqual(c[0][2], 0.0, places=12)
                self.assertAlmostEqual(c[1][2], 0.0, places=12)

    def test_finite_order_average_is_axis_projection(self):
        theta = 2 * math.pi / 5
        c = cesaro(theta, 5)
        self.assertAlmostEqual(c[0][0], 0.0, places=12)
        self.assertAlmostEqual(c[1][1], 0.0, places=12)
        self.assertAlmostEqual(c[2][2], 1.0, places=12)
        self.assertAlmostEqual(c[0][1], 0.0, places=12)
        self.assertAlmostEqual(c[1][0], 0.0, places=12)

    def test_small_angle_bound_is_explicit(self):
        theta, n = 1e-3, 10000
        exact = abs(math.sin(n * theta / 2) /
                    (n * math.sin(theta / 2)))
        bound = 1.0 / (n * abs(math.sin(theta / 2)))
        self.assertLessEqual(exact, bound + 1e-14)


if __name__ == "__main__":
    unittest.main()
