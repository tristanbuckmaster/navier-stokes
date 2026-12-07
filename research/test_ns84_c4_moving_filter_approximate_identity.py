#!/usr/bin/env python3
"""Exact-rational regressions for the C4 moving-filter cutoff in NS-84.

These tests verify cutoff algebra and moving-symbol bounds. The L1 Fourier
kernel and strong-Lp approximate-identity theorem are proved analytically in
NS-84_C4_MOVING_FILTER_APPROXIMATE_IDENTITY_20261207.md.
"""
from fractions import Fraction as F
import unittest


# Coefficients in ascending powers of z=rho-1.
TRANSITION = [
    F(1), F(0), F(0), F(0), F(0),
    F(-126), F(420), F(-540), F(315), F(-70),
]


def derivative_coefficients(coefficients, order=1):
    result = list(coefficients)
    for _ in range(order):
        result = [F(i) * result[i] for i in range(1, len(result))]
    return result or [F(0)]


def evaluate(coefficients, x):
    total = F(0)
    for coefficient in reversed(coefficients):
        total = total * x + coefficient
    return total


def transition_derivative(z, order=0):
    return evaluate(derivative_coefficients(TRANSITION, order), z)


def chi4(rho):
    if rho <= 1:
        return F(1)
    if rho >= 2:
        return F(0)
    return transition_derivative(rho - 1, 0)


def chi4_prime(rho):
    if rho <= 1 or rho >= 2:
        return F(0)
    z = rho - 1
    return -F(630) * z**4 * (1 - z)**4


def moving_filter_rate(rho, tau):
    if tau <= 0:
        raise ValueError("tau must be positive")
    return -rho * chi4_prime(rho) / (2 * tau)


class C4MovingFilterApproximateIdentityTests(unittest.TestCase):
    def test_transition_matches_constant_pieces_through_order_four(self):
        self.assertEqual(chi4(F(1)), F(1))
        self.assertEqual(chi4(F(2)), F(0))
        for order in range(1, 5):
            self.assertEqual(transition_derivative(F(0), order), F(0))
            self.assertEqual(transition_derivative(F(1), order), F(0))

    def test_factored_derivative_and_monotone_range(self):
        for j in range(65):
            z = F(j, 64)
            rho = 1 + z
            derivative = transition_derivative(z, 1)
            self.assertEqual(derivative, -F(630) * z**4 * (1 - z)**4)
            self.assertLessEqual(derivative, F(0))
            value = chi4(rho)
            self.assertGreaterEqual(value, F(0))
            self.assertLessEqual(value, F(1))
        self.assertEqual(chi4(F(1)), F(1))
        self.assertEqual(chi4(F(2)), F(0))

    def test_exact_midpoint_and_dilation_constant(self):
        rho = F(3, 2)
        tau = F(5, 7)
        self.assertEqual(chi4(rho), F(1, 2))
        self.assertEqual(chi4_prime(rho), -F(315, 128))
        self.assertEqual(moving_filter_rate(rho, tau), F(945, 512) / tau)
        bound = F(315, 128)
        for j in range(65):
            rho = F(1) + F(j, 64)
            self.assertGreaterEqual(moving_filter_rate(rho, F(1)), F(0))
            self.assertLessEqual(moving_filter_rate(rho, F(1)), bound)

    def test_moving_residual_is_zero_on_fixed_finite_spectrum(self):
        K = F(10)
        for r in (F(1, 2), F(1), F(2)):
            for abs_xi in (F(1), F(3), F(5)):
                rho = r * abs_xi / K
                self.assertLessEqual(rho, F(1))
                self.assertEqual(chi4_prime(rho), F(0))
                self.assertEqual(moving_filter_rate(rho, F(1, 7)), F(0))

    def test_global_exact_upper_bound_for_dilation_symbol(self):
        # rho <= 2 and z(1-z) <= 1/4 imply
        # -(rho/2) chi'(rho) <= 315*2*(1/4)^4 = 315/128.
        bound = F(315, 128)
        for j in range(257):
            rho = F(1) + F(j, 256)
            coefficient = -rho * chi4_prime(rho) / 2
            self.assertGreaterEqual(coefficient, F(0))
            self.assertLessEqual(coefficient, bound)


if __name__ == "__main__":
    unittest.main()
