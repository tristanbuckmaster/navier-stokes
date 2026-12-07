"""Exact parameter optimization checks for the Gaussian Q5 launch.

Uses directed rational enclosures only. No floating-point values enter any
sign, threshold, or energy comparison.
"""
from fractions import Fraction as F
from math import isqrt
import unittest

from q5_gaussian_meridional_launch import gaussian_launch_receipt


def sqrt_bracket(radicand, digits=12):
    scale = 10 ** digits
    lo_int = isqrt(radicand * scale * scale)
    lo = F(lo_int, scale)
    hi = lo if lo_int * lo_int == radicand * scale * scale else F(lo_int + 1, scale)
    return lo, hi


def iadd(left, right):
    return left[0] + right[0], left[1] + right[1]


def imul(left, right):
    products = (
        left[0] * right[0], left[0] * right[1],
        left[1] * right[0], left[1] * right[1],
    )
    return min(products), max(products)


def iscale(interval, coefficient):
    return imul(interval, (coefficient, coefficient))


def idiv_positive(numerator, denominator):
    if denominator[0] <= 0:
        raise ValueError("positive denominator interval required")
    reciprocal = (1 / denominator[1], 1 / denominator[0])
    return imul(numerator, reciprocal)


def constants(digits=12):
    alpha = iscale(sqrt_bracket(5, digits), F(64, 625))
    kappa = iscale(sqrt_bracket(6, digits), F(4, 27))
    return alpha, kappa


def launch_receipt(nu, beta, b, c, digits=12):
    nu, beta, b, c = map(F, (nu, beta, b, c))
    if min(nu, beta, b, c) <= 0:
        raise ValueError("nu, beta, swirl amplitude and strain must be positive")
    alpha, kappa = constants(digits)
    alpha_sq = (F(4096, 78125), F(4096, 78125))
    mean = iscale(alpha, c)
    mean_sq = iscale(alpha_sq, c * c)
    pressure_strain = iscale(
        kappa, F(1063, 1008) * c * c - b * b / 5
    )
    curvature = iscale(alpha_sq, -7 * c * c)
    viscosity = iscale(alpha, -14 * nu * beta * c)
    excess = iadd(iadd(pressure_strain, curvature), viscosity)
    derivative = iadd(excess, mean_sq)
    return mean, derivative, excess


def threshold_for_ratio(rho, digits=12):
    """Algebraic threshold; rho=0 denotes the unattained b->0+ limit only."""
    rho = F(rho)
    if rho < 0:
        raise ValueError("nonnegative swirl-to-strain ratio required")
    alpha, kappa = constants(digits)
    alpha_sq = (F(4096, 78125), F(4096, 78125))
    coefficient = iscale(
        kappa, F(1063, 1008) - rho * rho / 5
    )
    curvature = iscale(alpha_sq, -7)
    k_value = iadd(coefficient, curvature)
    return idiv_positive(iscale(alpha, F(14)), k_value)


class GaussianSwirlOptimizationChecks(unittest.TestCase):
    def test_rational_radical_brackets(self):
        for n in (5, 6):
            lo, hi = sqrt_bracket(n)
            self.assertLessEqual(lo * lo, n)
            self.assertGreaterEqual(hi * hi, n)
            self.assertLessEqual(hi - lo, F(1, 10 ** 12))

    def test_small_nonzero_swirl_improves_launch(self):
        new_mean, new_derivative, new_excess = launch_receipt(1, 1, 1, 512)
        old_mean, old_derivative, old_excess = launch_receipt(1, 1, 128, 512)
        self.assertGreater(new_mean[0], 117)
        self.assertLess(new_mean[1], 118)
        self.assertGreater(new_derivative[0], 16214)
        self.assertLess(new_derivative[1], 16215)
        self.assertGreater(new_excess[0], 2470)
        self.assertLess(new_excess[1], 2471)
        self.assertGreater(old_excess[0], 1281)
        self.assertLess(old_excess[1], 1282)
        self.assertGreater(new_excess[0], old_excess[1])

    def test_exact_threshold_decreases_with_swirl_ratio(self):
        limiting = threshold_for_ratio(0)
        small_swirl = threshold_for_ratio(F(1, 512))
        earlier_ratio = threshold_for_ratio(F(1, 4))
        self.assertGreater(limiting[0], F(20436, 100))
        self.assertLess(limiting[1], F(20437, 100))
        self.assertGreater(small_swirl[0], F(20436, 100))
        self.assertLess(small_swirl[1], F(20437, 100))
        self.assertGreater(earlier_ratio[0], F(28749, 100))
        self.assertLess(earlier_ratio[1], F(28751, 100))
        self.assertLess(small_swirl[1], earlier_ratio[0])
        self.assertGreater(F(512), small_swirl[1])

    def test_energy_ratio_is_exact_and_close_to_seven_eighths(self):
        c = F(512)
        new_energy_factor = F(7, 64) * c * c + F(1, 4)
        old_energy_factor = F(7, 64) * c * c + F(128 * 128, 4)
        self.assertEqual(new_energy_factor, F(114689, 4))
        self.assertEqual(old_energy_factor, F(32768))
        ratio = new_energy_factor / old_energy_factor
        self.assertEqual(ratio, F(114689, 131072))
        self.assertGreater(ratio, F(875, 1000))
        self.assertLess(ratio, F(876, 1000))
        self.assertEqual(1 - ratio, F(16383, 131072))

    def test_conditional_picone_margin(self):
        horizon = F(1, 120)
        source_floor = F(2470)
        initial_floor = F(117)
        linear_test_cost = 1 / horizon - source_floor * horizon / 3
        self.assertEqual(linear_test_cost, F(4073, 36))
        self.assertEqual(initial_floor - linear_test_cost, F(139, 36))
        old_cost = 1 / horizon - F(1281) * horizon / 3
        self.assertEqual(initial_floor - old_cost, F(67, 120))

    def test_matches_merged_canonical_launch_receipt(self):
        mean, derivative, excess = launch_receipt(1, 1, 1, 512)
        source = gaussian_launch_receipt(1, 1, 1, 512)
        for key, interval in (
            ("mean_compression", mean),
            ("mean_compression_derivative", derivative),
            ("riccati_excess_derivative_minus_mean_square", excess),
        ):
            self.assertEqual(F(source[key]["lower"]), interval[0])
            self.assertEqual(F(source[key]["upper"]), interval[1])

    def test_zero_swirl_is_not_an_admissible_observer(self):
        with self.assertRaises(ValueError):
            launch_receipt(1, 1, 0, 512)


if __name__ == "__main__":
    unittest.main()
