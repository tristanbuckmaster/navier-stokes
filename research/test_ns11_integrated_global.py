"""Independent exact LP vertex checks for a global negative-source budget."""
from fractions import Fraction as F
import itertools
import random
import unittest

from signed_picone_global import (
    check_global_allocation, check_global_integrated_witness,
    minimize_global_source_budget,
)
from signed_picone_integrated import check_integrated_witness


def exhaustive_vertex_minimum(lower, upper, mass, budget):
    """Enumerate every vertex of the piecewise-affine negative-mass simplex.

    This does not use the optimizer's heap, marginal ordering, or dual formula.
    A vertex fixes every coordinate to zero/a kink, or fixes all but one and
    spends the remaining budget on that last coordinate.
    """
    n = len(mass)
    kinks = [max(F(0), -value) for value in mass]
    candidates = set()
    for values in itertools.product(*[(F(0), kink) for kink in kinks]):
        if sum(values, F(0)) <= budget:
            candidates.add(values)
    for free in range(n):
        others = [index for index in range(n) if index != free]
        for fixed in itertools.product(*[(F(0), kinks[index]) for index in others]):
            remaining = budget - sum(fixed, F(0))
            if remaining < 0:
                continue
            values = [F(0)] * n
            values[free] = remaining
            for index, value in zip(others, fixed):
                values[index] = value
            candidates.add(tuple(values))
    values = []
    for negative in candidates:
        positive = [max(F(0), bound + value) for bound, value in zip(mass, negative)]
        values.append(sum((lo * pos - hi * neg for lo, hi, pos, neg
                           in zip(lower, upper, positive, negative)), F(0)))
    return min(values)


