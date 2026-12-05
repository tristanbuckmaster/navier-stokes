#!/usr/bin/env python3
"""Tests for exact DSS vorticity/enstrophy scaling."""
import unittest
from fractions import Fraction

from dss_vorticity_scaling import (
    balance_exponents, vorticity_scaling_exponent,
)


class VorticityScalingTests(unittest.TestCase):
    def test_vorticity_L2_norm_exponent(self):
        self.assertEqual(vorticity_scaling_exponent(2, 0), Fraction(-1, 4))

    def test_vorticity_gradient_L2_norm_exponent(self):
        self.assertEqual(vorticity_scaling_exponent(2, 1), Fraction(-3, 4))

    def test_enstrophy_exponent(self):
        self.assertEqual(balance_exponents()["enstrophy"], Fraction(-1, 2))

    def test_enstrophy_derivative_exponent(self):
        self.assertEqual(
            balance_exponents()["enstrophy_time_derivative"],
            Fraction(-3, 2),
        )

    def test_viscous_dissipation_exponent(self):
        self.assertEqual(
            balance_exponents()["viscous_enstrophy_dissipation"],
            Fraction(-3, 2),
        )

    def test_stretching_integral_exponent(self):
        self.assertEqual(
            balance_exponents()["vortex_stretching_integral"],
            Fraction(-3, 2),
        )

    def test_rational_q_is_exact(self):
        self.assertEqual(
            vorticity_scaling_exponent("3/2", 0), Fraction(0, 1)
        )

    def test_invalid_q_and_derivative_are_rejected(self):
        for q in (0, -2, 2.0, True):
            with self.subTest(q=q):
                with self.assertRaises(ValueError):
                    vorticity_scaling_exponent(q)
        for k in (-1, 1.5, True):
            with self.subTest(k=k):
                with self.assertRaises(ValueError):
                    vorticity_scaling_exponent(2, k)


if __name__ == "__main__":
    unittest.main(verbosity=2)
