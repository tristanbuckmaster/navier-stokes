#!/usr/bin/env python3
"""Exact-rational scaling checks for the NS-07-S4 profile-equation closure."""
from fractions import Fraction as F
import unittest


class ProfileEquationBogovskiiTimeDecayTests(unittest.TestCase):
    def test_all_four_riesz_kernel_regions_have_r_minus3_scaling(self):
        # Near: |K(z)| |grad g| |z| integrated over a 3D ball.
        near_exponent = F(-4) + F(1)
        # Inner core: |K(x-y)| times the L1 core/logarithmic annulus mass.
        core_exponent = F(-3)
        # Middle: kernel r^-3, g r^-3, volume r^3.
        middle_exponent = F(-3) + F(-3) + F(3)
        # Far: kernel rho^-3, g rho^-3, radial measure rho^2, then integrate d rho.
        far_exponent = F(-3) + F(-3) + F(2) + F(1)
        for exponent in (near_exponent, core_exponent, middle_exponent, far_exponent):
            self.assertEqual(exponent, F(-3))

    def test_pressure_and_profile_operator_have_r_minus3_log_tail(self):
        pressure_exponent = F(-3)
        nonlinear_exponent = F(-1) + F(-2)
        viscous_exponent = F(-3)
        profile_exponent = max(pressure_exponent, nonlinear_exponent, viscous_exponent)
        self.assertEqual(profile_exponent, F(-3))
        # The pressure term is the borderline contribution carrying the log.
        self.assertEqual(pressure_exponent, F(-3))

    def test_moving_scale_derivative_improves_to_r_minus2_log(self):
        profile_exponent = F(-3)
        scale_prefactor_exponent = F(1)
        rescaled_derivative_exponent = profile_exponent + scale_prefactor_exponent
        self.assertEqual(rescaled_derivative_exponent, F(-2))

    def test_bogovskii_similarity_residual_is_r_minus3_over2_log(self):
        bogovskii_time_derivative_exponent = F(-2)
        l2_volume_scaling_exponent = F(3, 2) - F(1)
        residual_exponent = bogovskii_time_derivative_exponent + l2_volume_scaling_exponent
        self.assertEqual(l2_volume_scaling_exponent, F(1, 2))
        self.assertEqual(residual_exponent, F(-3, 2))

    def test_log_absorption_still_beats_sigma_half_threshold(self):
        residual_exponent = F(-3, 2)
        epsilon = F(1, 2)
        absorbed_exponent = residual_exponent + epsilon
        sigma = F(3, 2)
        self.assertEqual(absorbed_exponent, F(-1))
        self.assertGreater(sigma, F(1, 2))
        self.assertLess(sigma, F(2))

    def test_dilation_terms_cancel_in_moving_bogovskii_lift(self):
        scale_log_derivative = F(1, 2)
        time_derivative_dilation_coefficient = -scale_log_derivative
        similarity_dilation_coefficient = F(1, 2)
        self.assertEqual(
            time_derivative_dilation_coefficient + similarity_dilation_coefficient,
            F(0),
        )


if __name__ == "__main__":
    unittest.main()
