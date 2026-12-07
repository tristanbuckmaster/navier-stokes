"""Independent primal breakpoint checks for strict signed-source frontiers."""
from fractions import Fraction as F
import itertools
import random
import unittest

from signed_picone_frontier import (
    check_budget_frontier, integrated_witness_budget_frontier,
    source_budget_frontier,
)
from signed_picone_global import minimize_global_source_budget


def exhaustive_primal_frontier(lower, upper, mass, offset):
    """Minimize total negative mass at exact zero margin by region vertices.

The source benefit is affine between each coordinate's zero and kink. At a
vertex with the benefit fixed, all but one coordinate are at zero/a kink.
Enumerate those choices and solve the remaining one-dimensional equation.
This oracle uses neither marginal ordering nor the dual threshold formula.
"""
    kinks = [max(F(0), -value) for value in mass]
    margin = offset + sum((lo * max(F(0), value)
                           for lo, value in zip(lower, mass)), F(0))
    if margin <= 0:
        return "none", None

    def benefit(index, negative):
        return ((upper[index] - lower[index]) * negative
                + lower[index] * min(negative, kinks[index]))

    candidates = []
    for free in range(len(mass)):
        others = [index for index in range(len(mass)) if index != free]
        for fixed in itertools.product(*[(F(0), kinks[index]) for index in others]):
            remaining = margin - sum((benefit(index, value)
                                      for index, value in zip(others, fixed)), F(0))
            if remaining < 0:
                continue
            solutions = []
            high, low, kink = upper[free], upper[free] - lower[free], kinks[free]
            if remaining == 0:
                solutions.append(F(0))
            if high > 0 and remaining <= high * kink:
                solutions.append(remaining / high)
            if low > 0 and remaining >= high * kink:
                solutions.append(kink + (remaining - high * kink) / low)
            for negative in solutions:
                if benefit(free, negative) != remaining:
                    raise ArithmeticError("oracle branch solution is inconsistent")
                candidates.append(sum(fixed, F(0)) + negative)
    return ("finite", min(candidates)) if candidates else ("unlimited", None)


