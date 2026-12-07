#!/usr/bin/env python3
"""Finite-mode regressions for the exact NS-87 twisted Fourier-tail norm."""
from math import pi, sin, sqrt
import unittest


def sigma(theta, n):
    return 2.0 * sin(theta / 2.0) / (2.0 * pi * abs(n) - theta)


def exact_tail_norm_squared(theta, s, N, cutoff):
    return sum(sigma(theta, n) ** 2 * abs(n) ** (-2.0 * s)
               for n in range(-cutoff, cutoff + 1) if abs(n) > N)


def ns86_bound(theta, s, N, norm):
    return (2.0 * sin(theta / 2.0) / pi
            * sqrt(2.0 / (1.0 + 2.0 * s))
            * N ** (-s - 0.5) * norm)


class ExactTailOperatorNorm(unittest.TestCase):
    def test_exact_norm_is_below_ns86_bound(self):
        for theta in (pi / 7, pi / 3, pi):
            for s in (0.0, 0.5, 1.0, 2.0):
                for N in (1, 4, 16):
                    exact = sqrt(exact_tail_norm_squared(theta, s, N, 20000))
                    self.assertLess(exact, ns86_bound(theta, s, N, 1.0))

    def test_finite_block_extremizer_attains_operator_norm(self):
        theta, s, N, K = pi / 4, 0.75, 5, 100
        weights = {n: sigma(theta, n) * n ** (-2*s)
                   for n in range(N + 1, K + 1)}
        hnorm = sqrt(2.0 * sum(n ** (2*s) * a*a
                               for n, a in weights.items()))
        output = 2.0 * sum(sigma(theta, n) * a
                           for n, a in weights.items())
        expected = sqrt(2.0 * sum(sigma(theta, n)**2 * n**(-2*s)
                                  for n in range(N + 1, K + 1)))
        self.assertAlmostEqual(output / hnorm, expected, places=12)

    def test_asymptotic_constant(self):
        theta, s = pi / 5, 1.25
        target = sqrt(2.0) * sin(theta / 2.0) / (pi * sqrt(2*s + 1))
        ratios = []
        for N in (2000, 4000, 8000):
            norm = sqrt(exact_tail_norm_squared(theta, s, N, 500000))
            ratios.append(norm * N ** (s + 0.5) / target)
        self.assertLess(abs(ratios[-1] - 1.0), abs(ratios[0] - 1.0))
        self.assertLess(abs(ratios[-1] - 1.0), 0.01)

    def test_rotation_identity_has_zero_transverse_tail(self):
        self.assertEqual(sigma(0.0, 1), 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