class GlobalSourceTests(unittest.TestCase):
    def test_exact_picone_fixture_improves_repeated_global_cap(self):
        times, coefficients, masses = [0, F(1, 2), 1], [1, 1], [F(1, 2)] * 2
        values, initial, budget = [1, F(1, 2), 0], F(39, 40), F(1, 8)
        result = check_global_integrated_witness(
            times, coefficients, masses, budget, values, initial)
        repeated = check_integrated_witness(
            times, coefficients, masses, [budget] * 2, values, initial)
        self.assertEqual(result.kinetic_cost, F(1))
        self.assertEqual(result.source_receipt.lower_bound, F(1, 32))
        self.assertEqual(result.scalar_receipt.cost, F(31, 32))
        self.assertEqual(result.scalar_receipt.margin, F(1, 160))
        self.assertTrue(result.scalar_receipt.strict_margin_positive)
        self.assertEqual(repeated.scalar_receipt.cost, F(1))
        self.assertFalse(repeated.scalar_receipt.strict_margin_positive)
        self.assertFalse(result.as_dict()["navier_stokes_blowup_proved"])

    def test_integrated_witness_units_and_validation(self):
        first = check_global_integrated_witness([0, 1], [1], [2], 1, [1, 0], 0)
        stretched = check_global_integrated_witness(
            [0, 2], [F(1, 2)], [2], 1, [1, 0], 0)
        self.assertEqual(first.scalar_receipt.cost, stretched.scalar_receipt.cost)
        for args in (([0, 1], [1], [], 1, [1, 0], 0),
                     ([0, 0], [1], [1], 1, [1, 0], 0),
                     ([0, 1], [0], [1], 1, [1, 0], 0),
                     ([0, 1], [1], [1], 1, [0, 1], 0)):
            with self.assertRaises(ValueError):
                check_global_integrated_witness(*args)

    def test_one_cell_recovers_sharp_scalar_formula(self):
        for lo in range(3):
            for hi in range(lo, 4):
                for mass in range(-3, 4):
                    for budget in range(4):
                        result = minimize_global_source_budget([lo], [hi], [mass], budget)
                        expected = lo * max(0, mass + budget) - hi * budget
                        self.assertEqual(result.lower_bound, expected)

    def test_global_budget_is_stronger_than_charging_it_to_each_cell(self):
        result = minimize_global_source_budget([1, 2], [4, 3], [2, 2], 1)
        self.assertEqual(result.negative_masses, (F(1), F(0)))
        self.assertEqual(result.positive_masses, (F(3), F(2)))
        self.assertEqual(result.lower_bound, F(3))
        self.assertEqual(result.dual_threshold, F(3))
        repeated_budget_bound = (1 * (2 + 1) - 4) + (2 * (2 + 1) - 3)
        self.assertEqual(repeated_budget_bound, 2)
        self.assertGreater(result.lower_bound, repeated_budget_bound)

    def test_finite_high_gain_then_best_unbounded_gain(self):
        cases = [
            (F(1, 2), (F(1, 2), F(0)), F(-2), F(4)),
            (F(1), (F(1), F(0)), F(-4), F(4)),
            (F(2), (F(1), F(1)), F(-6), F(2)),
            (F(5), (F(1), F(4)), F(-12), F(2)),
        ]
        for budget, allocation, bound, threshold in cases:
            result = minimize_global_source_budget([3, 0], [4, 2], [-1, 0], budget)
            self.assertEqual(result.negative_masses, allocation)
            self.assertEqual(result.lower_bound, bound)
            self.assertEqual(result.dual_threshold, threshold)

    def test_constant_weights_and_unused_zero_value_budget(self):
        result = minimize_global_source_budget([3, 1], [3, 1], [-2, 1], 3)
        self.assertEqual(result.lower_bound, F(-5))
        self.assertEqual(result.dual_threshold, F(0))
        # Spending only two of the three allowed units is also optimal.
        alternate = check_global_allocation([3, 1], [3, 1], [-2, 1], 3, [2, 0], 0)
        self.assertEqual(alternate.lower_bound, result.lower_bound)
        zero = minimize_global_source_budget([0, 0], [0, 0], [-100, 10], F(7, 3))
        self.assertEqual(zero.lower_bound, 0)
        self.assertEqual(zero.dual_value, 0)

    def test_zero_budget_and_very_negative_mass_lower(self):
        zero = minimize_global_source_budget([2, 1], [9, 3], [-99, 2], 0)
        self.assertEqual(zero.negative_masses, (F(0), F(0)))
        self.assertEqual(zero.positive_masses, (F(0), F(2)))
        self.assertEqual(zero.lower_bound, F(2))
        bounded = minimize_global_source_budget([1], [4], [-99], 3)
        self.assertEqual(bounded.positive_masses, (F(0),))
        self.assertEqual(bounded.lower_bound, F(-12))

    def test_tied_marginals_have_multiple_certified_optima(self):
        result = minimize_global_source_budget([1, 1], [3, 3], [0, 0], 1)
        self.assertEqual(result.negative_masses, (F(1), F(0)))
        alternate = check_global_allocation([1, 1], [3, 3], [0, 0], 1, [0, 1], 2)
        self.assertEqual(alternate.lower_bound, result.lower_bound)

    def test_independent_exact_vertex_enumeration(self):
        rng = random.Random(20261207)
        checked = 0
        for n in range(1, 5):
            for _ in range(80):
                lower = [F(rng.randrange(5), rng.randrange(1, 4)) for _ in range(n)]
                upper = [value + F(rng.randrange(5), rng.randrange(1, 4))
                         for value in lower]
                mass = [F(rng.randrange(-5, 6), rng.randrange(1, 4)) for _ in range(n)]
                budget = F(rng.randrange(9), rng.randrange(1, 4))
                result = minimize_global_source_budget(lower, upper, mass, budget)
                oracle = exhaustive_vertex_minimum(lower, upper, mass, budget)
                self.assertEqual(result.lower_bound, oracle)
                self.assertEqual(result.lower_bound, result.dual_value)
                self.assertLessEqual(sum(result.negative_masses, F(0)), budget)
                checked += 1
        self.assertEqual(checked, 320)

    def test_scaling_and_permutation(self):
        lower, upper, mass, budget = [F(1), F(2)], [F(4), F(3)], [F(-1), F(2)], F(3)
        base = minimize_global_source_budget(lower, upper, mass, budget)
        source_scale, weight_scale = F(7, 3), F(5, 2)
        scaled_source = minimize_global_source_budget(
            lower, upper, [source_scale * value for value in mass], source_scale * budget)
        scaled_weight = minimize_global_source_budget(
            [weight_scale * value for value in lower],
            [weight_scale * value for value in upper], mass, budget)
        permuted = minimize_global_source_budget(lower[::-1], upper[::-1], mass[::-1], budget)
        self.assertEqual(scaled_source.lower_bound, source_scale * base.lower_bound)
        self.assertEqual(scaled_weight.lower_bound, weight_scale * base.lower_bound)
        self.assertEqual(permuted.lower_bound, base.lower_bound)

    def test_value_is_nonincreasing_and_convex_in_budget(self):
        values = [minimize_global_source_budget([3, 0], [4, 2], [-1, 0], F(i, 2)).lower_bound
                  for i in range(9)]
        self.assertTrue(all(a >= b for a, b in zip(values, values[1:])))
        self.assertTrue(all(a - 2 * b + c >= 0
                            for a, b, c in zip(values, values[1:], values[2:])))

    def test_independent_certificate_rejects_wrong_allocation_and_dual(self):
        inputs = ([1, 2], [4, 3], [2, 2], 1)
        with self.assertRaisesRegex(ValueError, "primal-dual"):
            check_global_allocation(*inputs, [0, 1], 3)
        with self.assertRaisesRegex(ValueError, "primal-dual"):
            check_global_allocation(*inputs, [1, 0], 4)
        with self.assertRaisesRegex(ValueError, "unbounded marginal"):
            check_global_allocation(*inputs, [1, 0], 2)
        for allocation in ([2, 0], [-1, 1], [0]):
            with self.assertRaises(ValueError):
                check_global_allocation(*inputs, allocation, 3)

    def test_invalid_inputs_and_evidence_boundary(self):
        for inputs in (([], [], [], 1), ([1], [0], [0], 1),
                       ([-1], [1], [0], 1), ([0], [1], [], 1),
                       ([0], [1], [0], -1), ([False], [1], [0], 1),
                       ([0], [1.0], [0], 1)):
            with self.assertRaises(ValueError):
                minimize_global_source_budget(*inputs)
        report = minimize_global_source_budget([1], [2], [3], 1).as_dict()
        self.assertTrue(report["exact_primal_dual_equality"])
        self.assertFalse(report["same_trajectory_source_constraints_verified"])
        self.assertFalse(report["navier_stokes_blowup_proved"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