class GlobalFrontierTests(unittest.TestCase):
    def test_exact_p1_budget_target_and_strict_boundary(self):
        result = integrated_witness_budget_frontier(
            [0, F(1, 2), 1], [1, 1], [F(1, 2), F(1, 2)],
            [1, F(1, 2), 0], F(39, 40),
        )
        self.assertEqual(result.kinetic_cost, 1)
        self.assertEqual(result.frontier.zero_budget_margin, F(1, 10))
        self.assertEqual(result.frontier.critical_budget, F(2, 15))
        self.assertEqual(result.frontier.boundary_source_receipt.dual_threshold, F(3, 4))
        self.assertTrue(result.frontier.admits_budget(F(1, 8)))
        self.assertFalse(result.frontier.admits_budget(F(2, 15)))
        self.assertFalse(result.frontier.admits_budget(F(7, 50)))
        self.assertFalse(result.as_dict()["navier_stokes_blowup_proved"])
        self.assertFalse(result.as_dict()["witness_optimized"])

    def test_no_positive_margin_even_at_zero(self):
        for offset in [F(-3), F(-2)]:
            receipt = source_budget_frontier([1], [3], [2], offset)
            self.assertEqual(receipt.kind, "none")
            self.assertIsNone(receipt.critical_budget)
            self.assertFalse(receipt.admits_budget(0))
            self.assertFalse(receipt.admits_budget(100))

    def test_unlimited_constant_and_zero_weights(self):
        for lower, mass, offset, limit in [
            ([2, 1], [-1, 1], F(2), F(1)),
            ([0, 0], [-100, 3], F(1, 3), F(1, 3)),
        ]:
            receipt = source_budget_frontier(lower, lower, mass, offset)
            self.assertEqual(receipt.kind, "unlimited")
            self.assertEqual(receipt.limiting_margin, limit)
            self.assertTrue(receipt.admits_budget(F(10**30)))

    def test_zero_limit_is_finite_with_zero_plateau(self):
        receipt = source_budget_frontier([2, 0, 1], [2, 0, 1], [-1, -100, -3], 5)
        self.assertEqual(receipt.kind, "finite")
        self.assertEqual(receipt.critical_budget, 4)
        self.assertEqual(receipt.limiting_margin, 0)
        self.assertEqual(receipt.boundary_source_receipt.dual_threshold, 1)
        for budget in [4, 5, 1000]:
            source = minimize_global_source_budget([2, 0, 1], [2, 0, 1], [-1, -100, -3], budget)
            self.assertEqual(5 + source.lower_bound, 0)
            self.assertFalse(receipt.admits_budget(budget))

    def test_finite_prefix_then_unbounded_tail(self):
        for margin, expected in [(F(2), F(1, 2)), (F(4), F(1)), (F(7), F(5, 2))]:
            receipt = source_budget_frontier([3, 0], [4, 2], [-1, 0], margin)
            self.assertEqual(receipt.critical_budget, expected)
            self.assertEqual(margin + receipt.boundary_source_receipt.lower_bound, 0)

    def test_ties_and_permutation_preserve_frontier(self):
        first = source_budget_frontier([1, 2, 1], [3, 4, 3], [-1, 2, 0], 2)
        second = source_budget_frontier([1, 2, 1][::-1], [3, 4, 3][::-1], [-1, 2, 0][::-1], 2)
        self.assertEqual(first.critical_budget, second.critical_budget)
        self.assertEqual(first.zero_budget_margin, second.zero_budget_margin)

    def test_exact_independent_primal_breakpoints(self):
        rng = random.Random(2026120702)
        counts = {"none": 0, "finite": 0, "unlimited": 0}
        for n in range(1, 5):
            for index in range(64):
                lower = [F(rng.randrange(5), rng.randrange(1, 4)) for _ in range(n)]
                upper = (lower[:] if index % 3 == 0 else
                         [lo + F(rng.randrange(4), rng.randrange(1, 4)) for lo in lower])
                mass = [F(rng.randrange(-5, 6), rng.randrange(1, 4)) for _ in range(n)]
                offset = F(rng.randrange(-5, 9), rng.randrange(1, 4))
                receipt = source_budget_frontier(lower, upper, mass, offset)
                expected_kind, expected_budget = exhaustive_primal_frontier(lower, upper, mass, offset)
                self.assertEqual((receipt.kind, receipt.critical_budget), (expected_kind, expected_budget))
                counts[receipt.kind] += 1
                if receipt.kind == "finite":
                    for scale in [F(1, 2), F(1), F(3, 2)]:
                        budget = scale * receipt.critical_budget
                        actual = offset + minimize_global_source_budget(lower, upper, mass, budget).lower_bound
                        self.assertEqual(receipt.admits_budget(budget), actual > 0)
                        if scale == 1:
                            self.assertEqual(actual, 0)
        self.assertEqual(sum(counts.values()), 256)
        self.assertTrue(all(count > 0 for count in counts.values()))

    def test_independent_dual_breakpoint_formula(self):
        lower, upper, mass, offset = [F(2), F(3), F(0)], [F(5), F(4), F(2)], [F(-2), F(1), F(-3)], F(4)
        receipt = source_budget_frontier(lower, upper, mass, offset)
        margin = offset + sum(lo * max(F(0), value) for lo, value in zip(lower, mass))
        terminal = max(hi - lo for lo, hi in zip(lower, upper))
        thresholds = {terminal} | {hi for hi in upper if hi >= terminal}
        candidates = [(margin - sum(max(F(0), -value) * max(F(0), hi - threshold)
                                    for hi, value in zip(upper, mass))) / threshold
                      for threshold in thresholds if threshold > 0]
        self.assertEqual(receipt.critical_budget, max(candidates))

    def test_check_boundary_independently_and_reject_forgery(self):
        correct = check_budget_frontier([0], [1], [0], 1, "finite", 1, [1], 1)
        self.assertEqual(correct.critical_budget, 1)
        for boundary, allocation, slope in [(2, [1], 1), (1, [0], 1), (1, [1], 0)]:
            with self.assertRaises(ValueError):
                check_budget_frontier([0], [1], [0], 1, "finite", boundary, allocation, slope)
        with self.assertRaises(ValueError):
            check_budget_frontier([1], [1], [-1], 1, "finite", 1, [1], 0)
        with self.assertRaises(ValueError):
            check_budget_frontier([0], [1], [0], 1, "unlimited")
        with self.assertRaises(ValueError):
            check_budget_frontier([0], [0], [0], 1, "none")
        with self.assertRaises(ValueError):
            check_budget_frontier([0], [0], [0], 0, "none", 1)

    def test_scaling_of_source_units(self):
        lower, upper, mass, offset = [F(1), F(2)], [F(4), F(3)], [F(-1), F(2)], F(2)
        scale = F(7, 3)
        first = source_budget_frontier(lower, upper, mass, offset)
        scaled = source_budget_frontier(lower, upper, [scale * value for value in mass], scale * offset)
        self.assertEqual(scaled.critical_budget, scale * first.critical_budget)
        self.assertEqual(scaled.zero_budget_margin, scale * first.zero_budget_margin)

    def test_reject_inexact_data_and_invalid_witness(self):
        for bad in [True, 0.25, "1e-3", float("inf")]:
            with self.assertRaises(ValueError):
                source_budget_frontier([0], [1], [0], bad)
        for lower, upper, mass in [([], [], []), ([2], [1], [0]), ([-1], [1], [0]), ([0], [1], [])]:
            with self.assertRaises(ValueError):
                source_budget_frontier(lower, upper, mass, 1)
        with self.assertRaises(ValueError):
            integrated_witness_budget_frontier([0, 0], [1], [1], [1, 0], 1)
        with self.assertRaises(ValueError):
            integrated_witness_budget_frontier([0, 1], [0], [1], [1, 0], 1)
        with self.assertRaises(ValueError):
            source_budget_frontier([0], [1], [0], 1).admits_budget(-1)


if __name__ == "__main__":
    unittest.main()
