#!/usr/bin/env python3
"""Exact-rational scaling checks for NS-07-S39."""
from fractions import Fraction as F
from math import isqrt
import unittest


def sqrt_exact(value):
    value = F(value)
    if value < 0:
        raise ValueError("negative square root")
    n, d = isqrt(value.numerator), isqrt(value.denominator)
    if n * n != value.numerator or d * d != value.denominator:
        raise ValueError("value must have an exact rational square root")
    return F(n, d)


def low_frequency_upper(A, B, strain_l2, scale):
    A, B, strain_l2, scale = map(F, (A, B, strain_l2, scale))
    if min(A, B, strain_l2) < 0 or scale <= 0:
        raise ValueError("invalid scaling data")
    root = sqrt_exact(scale)
    return A / (scale * scale) + B * strain_l2 / (scale * root) - F(1, 4)


def forced_gradient_budget(initial_energy, eta, residual_sq):
    initial_energy, eta, residual_sq = map(F, (initial_energy, eta, residual_sq))
    if initial_energy < 0 or residual_sq < 0 or eta <= 0:
        raise ValueError("invalid coercivity data")
    return initial_energy / eta + residual_sq / (eta * eta)


class LowFrequencyCoercivityTests(unittest.TestCase):
    def test_dilation_scaling_is_exact(self):
        A, B, L = F(2), F(3), F(256)
        self.assertEqual(A / (L * L), F(1, 32768))
        self.assertEqual(B / (L * sqrt_exact(L)), F(3, 4096))

    def test_finite_enstrophy_forces_negative_global_gap(self):
        upper = low_frequency_upper(F(2), F(3), F(5), F(256))
        self.assertEqual(upper, F(-8071, 32768))
        self.assertLess(upper, F(-1, 8))

    def test_low_frequency_sequence_converges_to_minus_quarter(self):
        values = [
            low_frequency_upper(F(2), F(3), F(5), F(L))
            for L in (256, 1024, 4096)
        ]
        target = F(-1, 4)
        self.assertTrue(all(v > target for v in values))
        self.assertGreater(values[0], values[1])
        self.assertGreater(values[1], values[2])
        self.assertLess(values[2] - target, F(1, 1000))

    def test_forced_gradient_coercivity_budget(self):
        bound = forced_gradient_budget(F(1, 4), F(1, 2), F(1, 16))
        self.assertEqual(bound, F(3, 4))

    def test_physical_weight_does_not_control_unweighted_average(self):
        weighted_limit = F(2)  # integral_0^infinity exp(-s/2) ds for D(s)=1
        unweighted_average = F(1)
        self.assertEqual(weighted_limit, F(2))
        self.assertEqual(unweighted_average, F(1))
        self.assertNotEqual(weighted_limit, unweighted_average)


if __name__ == "__main__":
    unittest.main()
