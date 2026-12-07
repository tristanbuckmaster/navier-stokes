#!/usr/bin/env python3
"""Finite-mode regressions for the NS-86 Sobolev-improved Fourier tail."""
from math import pi, sin, sqrt
import unittest


def multiplier_abs(theta, n):
    return 2.0 * sin(theta / 2.0) / abs(2.0 * pi * n + theta)


def sobolev_tail_bound(theta, s, N, weighted_l2):
    return (2.0 * sin(theta / 2.0) / pi
            * sqrt(2.0 / (1.0 + 2.0 * s))
            * N ** (-s - 0.5) * weighted_l2)


def finite_tail(theta, s, N, coeffs):
    return sum(multiplier_abs(theta, n) * abs(a)
               for n, a in coeffs.items() if abs(n) > N)


class SobolevTail(unittest.TestCase):
    def test_s0_recovers_ns85_bound(self):
        theta, N = pi / 4.0, 7
        coeffs = {n: (1.0 + 0.2j) / (1.0 + abs(n))
                  for n in range(-80, 81) if n}
        norm = sqrt(sum(abs(n) ** 0 * abs(a) ** 2
                        for n, a in coeffs.items()))
        self.assertLessEqual(finite_tail(theta, 0.0, N, coeffs),
                             sobolev_tail_bound(theta, 0.0, N, norm) + 1e-12)

    def test_s1_improves_tail_rate(self):
        theta, N = pi / 3.0, 8
        coeffs = {n: (1.0 + 0.1j) / (1.0 + abs(n)) ** 2
                  for n in range(-100, 101) if n}
        norm = sqrt(sum(abs(n) ** 2 * abs(a) ** 2
                        for n, a in coeffs.items()))
        self.assertLessEqual(finite_tail(theta, 1.0, N, coeffs),
                             sobolev_tail_bound(theta, 1.0, N, norm) + 1e-12)

    def test_general_s_values(self):
        theta = pi / 5.0
        for s in (0.0, 0.25, 0.5, 1.0, 2.0):
            for N in (1, 3, 9, 20):
                coeffs = {n: (0.7 + 0.2j) / (1 + abs(n)) ** (s + 1.0)
                          for n in range(-200, 201) if n}
                norm = sqrt(sum(abs(n) ** (2*s) * abs(a) ** 2
                                for n, a in coeffs.items()))
                self.assertLessEqual(finite_tail(theta, s, N, coeffs),
                                     sobolev_tail_bound(theta, s, N, norm) + 1e-11)

    def test_block_operator_norm_has_predicted_order(self):
        theta = pi / 4.0
        for s in (0.0, 0.5, 1.0):
            ratios = []
            for N in (32, 64, 128):
                coeffs = {n: n ** (-2*s - 1.0)
                          for n in range(N + 1, 2*N + 1)}
                out = finite_tail(theta, s, N, coeffs)
                norm = sqrt(sum(n ** (2*s) * a*a
                                for n, a in coeffs.items()))
                ratios.append(out / norm * N ** (s + 0.5))
            self.assertGreater(min(ratios), 0.0)
            self.assertLess(max(ratios) / min(ratios), 2.0)

    def test_theta_zero_limit_is_zero(self):
        self.assertEqual(multiplier_abs(0.0, 3), 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
