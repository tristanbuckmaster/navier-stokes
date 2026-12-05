#!/usr/bin/env python3
"""Tests for exact backward-DSS norm-scaling exponents."""
import unittest
from fractions import Fraction

from ess_dss_scaling import scaling_exponent


class ScalingTests(unittest.TestCase):
    def test_kinetic_energy_norm_exponent(self):
        self.assertEqual(scaling_exponent(2), Fraction(1, 4))

    def test_critical_L3_exponent_is_zero(self):
        self.assertEqual(scaling_exponent(3), Fraction(0))

    def test_L6_exponent(self):
        self.assertEqual(scaling_exponent(6), Fraction(-1, 4))

    def test_homogeneous_H1_exponent(self):
        self.assertEqual(scaling_exponent(2, 1), Fraction(-1, 4))

    def test_L3_gradient_exponent(self):
        self.assertEqual(scaling_exponent(3, 1), Fraction(-1, 2))

    def test_fractional_q_is_exact(self):
        self.assertEqual(scaling_exponent("3/2"), Fraction(1, 2))

    def test_float_and_boolean_q_are_rejected(self):
        for q in (3.0, True):
            with self.subTest(q=q):
                with self.assertRaises(ValueError):
                    scaling_exponent(q)

    def test_nonpositive_q_is_rejected(self):
        for q in (0, -3):
            with self.subTest(q=q):
                with self.assertRaises(ValueError):
                    scaling_exponent(q)

    def test_invalid_derivative_order_is_rejected(self):
        for k in (-1, 1.5, True):
            with self.subTest(k=k):
                with self.assertRaises(ValueError):
                    scaling_exponent(3, k)


if __name__ == "__main__":
    unittest.main(verbosity=2)
