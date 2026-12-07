"""Independent scalar controls and directed budgets for the raw-action floor."""

from fractions import Fraction as F
import unittest

from q5_normalizer_raw_action import (
    check_raw_action_normalizer_floor, raw_action_powerfield_h2_budget,
)
from q5_powerfield_budget import powerfield_time_budget


class RawActionNormalizerTests(unittest.TestCase):
    def test_exact_integrating_factor_control_without_normalized_action(self):
        # Scalar mass ODE: p=4,nu=3/7,m=0, Z(t)=2/(1+t)^2 on [0,1].
        # K1=-Z'/b>=0, b=9/7, so integral K1=(2-1/2)/b=7/6.
        # The normalizer floor is exact. No scalar-to-PDE realization is claimed.
        receipt = raw_action_powerfield_h2_budget(4, F(3, 7), [0, 1], 2,
                                                  0, F(7, 6), 2, 3)
        self.assertEqual(receipt["raw_gradient_loss_coefficient"], F(9, 7))
        self.assertEqual(receipt["certified_normalizer_lower"], F(1, 2))
        self.assertEqual(receipt["normalized_fisher_action_upper"], F(7, 3))
        self.assertEqual(receipt["normalized_h2_mass_upper"], 6)
        for t in (F(0), F(1, 3), F(1)):
            z, derivative = 2/(1+t)**2, -4/(1+t)**3
            k1 = F(28, 9)/(1+t)**3
            self.assertEqual(derivative, -F(9, 7)*k1)
            self.assertGreaterEqual(z, receipt["certified_normalizer_lower"])

    def test_compression_log_direction_and_refinement(self):
        args = (2, 1, [0, 1], 1, F(-69, 200), F(1, 100), F(1, 2))
        coarse = check_raw_action_normalizer_floor(*args, log_terms=1)
        fine = check_raw_action_normalizer_floor(*args, log_terms=2)
        self.assertFalse(coarse["compression_factor_bound_accepted"])
        self.assertTrue(fine["compression_factor_bound_accepted"])
        self.assertEqual(fine["certified_normalizer_lower"], F(12, 25))
        with self.assertRaises(ValueError):
            raw_action_powerfield_h2_budget(*args, 1, log_terms=1)

    def test_strict_positive_bracket_is_required(self):
        # m=0, p=2, nu=1, K1=1/2 gives Z(t)=1-t; at T=1 the floor is zero.
        # A nonnegative compression certificate alone cannot produce a positive floor.
        for action in (F(1, 2), F(3, 4)):
            receipt = check_raw_action_normalizer_floor(2, 1, [0, 1], 1, 0, action, 1)
            self.assertTrue(receipt["compression_factor_bound_accepted"])
            self.assertFalse(receipt["conditional_floor_accepted"])
            self.assertIsNone(receipt["certified_normalizer_lower"])
            with self.assertRaises(ValueError):
                raw_action_powerfield_h2_budget(2, 1, [0, 1], 1, 0, action, 1, 1)

    def test_endpoint_only_compression_would_hide_an_interior_dip(self):
        # m=-2 then +2 on equal half-cells: total zero, minimum prefix -1.
        # With p=2, raw action zero, actual scalar minimum is exp(-2).
        bad = check_raw_action_normalizer_floor(2, 1, [0, 1], 1, -1, 0, 1)
        good = check_raw_action_normalizer_floor(2, 1, [0, 1], 1, -1, 0, F(1, 8), 1)
        self.assertFalse(bad["conditional_floor_accepted"])
        self.assertTrue(good["conditional_floor_accepted"])
        self.assertEqual(good["compression_certificate_margin_lower"], 0)
        mislabeled = check_raw_action_normalizer_floor(2, 1, [0, 1], 1, 0, 0, 1)
        self.assertFalse(mislabeled["same_trajectory_prefix_bounds_verified"])

    def test_raw_versus_normalized_action_amplitude_scaling(self):
        args = (4, F(3, 7), [0, 1], 2, 0, F(7, 6), 2, 3)
        original = raw_action_powerfield_h2_budget(*args)
        amplitude_square = F(9, 4)
        scaled = raw_action_powerfield_h2_budget(
            4, F(3, 7), [0, 1], 2*amplitude_square, 0,
            F(7, 6)*amplitude_square, 2*amplitude_square, 3*amplitude_square)
        self.assertEqual(scaled["raw_gradient_action_upper"],
                         amplitude_square*original["raw_gradient_action_upper"])
        self.assertEqual(scaled["certified_normalizer_lower"],
                         amplitude_square*original["certified_normalizer_lower"])
        self.assertEqual(scaled["normalized_h2_mass_upper"], original["normalized_h2_mass_upper"])
        self.assertEqual(scaled["normalized_fisher_action_upper"],
                         original["normalized_fisher_action_upper"])
        # Integral K1/Z is amplitude-invariant; the raw integral K1 is not.
        for t in (F(0), F(1, 2), F(1)):
            k1, z = F(28, 9)/(1+t)**3, 2/(1+t)**2
            self.assertEqual(k1/z, (amplitude_square*k1)/(amplitude_square*z))

    def test_p365_coefficient_receiver_and_false_flags(self):
        receipt = raw_action_powerfield_h2_budget(
            365, F(1, 20), [2, 3], 2, 0, 1, 2, 3)
        self.assertEqual(receipt["raw_gradient_loss_coefficient"], F(364, 1825))
        self.assertEqual(receipt["certified_normalizer_lower"], F(3286, 1825))
        curvature = powerfield_time_budget(365, F(1, 20), receipt["normalized_h2_mass_upper"])
        self.assertGreater(curvature["curvature_debt_mass_upper"], 0)
        for flag in ("same_trajectory_prefix_bounds_verified", "spatial_integrals_verified",
                     "same_trajectory_raw_gradient_budget_verified", "same_trajectory_h2_budget_verified",
                     "same_trajectory_fisher_budget_verified",
                     "navier_stokes_blowup_proved"):
            self.assertIs(receipt[flag], False)

    def test_invalid_data_and_nonpositive_proposals(self):
        good = [4, 1, [0, 1], 1, 0, 0, 1]
        for index, value in ((0, 1), (0, True), (0, 4.0), (1, -1), (2, [0]),
                             (2, [1, 0]), (3, 0), (4, F(1, 10)), (5, -1),
                             (6, 0), (6, 2)):
            args = good.copy()
            args[index] = value
            with self.assertRaises(ValueError):
                check_raw_action_normalizer_floor(*args)
        for terms in (0, 129, True):
            with self.assertRaises(ValueError):
                check_raw_action_normalizer_floor(*good, log_terms=terms)
        with self.assertRaises(ValueError):
            raw_action_powerfield_h2_budget(*good, -1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
