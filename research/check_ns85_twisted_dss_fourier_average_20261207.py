#!/usr/bin/env python3
"""Finite-mode regressions for the NS-85 twisted-DSS Fourier multiplier.

These floating-point checks exercise the displayed formulas. They are not
an interval certificate, a profile computation, or a Navier-Stokes proof.
"""
from cmath import exp
from math import cos, pi, sin
import unittest


def multiplier(theta, n):
    """Co-rotating transverse v+ mode n -> laboratory one-period mean."""
    return (exp(1j * theta) - 1.0) / (1j * (theta + 2.0 * pi * n))


def multiplier_minus(theta, n):
    """The conjugate circular polarization."""
    return (exp(-1j * theta) - 1.0) / (1j * (2.0 * pi * n - theta))


def simpson_exp_integral(freq, steps=4096):
    """Simpson approximation to integral_0^1 exp(i*freq*t) dt."""
    if steps <= 0 or steps % 2:
        raise ValueError("steps must be a positive even integer")
    h = 1.0 / steps
    total = 1.0 + exp(1j * freq)
    for j in range(1, steps):
        total += (4.0 if j % 2 else 2.0) * exp(1j * freq * j * h)
    return total * h / 3.0


def finite_series_lab_mean(theta, coefficients):
    """Apply the exact-mode formula to a finite transverse Fourier series."""
    return sum(multiplier(theta, n) * value
               for n, value in coefficients.items())


def direct_finite_series_lab_mean(theta, coefficients):
    """Independently integrate the finite Fourier sum by Simpson's rule."""
    steps = 4096
    h = 1.0 / steps

    def integrand(t):
        periodic = sum(value * exp(2j * pi * n * t)
                       for n, value in coefficients.items())
        return exp(1j * theta * t) * periodic

    total = integrand(0.0) + integrand(1.0)
    for j in range(1, steps):
        total += (4.0 if j % 2 else 2.0) * integrand(j * h)
    return total * h / 3.0


class TwistedDSSFourierAverage(unittest.TestCase):
    def test_mode_multiplier_matches_direct_integral(self):
        for theta in (0.17, pi / 3.0, pi):
            for n in (-5, -2, -1, 0, 1, 3, 5):
                expected = simpson_exp_integral(theta + 2.0 * pi * n)
                self.assertLess(abs(multiplier(theta, n) - expected), 2e-7)
                expected_minus = simpson_exp_integral(2.0 * pi * n - theta)
                self.assertLess(abs(multiplier_minus(theta, n) - expected_minus),
                                2e-7)

    def test_finite_fourier_series_reconstruction(self):
        theta = pi / 3.0
        coefficients = {
            -4: 0.25 - 0.5j,
            -1: -0.75 + 0.125j,
            0: 0.4 + 0.3j,
            2: 0.125 - 0.625j,
            5: -0.2 + 0.1j,
        }
        predicted = finite_series_lab_mean(theta, coefficients)
        direct = direct_finite_series_lab_mean(theta, coefficients)
        self.assertLess(abs(predicted - direct), 2e-7)

    def test_axis_modes_are_exactly_the_zero_mode(self):
        for n in range(-8, 9):
            expected = 1.0 if n == 0 else 0.0
            observed = simpson_exp_integral(2.0 * pi * n)
            self.assertLess(abs(observed - expected), 1e-12)

    def test_transverse_multiplier_tail_bound(self):
        for theta in (0.05, pi / 7.0, pi / 2.0, pi):
            for n in range(-32, 33):
                if n == 0:
                    self.assertLessEqual(abs(multiplier(theta, n)), 1.0 + 1e-14)
                    continue
                bound = 2.0 * sin(theta / 2.0) / (pi * abs(n))
                self.assertLessEqual(abs(multiplier(theta, n)), bound + 1e-14)
                self.assertLessEqual(abs(multiplier_minus(theta, n)),
                                     bound + 1e-14)

    def test_spectral_truncation_tail_bound(self):
        theta = pi / 4.0
        coefficients = {
            n: (1.0 + 0.2j) / (1.0 + abs(n))
            for n in range(-40, 41)
        }
        cutoff = 6
        tail = sum(abs(multiplier(theta, n) * value)
                   for n, value in coefficients.items()
                   if abs(n) > cutoff)
        l2_average = sum(abs(value) ** 2
                         for value in coefficients.values()) ** 0.5
        bound = (2.0 * (2.0 ** 0.5) * sin(theta / 2.0)
                 / (pi * cutoff ** 0.5)) * l2_average
        self.assertLessEqual(tail, bound + 1e-12)

    def test_zero_co_rotating_mean_can_have_nonzero_lab_mean(self):
        theta = pi / 3.0
        # z_tilde(t)=exp(-2*pi*i*t) has zero period mean. After rotation,
        # z(t)=exp(i*(theta-2*pi)*t) has the following nonzero mean.
        predicted = multiplier(theta, -1)
        real_vector_mean = (
            sin(theta) / (theta - 2.0 * pi),
            (1.0 - cos(theta)) / (theta - 2.0 * pi),
        )
        self.assertGreater(abs(predicted), 1e-3)
        self.assertLess(abs(predicted - complex(*real_vector_mean)), 1e-12)
        self.assertGreater(abs(complex(*real_vector_mean)), 1e-3)

    def test_logarithm_branch_shift_preserves_lab_mean(self):
        theta = pi / 5.0
        k = 2
        coefficients = {
            -3: 0.2 + 0.7j,
            -1: -0.4 + 0.1j,
            0: 0.8 - 0.2j,
            4: -0.1 - 0.5j,
        }
        # Omega_k = Omega + 2*pi*k*J/P multiplies the v+ co-rotating
        # function by exp(-2*pi*i*k*t), shifting mode n to n-k.
        shifted = {n - k: value for n, value in coefficients.items()}
        old_mean = finite_series_lab_mean(theta, coefficients)
        new_mean = finite_series_lab_mean(theta + 2.0 * pi * k, shifted)
        self.assertLess(abs(old_mean - new_mean), 1e-12)

    def test_repeated_period_average_projects_transverse_rotation_to_zero(self):
        theta = 2.0 * pi / 5.0
        transverse_cesaro = sum(exp(1j * k * theta) for k in range(5)) / 5.0
        axis_cesaro = sum(1.0 for _ in range(5)) / 5.0
        self.assertLess(abs(transverse_cesaro), 1e-14)
        self.assertAlmostEqual(axis_cesaro, 1.0)

    def test_every_transverse_mode_is_nonzero_for_nontrivial_rotation(self):
        for theta in (0.01, pi / 9.0, pi / 2.0, pi):
            for n in range(-20, 21):
                self.assertGreater(abs(multiplier(theta, n)), 0.0)
                self.assertGreater(abs(multiplier_minus(theta, n)), 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
