"""Exact field controls and directed-arithmetic checks for the range receiver."""

from fractions import Fraction as F
from itertools import combinations
from math import prod
import unittest

try:
    from .q5_oscillation_curvature import (
        oscillation_curvature_debt_upper, oscillation_enstrophy_budget)
    from .q5_physical_enstrophy_bridge import curvature_budget_from_enstrophy
except ImportError:
    from q5_oscillation_curvature import (
        oscillation_curvature_debt_upper, oscillation_enstrophy_budget)
    from q5_physical_enstrophy_bridge import curvature_budget_from_enstrophy


def multiply(a, b):
    result = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def derivative(a):
    return [i * a[i] for i in range(1, len(a))] or [F(0)]


def integrate(*factors):
    polynomial = [F(1)]
    for factor in factors:
        polynomial = multiply(polynomial, factor)
    return sum((2 * value / (index + 1) for index, value in enumerate(polynomial)
                if index % 2 == 0), F(0))


def tensor_moments(factors):
    """Integrate original derivative terms for eta=product f_i on [-1,1]^d.

    Inputs used below vanish to fourth order at the endpoints. Extension by
    zero is C3, which suffices for these identities and the H2 approximation.
    """
    d = len(factors)
    first = [derivative(f) for f in factors]
    second = [derivative(f) for f in first]
    p4 = [integrate(f, f, f, f) for f in factors]
    p2 = [integrate(f, f) for f in factors]
    i = [integrate(f, f, g, g) for f, g in zip(factors, first)]
    l = [integrate(f, f, f, h) for f, h in zip(factors, second)]
    weighted_h = [integrate(f, f, h, h) for f, h in zip(factors, second)]
    g4 = [integrate(g, g, g, g) for g in first]
    gh = [integrate(f, h, g, g) for f, g, h in zip(factors, first, second)]
    g2 = [integrate(g, g) for g in first]
    h2 = [integrate(h, h) for h in second]
    others = lambda weights, *indices: prod(
        (weights[k] for k in range(d) if k not in indices), start=F(1))
    mass = prod(p4, start=F(1))
    fisher = sum((i[k] * others(p4, k) for k in range(d)), F(0))
    lap_square = sum((weighted_h[k] * others(p4, k) for k in range(d)), F(0))
    mixed = sum((gh[k] * others(p4, k) for k in range(d)), F(0))
    gradient = sum((g4[k] * others(p4, k) for k in range(d)), F(0))
    hessian = sum((h2[k] * others(p2, k) for k in range(d)), F(0))
    for k, j in combinations(range(d), 2):
        lap_square += 2 * l[k] * l[j] * others(p4, k, j)
        mixed += (l[k] * i[j] + l[j] * i[k]) * others(p4, k, j)
        gradient += 2 * i[k] * i[j] * others(p4, k, j)
        hessian += 2 * g2[k] * g2[j] * others(p2, k, j)
    # Direct expansion of the original centered expression W, not the
    # positive Hessian identity used to prove its upper bound.
    curvature = ((64 * lap_square + 192 * mixed + 144 * gradient) / mass
                 - 144 * (fisher / mass) ** 2)
    return mass, gradient, hessian, curvature


