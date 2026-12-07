"""Exact sign, prefix, interval and receiver checks for the Q5 normalizer bridge."""

from fractions import Fraction as F
import unittest

from q5_good_start import log_interval
from q5_normalizer_action import (
    check_prefix_normalizer_floor, normalized_powerfield_h2_budget,
)
from q5_power_curvature import power_source_mass_inputs
from q5_powerfield_budget import powerfield_time_budget


class NormalizerActionTests(unittest.TestCase):
    def test_directed_log_and_refinement(self):
        # log(1/2)<-69/100; one series term is too coarse, two prove it.
        arguments = (2, 0, [0, 1], 1, F(-69, 200), 0, F(1, 2))
        coarse = check_prefix_normalizer_floor(*arguments, log_terms=1)
        fine = check_prefix_normalizer_floor(*arguments, log_terms=2)
        self.assertFalse(coarse["conditional_floor_accepted"])
        self.assertIsNone(coarse["certified_normalizer_lower"])
        self.assertTrue(fine["conditional_floor_accepted"])
        self.assertEqual(fine["certified_normalizer_lower"], F(1, 2))
        log_lo, log_hi = log_interval(2, 2)
        self.assertEqual(fine["logarithm_ratio_lower"], -log_hi)
        self.assertEqual(fine["logarithm_ratio_upper"], -log_lo)
        with self.assertRaises(ValueError):
            normalized_powerfield_h2_budget(*arguments, 1, log_terms=1)

    def test_mass_ode_coefficients_and_signs(self):
        p, nu, fisher, compression = F(365), F(1, 20), F(7), F(-1, 10)
        expected = 2*(p-1)*compression-4*nu*(p-1)*fisher/p
        receipt = check_prefix_normalizer_floor(p, nu, [3, 5], 2, compression,
                                                fisher, F(1, 2**110))
        self.assertEqual(receipt["uniform_log_exponent_lower"], expected)
        self.assertTrue(receipt["conditional_floor_accepted"])
        worse_compression = check_prefix_normalizer_floor(
            p, nu, [3, 5], 2, compression-1, fisher, F(1, 2**110))
        worse_fisher = check_prefix_normalizer_floor(
            p, nu, [3, 5], 2, compression, fisher+1, F(1, 2**110))
        self.assertLess(worse_compression["certificate_margin_lower"],
                        receipt["certificate_margin_lower"])
        self.assertLess(worse_fisher["certificate_margin_lower"],
                        receipt["certificate_margin_lower"])

    def test_endpoint_compression_does_not_control_prefix(self):
        # Scalar mass-ODE control: p=2, nu=0, m=-2 on [0,1/2], +2 after.
        # Endpoint integral m=0 but minimum prefix=-1. Z(0)=Z(1)=1,
        # whereas Z(1/2)=exp(-2)<1. This is no claim of PDE realizability.
        widths, rates = (F(1, 2), F(1, 2)), (F(-2), F(2))
        prefix, minimum = F(0), F(0)
        for width, rate in zip(widths, rates):
            prefix += width*rate
            minimum = min(minimum, prefix)
        self.assertEqual(prefix, 0)
        self.assertEqual(minimum, -1)
        invalid_floor = check_prefix_normalizer_floor(2, 0, [0, 1], 1, minimum, 0, 1)
        self.assertFalse(invalid_floor["conditional_floor_accepted"])
        safe_floor = check_prefix_normalizer_floor(2, 0, [0, 1], 1, minimum, 0, F(1, 8), 1)
        self.assertTrue(safe_floor["conditional_floor_accepted"])
        # 3*log(2)>=2 proves 1/8<=exp(-2), with exact non-strict margin.
        self.assertEqual(safe_floor["certificate_margin_lower"], 0)
        # Arithmetic cannot distinguish an incorrectly labeled endpoint bound.
        mislabeled = check_prefix_normalizer_floor(2, 0, [0, 1], 1, prefix, 0, 1)
        self.assertTrue(mislabeled["conditional_floor_accepted"])
        self.assertFalse(mislabeled["same_trajectory_prefix_bounds_verified"])

    def test_h2_transfer_and_once_only_debt_conversion(self):
        bridge = normalized_powerfield_h2_budget(4, 1, [2, 7], 3, 0, 0, 3, 15)
        self.assertEqual(bridge["normalized_h2_mass_upper"], 5)
        curvature = powerfield_time_budget(4, 1, bridge["normalized_h2_mass_upper"])
        source = power_source_mass_inputs(4, 10, 2, curvature["curvature_variance_mass_upper"])
        self.assertEqual(source["signed_source_mass_lower"],
                         10-curvature["curvature_debt_mass_upper"])
        self.assertEqual(source["negative_source_mass_upper"],
                         2+curvature["curvature_debt_mass_upper"])
        self.assertEqual(bridge["time_interval"], (2, 7))
        for flag in ("same_trajectory_prefix_bounds_verified", "spatial_integrals_verified",
                     "same_trajectory_h2_budget_verified", "navier_stokes_blowup_proved"):
            self.assertIs(bridge[flag], False)

    def test_ratio_of_integrals_is_not_the_normalized_budget(self):
        # Scalar positive Z(t)=1+t, H(t)=1 on [0,1]. The required integral
        # H/Z=log(2), while (integral H)/(integral Z)=2/3 is too small.
        lower, upper = log_interval(2, 3)
        self.assertGreater(lower, F(2, 3))
        bridge = normalized_powerfield_h2_budget(2, 0, [0, 1], 1, 0, 0, 1, 1)
        self.assertEqual(bridge["normalized_h2_mass_upper"], 1)
        self.assertLess(upper, bridge["normalized_h2_mass_upper"])

    def test_mass_scaling_and_time_reparameterization(self):
        base = normalized_powerfield_h2_budget(4, F(1, 3), [2, 5], 1,
                                               F(-1, 20), F(1, 10), F(1, 2), 7, 4)
        amplitude = F(9, 5)
        scaled = normalized_powerfield_h2_budget(4, F(1, 3), [2, 5], amplitude,
                                                 F(-1, 20), F(1, 10), amplitude/2,
                                                 7*amplitude, 4)
        self.assertEqual(base["certificate_margin_lower"], scaled["certificate_margin_lower"])
        self.assertEqual(base["normalized_h2_mass_upper"], scaled["normalized_h2_mass_upper"])
        # Dimensionless compression and nu*Fisher actions are preserved under
        # t_new=c*t, m_new=m/c, nu_new=nu/c, I_new=I.
        c = F(3)
        reparam = normalized_powerfield_h2_budget(4, F(1, 3)/c, [2*c, 5*c], 1,
                                                  F(-1, 20), c*F(1, 10), F(1, 2), 7*c, 4)
        self.assertEqual(base["certificate_margin_lower"], reparam["certificate_margin_lower"])
        self.assertEqual(c*base["normalized_h2_mass_upper"], reparam["normalized_h2_mass_upper"])

    def test_reject_invalid_inputs_and_unaccepted_floors(self):
        good = [4, 1, [0, 1], 1, 0, 0, 1]
        replacements = ((0, 1), (0, True), (0, 4.0), (1, -1), (2, [0]),
                        (2, [1, 1]), (2, [1, 0]), (3, 0), (4, F(1, 10)),
                        (5, -1), (6, 0))
        for index, value in replacements:
            arguments = good.copy()
            arguments[index] = value
            with self.assertRaises(ValueError):
                check_prefix_normalizer_floor(*arguments)
        for terms in (0, 129, True, 1.0):
            with self.assertRaises(ValueError):
                check_prefix_normalizer_floor(*good, log_terms=terms)
        self.assertFalse(check_prefix_normalizer_floor(4, 0, [0, 1], 1, 0, 0, 2)
                         ["conditional_floor_accepted"])
        with self.assertRaises(ValueError):
            normalized_powerfield_h2_budget(*good, -1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
