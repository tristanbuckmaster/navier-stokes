#!/usr/bin/env python3
"""Exact scaling regressions for NS-90-S1 observer transport mismatch.

These tests verify scaling exponents only. The field-space limit is proved
analytically in NS-90-S1_OBSERVER_TRANSPORT_MISMATCH_SCALING_20261207.md.
"""
from fractions import Fraction
import unittest


def norm_scaling_exponent(amplitude_power: int, p: Fraction) -> Fraction:
    """Exponent of ||lambda**a f(lambda .)||_{L^p} in R^3."""
    if type(amplitude_power) is not int:
        raise TypeError("amplitude_power must be an integer")
    if not isinstance(p, Fraction) or p <= 0:
        raise ValueError("p must be a positive Fraction")
    return Fraction(amplitude_power, 1) - Fraction(3, 1) / p


def product_scaling_exponent(*exponents: Fraction) -> Fraction:
    """Exponent of a product of scale-dependent factors."""
    if any(not isinstance(value, Fraction) for value in exponents):
        raise TypeError("all exponents must be Fractions")
    return sum(exponents, Fraction(0, 1))


class ObserverTransportScalingTests(unittest.TestCase):
    def test_velocity_kinetic_energy_decays(self):
        self.assertEqual(norm_scaling_exponent(1, Fraction(2, 1)), Fraction(-1, 2))

    def test_vorticity_enstrophy_grows(self):
        self.assertEqual(norm_scaling_exponent(2, Fraction(2, 1)), Fraction(1, 2))

    def test_velocity_critical_lorentz_norm_is_invariant(self):
        self.assertEqual(norm_scaling_exponent(1, Fraction(3, 1)), Fraction(0, 1))

    def test_vorticity_critical_lorentz_norm_is_invariant(self):
        self.assertEqual(norm_scaling_exponent(2, Fraction(3, 2)), Fraction(0, 1))

    def test_transport_defect_integral_is_scale_invariant(self):
        # |eta_lambda| |deltaU_lambda| has amplitude lambda**3;
        # integration over R^3 contributes lambda**(-3).
        self.assertEqual(norm_scaling_exponent(3, Fraction(1, 1)), Fraction(0, 1))

    def test_energy_enstrophy_product_is_scale_invariant(self):
        velocity_l2 = norm_scaling_exponent(1, Fraction(2, 1))
        vorticity_l2 = norm_scaling_exponent(2, Fraction(2, 1))
        self.assertEqual(
            product_scaling_exponent(velocity_l2, vorticity_l2),
            Fraction(0, 1),
        )

    def test_critical_lorentz_exponents_are_conjugate(self):
        velocity_p = Fraction(3, 1)
        vorticity_p = Fraction(3, 2)
        self.assertEqual(Fraction(1, 1) / velocity_p + Fraction(1, 1) / vorticity_p,
                         Fraction(1, 1))

    def test_energy_only_bound_has_incompatible_scaling(self):
        defect_exponent = Fraction(0, 1)
        kinetic_norm_exponent = Fraction(-1, 2)
        self.assertNotEqual(defect_exponent, kinetic_norm_exponent)
        self.assertGreater(defect_exponent - kinetic_norm_exponent, Fraction(0, 1))


if __name__ == "__main__":
    unittest.main()