class OscillationCurvatureTests(unittest.TestCase):
    bump = tuple(map(F, (1, 0, -4, 0, 6, 0, -4, 0, 1)))

    def test_shifted_integration_by_parts_with_nondecaying_constant(self):
        for factor in ([F(1)], [F(0), F(1)], [F(1), F(1, 2)]):
            f = multiply(self.bump, factor)
            first, second = derivative(f), derivative(derivative(f))
            gradient_fourth = integrate(first, first, first, first)
            for center in (F(-3), F(0), F(1, 2), F(7, 3)):
                shifted = f.copy()
                shifted[0] -= center
                self.assertEqual(gradient_fourth,
                                 -3 * integrate(shifted, second, first, first))
            self.assertEqual(integrate(second, first, first), 0)

    def test_independent_compact_fields_in_one_two_and_five_dimensions(self):
        for dimension in (1, 2, 5):
            for sign in (1, -1):
                factors = [list(self.bump) for _ in range(dimension)]
                factors[0] = [sign * c for c in factors[0]]
                mass, gradient, hessian, curvature = tensor_moments(factors)
                self.assertGreater(curvature, 0)
                self.assertLessEqual(gradient, F(9, 4) * hessian)
                self.assertLessEqual(curvature, 244 * hessian / mass)
                bounds = (0, 1) if sign > 0 else (-1, 0)
                receipt = oscillation_curvature_debt_upper(
                    F(3, 5), mass, *bounds, hessian)
                self.assertGreaterEqual(receipt["curvature_debt_upper"],
                                        F(3, 5) ** 2 * curvature / 28)

    def test_signed_field_and_symmetric_range_recover_old_bound(self):
        factors = [multiply(self.bump, [F(0), F(1)]), list(self.bump)]
        mass, gradient, hessian, curvature = tensor_moments(factors)
        self.assertGreater(curvature, 0)
        self.assertLessEqual(gradient, 9 * hessian)
        self.assertLessEqual(curvature, 784 * hessian / mass)
        receipt = oscillation_curvature_debt_upper(F(2, 3), 4, -3, 3, 5)
        self.assertEqual(receipt["curvature_debt_upper"],
                         28 * F(2, 3) ** 2 * 9 * 5 / 4)

    def test_one_signed_physical_coefficient_and_exact_improvement(self):
        old = curvature_budget_from_enstrophy(F(2, 3), 4, 3, 5, F(1, 2), F(-1, 3))
        for bounds in ((0, 3), (-3, 0)):
            new = oscillation_enstrophy_budget(
                F(2, 3), 4, *bounds, 5, F(1, 2), F(-1, 3))
            self.assertEqual(new["curvature_debt_integral_upper"], F(1525, 28))
            self.assertEqual(new["curvature_debt_integral_upper"],
                             F(61, 196) * old["curvature_debt_integral_upper"])
            self.assertEqual(new["reduced_viscous_enstrophy_dissipation_upper"], F(25, 6))
            for key in ("input_enclosures_validated", "same_trajectory_validated",
                        "navier_stokes_solution_constructed", "blowup_claim"):
                self.assertFalse(new[key])

    def test_range_enclosure_and_all_physical_directions(self):
        def debt(lower=0, upper=2, mass=3, start=5, end=1, stretch=2):
            return oscillation_enstrophy_budget(
                1, mass, lower, upper, start, end, stretch)["curvature_debt_integral_upper"]
        baseline = debt()
        self.assertGreater(debt(lower=-1), baseline)
        self.assertGreater(debt(upper=3), baseline)
        self.assertGreater(debt(start=6), baseline)
        self.assertGreater(debt(stretch=3), baseline)
        self.assertLess(debt(end=2), baseline)
        self.assertLess(debt(mass=4), baseline)
        for lower in (F(-3), F(-1), F(0)):
            for upper in (F(0), F(1), F(2), F(4)):
                if lower == upper:
                    continue
                new = debt(lower, upper)
                old = curvature_budget_from_enstrophy(
                    1, 3, max(-lower, upper), 5, 1, 2)["curvature_debt_integral_upper"]
                self.assertLessEqual(new, old)

    def test_ns_scaling_spatial_and_integrated(self):
        scale = F(7, 5)
        base = oscillation_curvature_debt_upper(F(2, 3), 3, -1, 2, 5)
        scaled = oscillation_curvature_debt_upper(
            F(2, 3), 3 * scale ** 3, -scale ** 2, 2 * scale ** 2, 5 * scale ** 3)
        self.assertEqual(scaled["curvature_debt_upper"], scale ** 4 * base["curvature_debt_upper"])
        base = oscillation_enstrophy_budget(F(2, 3), 3, -1, 2, 5, 1, 2)
        scaled = oscillation_enstrophy_budget(
            F(2, 3), 3 * scale ** 3, -scale ** 2, 2 * scale ** 2,
            5 * scale, scale, 2 * scale)
        self.assertEqual(scaled["curvature_debt_integral_upper"],
                         scale ** 2 * base["curvature_debt_integral_upper"])

    def test_invalid_bounds_and_unsupported_input_types(self):
        for bounds in ((1, 2), (-2, -1), (1, -1), (0, 0)):
            with self.assertRaises(ValueError):
                oscillation_curvature_debt_upper(1, 1, *bounds, 1)
        for args in ((-1, 1, 0, 1, 1), (1, 0, 0, 1, 1), (1, 1, 0, 1, -1)):
            with self.assertRaises(ValueError):
                oscillation_curvature_debt_upper(*args)
        for args in ((0, 1, 0, 1, 1, 0, 0), (1, 1, 0, 1, 1, -1, 0),
                     (1, 1, 0, 1, 1, 2, 0)):
            with self.assertRaises(ValueError):
                oscillation_enstrophy_budget(*args)
        for value in (True, 0.5, "1e-4", "nan"):
            with self.assertRaises(ValueError):
                oscillation_curvature_debt_upper(1, 1, 0, value, 1)
        self.assertEqual(oscillation_curvature_debt_upper(0, 1, 0, 1, 1)
                         ["curvature_debt_upper"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
