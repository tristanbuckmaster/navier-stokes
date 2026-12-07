"""Independent exact controls for the nonradial pure-swirl launch theorem."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
import unittest

try:
    from .q5_pure_swirl_positive_launch import radial_receipt, radial_integral_over_pi_squared
except ImportError:
    from q5_pure_swirl_positive_launch import radial_receipt, radial_integral_over_pi_squared


class PureSwirlPositiveLaunchChecks(unittest.TestCase):
    def test_resolvent_profile_from_direct_cartesian_laplacian(self):
        # For h=exp(-|x|^2) on R4, each Cartesian second derivative is
        # (4*x_j^2-2)h. This verifies (1-Delta4)h=(9-4r^2)h.
        for point in ((F(0),) * 4, (F(1, 2), F(-2), F(3, 4), F(1)),
                      (F(7, 3), F(1, 5), F(0), F(-4, 3))):
            r2 = sum(x * x for x in point)
            laplacian_over_h = sum(4 * x * x - 2 for x in point)
            self.assertEqual(1 - laplacian_over_h, 9 - 4 * r2)

    def test_positive_square_root_barrier(self):
        # The global proof uses a+b=19+lambda*s^5 and
        # a-b=1+8s+lambda*s^5, after division by exp(-s).
        for coefficient in (F(0), F(621, 8), F(81), F(162)):
            for s in (F(0), F(1, 20), F(9, 4), F(3), F(100)):
                a = 10 + 4 * s + coefficient * s ** 5
                b = 9 - 4 * s
                self.assertEqual(a + b, 19 + coefficient * s ** 5)
                self.assertEqual(a - b, 1 + 8 * s + coefficient * s ** 5)
                self.assertGreaterEqual(a - abs(b), 1)

    def test_cubic_negative_sign_by_expanded_factorial_integrals(self):
        # Direct expansion, independent of the checker's polynomial product.
        def integral(power):
            return F(factorial(power + 1), 3 ** (power + 2))
        base = 90 * integral(0) - 4 * integral(1) - 16 * integral(2)
        annular = 9 * integral(5) - 4 * integral(6)
        self.assertEqual(base, F(230, 27))
        self.assertEqual(annular, -F(80, 729))
        self.assertEqual(base + 81 * annular, -F(10, 27))
        result = radial_receipt()
        self.assertEqual(F(result["radial_cubic_integral_over_pi_squared"]), base + 81 * annular)

    def test_exact_limit_denominator_and_directed_radical(self):
        result = radial_receipt()
        self.assertEqual(F(result["radial_quartic_denominator_over_pi_squared"]), F(1023374727, 16))
        ratio = F(result["negative_cubic_over_denominator"])
        self.assertEqual(ratio, F(160, 27631117629))
        lower = F(result["limiting_initial_mean_derivative"]["lower"])
        upper = F(result["limiting_initial_mean_derivative"]["upper"])
        self.assertGreater(lower, 0)
        self.assertLessEqual((lower / ratio) ** 2, F(2, 3))
        self.assertGreaterEqual((upper / ratio) ** 2, F(2, 3))

    def test_threshold_and_nonpositive_controls(self):
        negative = radial_receipt(0)
        zero = radial_receipt(F(621, 8))
        positive = radial_receipt(F(621, 8) + F(1, 1000))
        self.assertLess(F(negative["limiting_initial_mean_derivative"]["upper"]), 0)
        self.assertEqual(zero["limiting_initial_mean_derivative"], {"lower": "0", "upper": "0"})
        self.assertGreater(F(positive["limiting_initial_mean_derivative"]["lower"]), 0)

    def test_gaussian_radial_measure_and_fourier_multiplier_controls(self):
        self.assertEqual(radial_integral_over_pi_squared({0: F(1)}, 2), F(1, 4))
        # T(rho,zeta)=zeta^2/(rho^2+zeta^2). The background vanishes as
        # zeta->0 and the modulated limits at +/-1 are the same resolvent.
        for rho in (F(1, 10), F(1), F(5)):
            def multiplier(zeta):
                return zeta * zeta / (rho * rho + zeta * zeta)
            self.assertEqual(multiplier(0), 0)
            self.assertEqual(multiplier(1), 1 / (1 + rho * rho))
            self.assertEqual(multiplier(-1), multiplier(1))
            for zeta in (F(-3), F(-1, 3), F(0), F(2, 3), F(7)):
                self.assertLessEqual(multiplier(zeta), abs(zeta) / (2 * rho))
                self.assertLessEqual(abs(multiplier(zeta) - multiplier(1)), abs(zeta - 1) / rho)

    def test_limits_do_not_become_duration_or_blowup_claims(self):
        result = radial_receipt()
        self.assertTrue(result["positive_limiting_launch_certified"])
        for flag in ("finite_length_threshold_supplied", "positive_time_duration_verified",
                     "whole_space_persistence_certified", "navier_stokes_blowup_proved"):
            self.assertFalse(result[flag])
        for coefficient in (-1, True, 81.0):
            with self.assertRaises(ValueError):
                radial_receipt(coefficient)
        for digits in (1, 61, True):
            with self.assertRaises(ValueError):
                radial_receipt(digits=digits)

    def test_saved_receipt_replays(self):
        path = Path(__file__).with_name("q5_pure_swirl_positive_launch_20261207.json")
        self.assertEqual(json.loads(path.read_text()), radial_receipt())


if __name__ == "__main__":
    unittest.main(verbosity=2)
