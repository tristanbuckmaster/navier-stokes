"""Independent Gaussian moments and p=4 crosschecks for general-power debt."""
from fractions import Fraction as F
import unittest

from q5_curvature_debt import (
    curvature_variance_from_integrals, source_mass_inputs, weighted_square_receipt,
)
from q5_power_curvature import (
    gaussian_power_curvature, power_coefficients, power_source_mass_inputs,
    power_variance_from_integrals, weighted_power_square,
)


class GeneralPowerCurvatureTests(unittest.TestCase):
    def test_distinct_quartic_and_p365_coefficients(self):
        self.assertEqual(power_coefficients(4), {
            "observer_power": 4, "strain_variance_coefficient": 7,
            "mixed_gradient_coefficient": 8, "gradient_square_coefficient": 12,
            "variance_debt_denominator": 28})
        self.assertEqual(power_coefficients(365), {
            "observer_power": 365, "strain_variance_coefficient": 729,
            "mixed_gradient_coefficient": 730, "gradient_square_coefficient": 132860,
            "variance_debt_denominator": 2916})
        self.assertEqual(power_coefficients("5/2")["variance_debt_denominator"], 16)

    def test_quartic_regression_matches_existing_module(self):
        weights, a, b = [1, 2, 4], [F(1, 3), -2, 5], [-7, 4, F(2, 5)]
        original = weighted_square_receipt(weights, a, b)
        general = weighted_power_square(4, weights, a, b)
        for key, value in original.items():
            self.assertEqual(general[key], value)
        self.assertEqual(power_variance_from_integrals(4, 2, 3, 1, 100)[
            "curvature_variance"], curvature_variance_from_integrals(2, 3, 1, 100))
        converted = power_source_mass_inputs(4, F(17, 32), F(1, 32), F(7, 8))
        self.assertEqual((converted["signed_source_mass_lower"],
                          converted["negative_source_mass_upper"]),
                         source_mass_inputs(F(17, 32), F(1, 32), F(7, 8)))

    def test_p365_square_is_sharp_and_shift_invariant(self):
        p, weights, b = F(365), [2, 3, 5], [F(-1), F(2), F(7)]
        k = 2 * p - 1
        a = [F(11) - value / (2 * k) for value in b]
        receipt = weighted_power_square(p, weights, a, b)
        self.assertEqual(receipt["positive_square"], 0)
        self.assertEqual(receipt["absorbed_source"], -receipt["curvature_debt"])
        shifted = weighted_power_square(p, weights, [v + 20 for v in a],
                                        [v - 17 for v in b])
        self.assertEqual(receipt["curvature_debt"], shifted["curvature_debt"])
        self.assertEqual(receipt["absorbed_source"], shifted["absorbed_source"])

    def test_independent_anisotropic_gaussian_moments_and_direct_viscosity(self):
        axes = [F(1, 10000)] * 4 + [F(1)]
        nu = F(1, 20)
        for p in (F(2), F(5, 2), F(4), F(365)):
            # Product-Gaussian moments come from E[y^2]=1/(p alpha),
            # E[y^4]=3/(p alpha)^2. Expand B and both original viscous terms.
            second = [1 / (p * rate) for rate in axes]
            fourth = [3 * value * value for value in second]
            const = 2 * p * nu * sum(axes)
            b_coeff = [-p * (p + 1) * nu * rate * rate for rate in axes]
            mean_b = const + sum(b * y2 for b, y2 in zip(b_coeff, second))
            b_second = const * const + 2 * const * sum(
                b * y2 for b, y2 in zip(b_coeff, second))
            b_second += sum(b * b * y4 for b, y4 in zip(b_coeff, fourth))
            b_second += 2 * sum(b_coeff[i] * b_coeff[j] * second[i] * second[j]
                                for i in range(5) for j in range(i + 1, 5))
            variance = b_second - mean_b * mean_b
            output = gaussian_power_curvature(p, nu, axes)
            self.assertEqual(output["curvature_mean"], mean_b)
            self.assertEqual(output["curvature_variance"], variance)
            gradient_over_mass = sum(rate * rate * y2 for rate, y2 in zip(axes, second))
            moments = power_variance_from_integrals(
                p, nu, 1, gradient_over_mass, b_second / (nu * nu))
            self.assertEqual(moments["curvature_variance"], variance)

            a_coeff = [F(2, 3), F(-1, 2), F(4), F(-7, 3), F(5, 11)]
            x_moment = sum(-2 * a * rate * y2
                           for a, rate, y2 in zip(a_coeff, axes, second))
            cov_ah = sum(a * rate * rate * (y4 - y2 * y2)
                         for a, rate, y2, y4 in zip(a_coeff, axes, second, fourth))
            original_viscosity = 2 * p * nu * x_moment + p * (p - 1) * nu * cov_ah
            covariance_ab = sum(a * b * (y4 - y2 * y2)
                                for a, b, y2, y4 in zip(a_coeff, b_coeff, second, fourth))
            self.assertEqual(original_viscosity, covariance_ab)
            self.assertEqual(original_viscosity, -2 * (p + 1) * nu * sum(a_coeff) / p)

    def test_launch_snapshot_values_and_no_time_budget(self):
        axes = [F(1, 10000)] * 4 + [F(1)]
        quartic = gaussian_power_curvature(4, F(1, 20), axes)
        high = gaussian_power_curvature(365, F(1, 20), axes)
        self.assertEqual(high["curvature_debt"] / quartic["curvature_debt"],
                         F(104188, 2025))
        self.assertFalse(high["canonical_seed_identity_verified"])
        self.assertFalse(high["same_trajectory_time_budget_verified"])
        self.assertFalse(high["navier_stokes_blowup_proved"])

    def test_scaling_and_observer_labeled_source_adapter(self):
        axes, nu, p = [F(2), F(3)], F(1, 5), F(365)
        first = gaussian_power_curvature(p, nu, axes)
        # Spatial NS scaling lambda=3 replaces alpha by 9 alpha.
        scaled = gaussian_power_curvature(p, nu, [9 * value for value in axes])
        self.assertEqual(scaled["curvature_variance"], 81 * first["curvature_variance"])
        converted = power_source_mass_inputs(p, 2, F(1, 3), 2916)
        self.assertEqual(converted["observer_power"], 365)
        self.assertEqual(converted["signed_source_mass_lower"], 1)
        self.assertEqual(converted["negative_source_mass_upper"], F(4, 3))

    def test_reject_invalid_or_inconsistent_data(self):
        for p in (1, True, 4.0, "3.65e2"):
            with self.assertRaises(ValueError):
                power_coefficients(p)
        for args in ((4, 1, 0, 0, 1), (4, -1, 1, 0, 1),
                     (4, 1, 1, -1, 1), (4, 1, 1, 1, 1)):
            with self.assertRaises(ValueError):
                power_variance_from_integrals(*args)
        for axes in ([], [0], [-1], [0.5]):
            with self.assertRaises(ValueError):
                gaussian_power_curvature(365, 1, axes)
        for args in ((4, [], [], []), (4, [0], [1], [1]),
                     (4, [1], [], [1]), (4, [-1], [1], [1])):
            with self.assertRaises(ValueError):
                weighted_power_square(*args)
        with self.assertRaises(ValueError):
            power_source_mass_inputs(365, 0, -1, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)

