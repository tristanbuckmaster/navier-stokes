"""Independent Gaussian derivative and exact algebra controls for Q5 debt."""
from fractions import Fraction as F
import unittest

from q5_curvature_debt import (weighted_square_receipt,
                               curvature_variance_from_integrals,
                               source_mass_inputs)
from signed_picone_integrated import check_integrated_witness


def radial_gaussian_moments(dimension, alpha, degree):
    # rho proportional to exp(-2 alpha |x|^2); s=|x|^2 is Gamma(d/2,1/(2 alpha)).
    moments = [F(1)]
    for k in range(degree):
        moments.append(moments[-1] * (dimension + 2 * k) / (4 * alpha))
    return moments


class CurvatureDebtTests(unittest.TestCase):
    def test_arbitrary_weighted_square(self):
        receipt = weighted_square_receipt([1, 2, 0, 3], [2, -3, 99, 7], [9, 5, -81, -4])
        self.assertGreaterEqual(receipt["positive_square"], 0)
        self.assertGreaterEqual(receipt["absorbed_source"], -receipt["curvature_debt"])
        self.assertFalse(receipt["navier_stokes_blowup_proved"])

    def test_sharp_equality_and_shift_invariance(self):
        b = [F(-3), F(4), F(9)]
        a = [F(5) - value / 14 for value in b]
        receipt = weighted_square_receipt([1, 2, 4], a, b)
        self.assertEqual(receipt["positive_square"], 0)
        shifted = weighted_square_receipt([1, 2, 4], [x + 20 for x in a], [x - 8 for x in b])
        self.assertEqual(receipt["curvature_debt"], shifted["curvature_debt"])
        self.assertEqual(receipt["absorbed_source"], shifted["absorbed_source"])

    def test_gaussian_direct_gradients_equal_curvature_covariance(self):
        # A=a0+a2*s+a4*s^2, grad A=2(a2+2a4*s)x, grad log eta=-alpha*x.
        # This direct gradient calculation is independent of the B integration by parts.
        for dimension, alpha, nu, a2, a4 in [
            (5, F(1), F(1), F(2), F(-1)),
            (5, F(3, 2), F(2, 7), F(-4, 3), F(1, 5)),
            (1, F(2, 3), F(3), F(0), F(2)),
            (7, F(5, 4), F(1, 6), F(3), F(4, 9)),
        ]:
            _, s, s2, s3 = radial_gaussian_moments(dimension, alpha, 3)
            cov_as = a2 * (s2 - s * s) + a4 * (s3 - s2 * s)
            direct = -16 * nu * alpha * (a2 * s + 2 * a4 * s2)
            direct += 12 * nu * alpha * alpha * cov_as
            curvature = -20 * nu * alpha * alpha * cov_as
            self.assertEqual(direct, curvature)

    def test_gaussian_variance_and_equality_coefficient(self):
        dimension, alpha, nu = 5, F(3, 2), F(2, 7)
        _, s, s2 = radial_gaussian_moments(dimension, alpha, 2)
        mean_b = 8 * nu * dimension * alpha - 20 * nu * alpha * alpha * s
        variance_b = (20 * nu * alpha * alpha) ** 2 * (s2 - s * s)
        self.assertEqual(mean_b, 3 * dimension * nu * alpha)
        self.assertEqual(variance_b, 50 * dimension * nu * nu * alpha * alpha)
        a2 = F(10, 7) * nu * alpha * alpha
        direct = -F(5, 2) * dimension * nu * a2
        var_a = a2 * a2 * (s2 - s * s)
        self.assertEqual(7 * var_a + direct, -variance_b / 28)
        self.assertEqual(variance_b / 28, F(125, 14) * nu * nu * alpha * alpha)

    def test_division_free_integrals(self):
        # Normalize mass to 1 for the d=5, alpha=nu=1 Gaussian.
        self.assertEqual(curvature_variance_from_integrals(1, 1, F(5, 4), 475), 250)
        self.assertEqual(curvature_variance_from_integrals(0, 1, 2, 9), 0)
        with self.assertRaises(ValueError):
            curvature_variance_from_integrals(1, 1, 1, 143)

    def test_budget_conversion_and_signed_picone_receiver(self):
        pair = source_mass_inputs(F(17, 32), F(1, 32), F(7, 8))
        self.assertEqual(pair, (F(1, 2), F(1, 16)))
        receipt = check_integrated_witness(
            [0, F(1, 2), 1], [1, 1], [pair[0]] * 2, [pair[1]] * 2,
            [1, F(1, 2), 0], F(19, 20)
        )
        self.assertEqual(receipt.scalar_receipt.cost, F(15, 16))
        self.assertEqual(receipt.scalar_receipt.margin, F(1, 80))

    def test_zero_mean_barrier_obstruction(self):
        weights, strain = [F(1), F(2), F(4)], [F(-5), F(3), F(8)]
        mean = sum(w * a for w, a in zip(weights, strain)) / sum(weights)
        centered = [a - mean for a in strain]
        self.assertEqual(sum(w * a for w, a in zip(weights, centered)), 0)
        self.assertLessEqual(min(centered), 0)

    def test_reject_inexact_and_invalid_inputs(self):
        for bad in [0.25, True, "1e-3", float("inf")]:
            with self.assertRaises(ValueError):
                source_mass_inputs(bad, 1, 1)
        for values in [(1, -1, 0), (1, 0, -1)]:
            with self.assertRaises(ValueError):
                source_mass_inputs(*values)
        for weights in [[], [0, 0], [1, -1]]:
            with self.assertRaises(ValueError):
                weighted_square_receipt(weights, [1] * len(weights), [2] * len(weights))
        with self.assertRaises(ValueError):
            weighted_square_receipt([1], [1, 2], [3])


if __name__ == "__main__":
    unittest.main()
