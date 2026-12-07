"""Independent polynomial/Gaussian integration of the weighted Hessian identity."""
from fractions import Fraction as F
import unittest

from q5_power_hessian_debt import (
    check_weighted_hessian_identity, high_power_hessian_debt_bound,
    weighted_identity_coefficients,
)


def add(*polys):
    result = {}
    for poly in polys:
        for power, coefficient in poly.items():
            result[power] = result.get(power, F(0)) + coefficient
    return {power: value for power, value in result.items() if value}


def scale(poly, value):
    return {power: coefficient * value for power, coefficient in poly.items()
            if coefficient * value}


def multiply(left, right):
    result = {}
    for a, x in left.items():
        for b, y in right.items():
            degree = tuple(i + j for i, j in zip(a, b))
            result[degree] = result.get(degree, F(0)) + x * y
    return {power: value for power, value in result.items() if value}


def power(poly, n):
    result = {(0,) * len(next(iter(poly))): F(1)}
    for _ in range(n):
        result = multiply(result, poly)
    return result


def derivative(poly):
    return {(degree[0] - 1,): coefficient * degree[0]
            for degree, coefficient in poly.items() if degree[0]}


def interval_integral(poly):
    return sum((2 * coefficient / (degree[0] + 1)
                for degree, coefficient in poly.items() if degree[0] % 2 == 0), F(0))


def gaussian_integral(poly, p, axes):
    result = F(0)
    for powers, coefficient in poly.items():
        term = coefficient
        for exponent, alpha in zip(powers, axes):
            if exponent % 2:
                term = F(0)
                break
            for odd in range(1, exponent, 2):
                term *= F(odd) / (p * alpha)
        result += term
    return result


class PowerHessianTests(unittest.TestCase):
    def test_quartic_and_p9_endpoint_coefficients(self):
        quartic = weighted_identity_coefficients(4)
        self.assertEqual((quartic["laplacian_weight"], quartic["hessian_weight"],
                          quartic["gradient_quartic_weight"]), (0, 64, 80))
        endpoint = weighted_identity_coefficients(9)
        self.assertEqual(endpoint["gradient_quartic_weight"], 0)
        self.assertEqual(endpoint["laplacian_weight"] + endpoint["hessian_weight"], 324)
        self.assertGreater(weighted_identity_coefficients(8)["gradient_quartic_weight"], 0)
        self.assertLess(weighted_identity_coefficients(365)["gradient_quartic_weight"], 0)

    def test_independent_compact_polynomial_integrals(self):
        # eta=(1-x²)^3 on [-1,1], positive inside and zero outside. It is C²
        # and all boundary terms in this finite identity vanish. No PDE claim.
        eta = {(0,): F(1), (2,): F(-3), (4,): F(3), (6,): F(-1)}
        first, second = derivative(eta), derivative(derivative(eta))
        for p in (4, 8, 9, 10, 12):
            a = interval_integral(multiply(power(eta, p - 2), power(second, 2)))
            i = interval_integral(multiply(power(eta, p - 4), power(first, 4)))
            c = add(scale(multiply(eta, second), 2 * p),
                    scale(power(first, 2), p * (p - 1)))
            j = interval_integral(multiply(power(eta, p - 4), power(c, 2)))
            receipt = check_weighted_hessian_identity(p, a, a, i, j)
            self.assertFalse(receipt["spatial_integrals_verified"])
            if p >= 9:
                unweighted_hessian = interval_integral(power(second, 2))
                self.assertLessEqual(j, 4 * p * p * unweighted_hessian)
                z = interval_integral(power(eta, p))
                debt = high_power_hessian_debt_bound(p, 1, z, 1, unweighted_hessian)
                self.assertGreaterEqual(debt["curvature_debt_upper"], j / (4 * (2 * p - 1) * z))

    def test_independent_anisotropic_gaussian_integrals(self):
        axes = [F(1, 3), F(2, 5), F(3, 2), F(4), F(1, 7)]
        d = len(axes)
        unit = {(0,) * d: F(1)}
        variables = [{tuple(int(i == j) for i in range(d)): F(1)}
                     for j in range(d)]
        # Derivatives divided by eta for eta=exp(-sum alpha_j y_j²/2).
        g = [scale(variables[j], -axes[j]) for j in range(d)]
        h = [[add(multiply(g[i], g[j]), scale(unit, -axes[i]) if i == j else {})
              for j in range(d)] for i in range(d)]
        lap = add(*(h[i][i] for i in range(d)))
        norm_grad = add(*(power(value, 2) for value in g))
        norm_hess = add(*(power(h[i][j], 2) for i in range(d) for j in range(d)))
        for p in (F(4), F(8), F(9), F(19, 2), F(10), F(365)):
            a = gaussian_integral(power(lap, 2), p, axes)
            b = gaussian_integral(norm_hess, p, axes)
            i = gaussian_integral(power(norm_grad, 2), p, axes)
            c = add(scale(lap, 2 * p), scale(norm_grad, p * (p - 1)))
            j = gaussian_integral(power(c, 2), p, axes)
            check_weighted_hessian_identity(p, a, b, i, j)
            self.assertNotEqual(a, b)
            coefficients = weighted_identity_coefficients(p)
            if p >= 9:
                self.assertLessEqual(j, coefficients["laplacian_weight"] * a
                                     + coefficients["hessian_weight"] * b)
            if p == 9:
                self.assertEqual(j, coefficients["laplacian_weight"] * a
                                  + coefficients["hessian_weight"] * b)

    def test_p365_constant_and_scope(self):
        receipt = high_power_hessian_debt_bound(365, "1/20", 2, 1, 3)
        self.assertEqual(receipt["hessian_debt_coefficient"], F(133225, 729))
        self.assertEqual(receipt["curvature_debt_upper"], F(133225, 729) * F(3, 800))
        self.assertTrue(receipt["already_bounds_debt_not_variance"])
        self.assertFalse(receipt["same_trajectory_norm_budgets_verified"])
        self.assertFalse(receipt["navier_stokes_blowup_proved"])

    def test_amplitude_and_parabolic_scaling(self):
        p = 9
        first = high_power_hessian_debt_bound(p, 2, 3, 5, 7)["curvature_debt_upper"]
        amplitude = F(2, 3)
        rescaled = high_power_hessian_debt_bound(
            p, 2, 3 * amplitude**p, 5 * amplitude, 7 * amplitude**2)
        self.assertEqual(rescaled["curvature_debt_upper"], first)
        # eta_lambda=lambda² eta(lambda Y) in dimension five.
        lam = F(3)
        spatial = high_power_hessian_debt_bound(
            p, 2, 3 * lam**(2*p-5), 5 * lam**2, 7 * lam**3)
        self.assertEqual(spatial["curvature_debt_upper"], lam**4 * first)

    def test_reject_false_moments_and_invalid_budgets(self):
        with self.assertRaises(ValueError):
            check_weighted_hessian_identity(9, 1, 1, 1, 0)
        with self.assertRaises(ValueError):
            check_weighted_hessian_identity(4, 1, -1, 1, 0)
        for p in (8, F(19, 2), True, 365.0):
            with self.assertRaises(ValueError):
                high_power_hessian_debt_bound(p, 1, 1, 1, 1)
        for arguments in ((9, -1, 1, 1, 1), (9, 1, 0, 1, 1),
                          (9, 1, 1, 0, 1), (9, 1, 1, 1, -1)):
            with self.assertRaises(ValueError):
                high_power_hessian_debt_bound(*arguments)


if __name__ == "__main__":
    unittest.main(verbosity=2)

