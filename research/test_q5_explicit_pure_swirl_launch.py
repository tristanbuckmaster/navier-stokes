"""Exact finite-L bounds and independent coefficient/threshold controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from q5_explicit_pure_swirl_launch import (
    explicit_launch_receipt, polynomial_product, radial_gaussian_moment,
)


class ExplicitPureSwirlTests(unittest.TestCase):
    def test_radial_resolvent_and_sign_polynomials(self):
        # In R4, Delta h=(4s-8)h for h=exp(-s), hence (1-Delta)h=(9-4s)h.
        h_prime, h_second = -1, 1
        self.assertEqual([1-8*h_prime, -4*h_second], [9,-4])
        self.assertEqual(polynomial_product([10,4],[9,-4]), [90,-4,-16])
        self.assertEqual(radial_gaussian_moment([90,-4,-16],1,3), F(230,27))
        self.assertEqual(radial_gaussian_moment([0,0,0,0,0,9,-4],1,3), -F(80,729))
        self.assertEqual(F(230,27)-81*F(80,729), -F(10,27))

    def test_all_norm_constants_from_independent_exact_values(self):
        d=explicit_launch_receipt()
        expected={
            "a_squared_radial": F(1023374661,16),
            "a_fourth_radial": F(8394348333752417604465,67108864),
            "radius_a_squared_radial": F(3069735701,8),
            "radius_b_squared_radial": F(21,4),
            "signed_abh_radial": -F(10,27),
            "positive_oscillatory_radial": F(13334063,27),
        }
        self.assertEqual({k:F(v) for k,v in d["radial_coefficients_without_pi_squared"].items()}, expected)
        for name,upper in zip(("a_fourth_radial","radius_a_squared_radial","radius_b_squared_radial"),
                              d["strict_integer_sqrt_upper_bounds"]):
            self.assertGreater(upper**2,expected[name])
        self.assertEqual(F(d["normalized_multiplier_error_constant_upper"]),876614852700)

    def test_explicit_length_and_amplitude_prove_strict_launch(self):
        d=explicit_launch_receipt()
        self.assertLess(F(d["normalized_numerator_upper"]), -F(1,4))
        self.assertGreater(F(d["normalized_negative_quarter_margin"]),0)
        self.assertEqual(F(d["swirl_amplitude_square"]),20*F(1023374661,16))
        self.assertGreater(F(d["scaled_launch_derivative_lower_bound_squared"]),1)
        self.assertTrue(d["scaled_launch_derivative_greater_than_one_verified"])
        self.assertFalse(d["trajectory_persistence_duration_verified"])
        self.assertFalse(d["pde_simulation_performed"])
        self.assertFalse(d["navier_stokes_blowup_proved"])

    def test_smaller_unproved_length_is_not_promoted(self):
        d=explicit_launch_receipt(10**12)
        self.assertGreater(F(d["normalized_numerator_upper"]),0)
        self.assertFalse(d["finite_length_negative_quarter_bound_verified"])
        self.assertFalse(d["scaled_launch_derivative_greater_than_one_verified"])
        self.assertIsNone(d["scaled_launch_derivative_lower_bound_squared"])

    def test_invalid_or_inexact_length_rejected(self):
        for bad in (0,-1,True,1e13,"10000000000000",F(10**13)):
            with self.assertRaises(ValueError):
                explicit_launch_receipt(bad)

    def test_checked_in_receipt_replays(self):
        path=Path(__file__).with_name("q5_explicit_pure_swirl_launch_20261207.json")
        self.assertEqual(json.loads(path.read_text()),explicit_launch_receipt())


if __name__ == "__main__":
    unittest.main(verbosity=2)
