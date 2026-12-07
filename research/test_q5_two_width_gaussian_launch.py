"""Independent original-stress and Gaussian-moment checks of two-width launch."""

from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
import json
import unittest

try:
    from .q5_two_width_gaussian_launch import (
        _sqrt_bracket, gaussian_two_width_receipt, shape_grid_receipt)
except ImportError:
    from q5_two_width_gaussian_launch import (
        _sqrt_bracket, gaussian_two_width_receipt, shape_grid_receipt)


def clean(poly):
    return {key: value for key, value in poly.items() if value}


def add(*polys):
    result = {}
    for poly in polys:
        for powers, value in poly.items():
            result[powers] = result.get(powers, F(0)) + value
    return clean(result)


def scale(poly, coefficient):
    return clean({powers: coefficient * value for powers, value in poly.items()})


def mul(left, right):
    result = {}
    for a, x in left.items():
        for b, y in right.items():
            powers = tuple(i + j for i, j in zip(a, b))
            result[powers] = result.get(powers, F(0)) + x * y
    return clean(result)


def derivative(poly, coordinate):
    result = {}
    for powers, value in poly.items():
        if powers[coordinate]:
            reduced = list(powers)
            reduced[coordinate] -= 1
            result[tuple(reduced)] = value * powers[coordinate]
    return clean(result)


def variables(dimension):
    return tuple({tuple(int(i == j) for i in range(dimension)): F(1)}
                 for j in range(dimension))


X = variables(3)
ONE = {(0, 0, 0): F(1)}
RHO = add(mul(X[0], X[0]), mul(X[1], X[1]))


def meridional(a):
    planar = add(scale(ONE, -F(1, 2)), scale(mul(X[2], X[2]), a))
    return (mul(X[0], planar), mul(X[1], planar),
            mul(X[2], add(ONE, scale(RHO, -a))))


SWIRL = (scale(X[1], -1), X[0], {})


def gaussian_derivative(degree, rate):
    result = [F(1)]
    for _ in range(degree):
        updated = [F(0)] * (len(result) + 1)
        for j, value in enumerate(result):
            if j:
                updated[j - 1] += j * value
            updated[j + 1] -= 2 * rate * value
        result = updated
    return result


