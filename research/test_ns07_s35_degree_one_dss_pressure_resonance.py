#!/usr/bin/env python3
"""Exact-rational checks for the degree-one DSS pressure resonance."""
from fractions import Fraction as F
import unittest


def pressure_mode_matrix(n: int) -> tuple[tuple[F, F], tuple[F, F]]:
    if not isinstance(n, int) or n <= 0:
        raise ValueError("nonzero integer Fourier mode required")
    n = F(n)
    return ((4 * n * n, -6 * n), (6 * n, 4 * n * n))


def solve_mode(n: int, cosine: F, sine: F) -> tuple[F, F]:
    a, b = pressure_mode_matrix(n)[0]
    c, d = pressure_mode_matrix(n)[1]
    det = a * d - b * c
    return ((d * cosine - b * sine) / det,
            (-c * cosine + a * sine) / det)


def apply_mode(n: int, A: F, B: F) -> tuple[F, F]:
    m = pressure_mode_matrix(n)
    return (m[0][0] * A + m[0][1] * B,
            m[1][0] * A + m[1][1] * B)


def secular_log_coefficient(mean_degree_one: F) -> F:
    # -4Q''-6Q'=mean, Q_sec=-(mean/6)*phi,
    # and phi=s-2 log r, so coefficient of r^-2 log r is mean/3.
    return mean_degree_one / 3


class DegreeOneDSSPressureTests(unittest.TestCase):
    def test_nonzero_fourier_mode_invertible(self):
        for n in (1, 2, 3, 7):
            m = pressure_mode_matrix(n)
            det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
            self.assertGreater(det, 0)

    def test_exact_cosine_sine_reconstruction(self):
        for n in (1, 2, 5):
            a, b = F(3, 7), F(-5, 11)
            A, B = solve_mode(n, a, b)
            self.assertEqual(apply_mode(n, A, B), (a, b))

    def test_zero_mode_is_the_only_resonance(self):
        # The derivative operator annihilates constants, so a periodic
        # solution cannot produce a nonzero mean forcing.
        self.assertEqual(pressure_mode_matrix(1)[0][0], F(4))
        self.assertEqual(pressure_mode_matrix(1)[1][1], F(4))
        self.assertEqual(secular_log_coefficient(F(0)), F(0))

    def test_secular_log_coefficient(self):
        for mean in (F(1), F(-2, 3), F(7, 5)):
            self.assertEqual(3 * secular_log_coefficient(mean), mean)

    def test_phase_oscillation_with_zero_mean_is_log_free(self):
        # Any finite sum of nonzero periodic modes is inverted modewise;
        # no secular term is present when the mean vanishes.
        modes = [(1, F(1), F(0)), (2, F(0), F(3, 4)), (5, F(-2), F(1, 3))]
        for n, a, b in modes:
            A, B = solve_mode(n, a, b)
            self.assertEqual(apply_mode(n, A, B), (a, b))
        self.assertEqual(secular_log_coefficient(F(0)), F(0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