def fourier_polynomial(poly, physical_rate):
    # Fourier P(x)e^(-lambda |x|^2), after division by the scalar Gaussian.
    result = {}
    for powers, coefficient in poly.items():
        degree = sum(powers)
        if degree % 2:
            raise ValueError("only even-total-degree polynomials enter this stress test")
        rows = [gaussian_derivative(n, 1 / (4 * physical_rate)) for n in powers]
        for indices in product(*(range(len(row)) for row in rows)):
            value = coefficient * (-1) ** (degree // 2)
            value *= prod(row[j] for row, j in zip(rows, indices))
            result[indices] = result.get(indices, F(0)) + value
    return clean(result)


def contraction(left, right, physical_rate):
    return add(*(mul(mul(X[i], X[j]), fourier_polynomial(mul(left[i], right[j]), physical_rate))
                 for i in range(3) for j in range(3)))


def double_factorial(n):
    return prod(range(n, 0, -2))


def expectation(poly, variance, inverse_radius=False):
    result = F(0)
    for powers, coefficient in poly.items():
        if any(j % 2 for j in powers):
            continue
        n = sum(powers) // 2
        value = coefficient * prod(double_factorial(j - 1) for j in powers)
        if inverse_radius:
            if len(powers) != 3:
                raise ValueError("inverse-radius formula here is three-dimensional")
            value *= variance ** (n - 1) / (2 * n + 1)
        else:
            value *= variance ** n
        result += value
    return result


def gaussian_laplacian(poly, rate, dimension):
    coords = variables(dimension)
    q = add(*(mul(x, x) for x in coords))
    return add(*(derivative(derivative(poly, j), j) for j in range(dimension)),
               scale(add(*(mul(x, derivative(poly, j)) for j, x in enumerate(coords))), -4 * rate),
               mul(poly, add(scale(q, 4 * rate ** 2),
                             {(0,) * dimension: -2 * dimension * rate})))


class TwoWidthLaunchChecks(unittest.TestCase):
    def test_original_fields_are_divergence_free_with_independent_widths(self):
        for a, beta in ((F(1, 4), F(2)), (F(5, 4), F(1)), (F(14), F(3, 2))):
            for field, rate in ((meridional(a), a), (SWIRL, beta)):
                divergence = add(*(add(derivative(v, j), scale(mul(X[j], v), -2 * rate))
                                   for j, v in enumerate(field)))
                self.assertEqual(divergence, {})

    def test_pressure_coefficients_from_original_cartesian_stress(self):
        for a, beta in ((F(1, 4), F(1)), (F(1), F(1)), (F(5, 4), F(1)),
                        (F(9, 2), F(2)), (F(14), F(1))):
            t = a / beta
            qm = contraction(meridional(a), meridional(a), 2 * a)
            variance = 8 * a * beta / (a + 2 * beta)
            integral = expectation(mul(RHO, qm), variance, inverse_radius=True)
            expected = (7 * t ** 2 - 24 * t - 48) / (28 * (t + 2) ** 2)
            self.assertEqual((t + 2) * integral / 4, expected)
            cross = add(contraction(meridional(a), SWIRL, a + beta),
                        contraction(SWIRL, meridional(a), a + beta))
            self.assertEqual(cross, {})
            qs = contraction(SWIRL, SWIRL, 2 * beta)
            self.assertEqual(F(3, 4) * expectation(mul(RHO, qs), F(8, 3) * beta,
                                                 inverse_radius=True), F(4, 5))
            test_poly = add(scale(ONE, 2), scale(RHO, -8 * beta))
            self.assertEqual(fourier_polynomial(test_poly, 4 * beta), scale(RHO, 1 / (8 * beta)))

    def test_lifted_moments_and_full_viscosity_from_direct_laplacians(self):
        coords = variables(5)
        q = add(*(mul(x, x) for x in coords))
        for a, beta in ((F(1, 4), F(1)), (F(1), F(1)), (F(5, 4), F(1)),
                        (F(9, 2), F(2)), (F(14), F(1))):
            t, combined = a / beta, a + 4 * beta
            poly = add({(0,) * 5: -F(1, 2)}, scale(mul(coords[4], coords[4]), a))
            raw_mean = expectation(poly, 1 / (2 * combined))
            self.assertEqual(raw_mean, -2 * beta / combined)
            self.assertEqual(raw_mean ** 2 * (4 * beta / combined) ** 5, 4096 / (t + 4) ** 7)
            raw_second = expectation(mul(poly, poly), 1 / (4 * (a + 2 * beta)))
            self.assertEqual(raw_second, (3 * t ** 2 + 8 * t + 16) / (16 * (t + 2) ** 2))
            delta_a_over_m = -expectation(gaussian_laplacian(poly, a, 5),
                                          1 / (2 * combined)) / raw_mean
            delta_eta = add(scale(q, 4 * beta ** 2), {(0,) * 5: -10 * beta})
            a_delta_eta_over_m = -expectation(mul(poly, delta_eta),
                                              1 / (2 * combined)) / raw_mean
            self.assertEqual(delta_a_over_m, 56 * a * beta / combined)
            self.assertEqual(a_delta_eta_over_m, beta * (15 + 7 * a / combined) / 2)
            self.assertEqual(-delta_a_over_m - 4 * a_delta_eta_over_m + 30 * beta,
                             -70 * a * beta / combined)

    def test_radical_intervals_and_equal_width_reduction(self):
        for value in (F(1, 7), F(25, 4), F(6), F(21, 4), F(1, 10 ** 28)):
            lower, upper = _sqrt_bracket(value, 12)
            self.assertLessEqual(lower ** 2, value)
            self.assertGreaterEqual(upper ** 2, value)
            self.assertLessEqual(upper - lower, F(1, 10 ** 12))
        result = gaussian_two_width_receipt(1, 1, 1, 128, 512)
        for key, lower, upper in (("mean_compression", 117, 118),
                                  ("mean_compression_derivative", 15025, 15026),
                                  ("riccati_excess_derivative_minus_mean_square", 1281, 1282)):
            self.assertGreater(F(result[key]["lower"]), lower)
            self.assertLess(F(result[key]["upper"]), upper)
        self.assertEqual(F(result["mean_square"]), F(4096, 78125) * 512 ** 2)

    def test_exact_finite_grid_certifies_three_different_objectives(self):
        result = shape_grid_receipt()
        self.assertEqual(result["inventory_count"], 64)
        expected = (("riccati_excess_derivative_minus_mean_square", "9/4", "maximum"),
                    ("dimensionless_excess_over_mean_square", "14", "maximum"),
                    ("conditional_constant_excess_linear_threshold", "5/4", "minimum"))
        for key, ratio, direction in expected:
            entry = result["objectives"][key]
            self.assertEqual(entry["winner_ratio"], ratio)
            self.assertTrue(entry[f"strict_grid_{direction}_certified"])
        for flag in ("continuous_shape_optimum_verified", "quantitative_persistence_time_verified",
                     "navier_stokes_blowup_proved"):
            self.assertFalse(result[flag])

    def test_directed_threshold_bounds_and_specific_conditional_picone_target(self):
        result = gaussian_two_width_receipt(1, F(5, 4), 1, 128, 512)
        m, f = result["mean_compression"], result["riccati_excess_derivative_minus_mean_square"]
        self.assertGreater(F(m["lower"]), F(494, 5))
        self.assertLess(F(m["upper"]), F(989, 10))
        self.assertGreater(F(f["lower"]), 10119)
        self.assertLess(F(f["upper"]), 10120)
        threshold = result["conditional_constant_excess_linear_threshold"]
        lo, hi = F(threshold["lower"]), F(threshold["upper"])
        self.assertLessEqual(F(f["lower"]) * lo ** 2 / 3 + F(m["lower"]) * lo - 1, 0)
        self.assertGreaterEqual(F(f["upper"]) * hi ** 2 / 3 + F(m["upper"]) * hi - 1, 0)
        self.assertLess(hi, F(1, 125))
        cost = 125 - F(10119, 375)
        self.assertEqual(cost, F(12252, 125))
        self.assertEqual(F(494, 5) - cost, F(98, 125))
        self.assertFalse(result["quantitative_persistence_time_verified"])

    def test_exact_mean_for_maximal_absolute_grid_excess(self):
        result = gaussian_two_width_receipt(1, F(9, 4), 1, 128, 512)
        self.assertEqual(result["mean_compression"]["lower"], str(F(4194304, 78125)))
        self.assertEqual(result["mean_compression"]["lower"], result["mean_compression"]["upper"])
        self.assertGreater(F(result["riccati_excess_derivative_minus_mean_square"]["lower"]), 19486)

    def test_positive_total_pressure_seed_and_conditional_target(self):
        result = gaussian_two_width_receipt(1, 6, 1, 16, 512)
        self.assertEqual(result["meridional_canonical_pressure_average"],
                         {"lower": str(F(1920, 7)), "upper": str(F(1920, 7))})
        self.assertEqual(result["strain_second_moment"], {"lower": "1376", "upper": "1376"})
        self.assertEqual(F(result["mean_square"]), F(1073741824, 10000000))
        for key, lower, upper in (("mean_compression", F(259, 25), F(1037, 100)),
                                  ("pressure_swirl_source", 255, 256),
                                  ("riccati_excess_derivative_minus_mean_square", 8700, 8701)):
            self.assertGreater(F(result[key]["lower"]), lower)
            self.assertLess(F(result[key]["upper"]), upper)
        self.assertTrue(result["positive_pressure_swirl_source_from_formula"])
        self.assertTrue(result["positive_riccati_excess_from_formula"])
        self.assertLess(F(result["conditional_constant_excess_linear_threshold"]["upper"]), F(1, 59))
        self.assertEqual(59 - F(8700, 177), F(581, 59))
        self.assertEqual(F(259, 25) - F(581, 59), F(756, 1475))
        self.assertFalse(result["quantitative_persistence_time_verified"])

    def test_ns_scaling_preserves_relative_objective_and_scales_threshold(self):
        base = gaussian_two_width_receipt(1, F(5, 4), 1, 128, 512)
        lam = F(3, 2)
        changed = gaussian_two_width_receipt(1, F(5, 4) * lam ** 2, lam ** 2,
                                             128 * lam ** 2, 512 * lam ** 2)
        for key, degree in (("mean_compression", 2), ("mean_compression_derivative", 4),
                            ("riccati_excess_derivative_minus_mean_square", 4),
                            ("dimensionless_excess_over_mean_square", 0)):
            for endpoint in ("lower", "upper"):
                self.assertEqual(F(changed[key][endpoint]), lam ** degree * F(base[key][endpoint]))
        # Fixed absolute radical precision means the threshold brackets need not
        # be identical after scaling, but must have a nonempty scaled overlap.
        key = "conditional_constant_excess_linear_threshold"
        self.assertLessEqual(F(changed[key]["lower"]), F(base[key]["upper"]) / lam ** 2)
        self.assertGreaterEqual(F(changed[key]["upper"]), F(base[key]["lower"]) / lam ** 2)

    def test_pure_swirl_negative_strain_and_invalid_inputs(self):
        pure = gaussian_two_width_receipt(1, 2, 1, 2, 0)
        self.assertIsNone(pure["dimensionless_excess_over_mean_square"])
        self.assertIsNone(pure["conditional_constant_excess_linear_threshold"])
        self.assertLess(F(pure["mean_compression_derivative"]["upper"]), 0)
        negative = gaussian_two_width_receipt(1, 2, 1, 2, -512)
        self.assertLess(F(negative["mean_compression"]["upper"]), 0)
        self.assertGreater(F(negative["full_viscous_term"]["lower"]), 0)
        for args in ((0, 1, 1, 1, 1), (1, 0, 1, 1, 1), (1, 1, 0, 1, 1),
                     (1, 1, 1, 0, 1), (1, 1, 1, True, 1), (1, 1, 1, .5, 1)):
            with self.assertRaises(ValueError):
                gaussian_two_width_receipt(*args)
        for values in ([], [0], [1, 1], [1] * 257, iter([1])):
            with self.assertRaises(ValueError):
                shape_grid_receipt(values)

    def test_checked_in_inventory_replays_exactly(self):
        path = Path(__file__).parent / "fixtures" / "q5_two_width_gaussian_launch.json"
        self.assertEqual(json.loads(path.read_text()), {
            "shape_grid": shape_grid_receipt(),
            "positive_pressure_seed": gaussian_two_width_receipt(1, 6, 1, 16, 512)})


if __name__ == "__main__":
    unittest.main(verbosity=2)
