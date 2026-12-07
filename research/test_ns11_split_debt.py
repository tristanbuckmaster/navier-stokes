"""Exact controls for separated pressure and nonnegative-debt constraints."""
from fractions import Fraction as F
import random
import unittest

from signed_picone_global import check_global_integrated_witness
from signed_picone_split_debt import (
    check_split_integrated_witness, split_debt_frontier, split_source_lower,
)


class SplitDebtTests(unittest.TestCase):
    def test_three_cell_strict_certificate_survives_split_constraints(self):
        times, values = [0, F(1, 3), F(2, 3), 1], [1, F(2, 3), F(1, 3), 0]
        result = check_split_integrated_witness(
            times, [1] * 3, [F(1, 3)] * 3, F(1, 12), F(1, 12), values, F(19, 20))
        self.assertEqual(result.kinetic_cost, 1)
        self.assertEqual(result.source_receipt.pressure_receipt.lower_bound, F(5, 36))
        self.assertEqual(result.source_receipt.lower_bound, F(1, 18))
        self.assertEqual(result.scalar_receipt.margin, F(1, 180))
        self.assertEqual(result.debt_frontier.critical_debt_budget, F(4, 45))
        self.assertTrue(result.scalar_receipt.strict_margin_positive)
        self.assertFalse(result.as_dict()["navier_stokes_blowup_proved"])
        # With only one global E cap, E_i <= e is valid on every cell but loses
        # its global correlation after all signed lower masses are reduced.
        bundled = check_global_integrated_witness(
            times, [1] * 3, [F(1, 3) - F(1, 12)] * 3,
            F(1, 6), values, F(19, 20))
        self.assertEqual(bundled.scalar_receipt.margin, F(-1, 270))
        self.assertFalse(bundled.scalar_receipt.strict_margin_positive)

    def test_debt_frontier_is_strict_and_preserves_pressure_constraints(self):
        frontier = split_debt_frontier([1], [2], [2], 1, 1)
        self.assertEqual(frontier.zero_debt_margin, 2)
        self.assertEqual(frontier.critical_debt_budget, 1)
        self.assertTrue(frontier.admits_budget(F(9, 10)))
        self.assertFalse(frontier.admits_budget(1))
        self.assertFalse(frontier.admits_budget(F(11, 10)))
        for debt in [F(0), F(1, 2), F(1), F(2)]:
            result = split_source_lower([1], [2], [2], 1, debt)
            self.assertEqual(1 + result.lower_bound > 0, frontier.admits_budget(debt))

    def test_zero_weight_and_no_margin_frontiers(self):
        unlimited = split_debt_frontier([0], [0], [-100], 20, 1)
        self.assertEqual(unlimited.kind, "unlimited")
        self.assertTrue(unlimited.admits_budget(10**20))
        for offset in [0, -1]:
            absent = split_debt_frontier([0], [0], [3], 0, offset)
            self.assertEqual(absent.kind, "none")
            self.assertFalse(absent.admits_budget(0))
        absent_positive_weight = split_debt_frontier([1], [2], [2], 1, -1)
        self.assertEqual(absent_positive_weight.kind, "none")

    def test_sharp_infimum_by_actual_density_sequence(self):
        # w(x)=1+x on [0,1]. P=3/eps on [0,eps], -1/eps on
        # [1-eps,1]. E=(3/2)/eps on [1-eps,1]. P signed mass=2,
        # negative mass=1 and E mass=3/2. All functions are actual L1 densities.
        receipt = split_source_lower([1], [2], [2], 1, F(3, 2))
        self.assertEqual(receipt.lower_bound, -2)
        previous = None
        for denominator in [4, 8, 16, 32, 64]:
            eps = F(1, denominator)
            pressure_integral = 3 * (1 + eps / 2) - (2 - eps / 2)
            debt_integral = F(3, 2) * (2 - eps / 2)
            actual = pressure_integral - debt_integral
            gap = actual - receipt.lower_bound
            self.assertEqual(gap, F(11, 4) * eps)
            if previous is not None:
                self.assertLess(gap, previous)
            previous = gap

    def test_one_global_debt_is_paid_once_at_largest_weight(self):
        receipt = split_source_lower([0, 0, 0], [1, 3, 2], [0, 0, 0], 0, 2)
        self.assertEqual(receipt.lower_bound, -6)
        self.assertEqual(receipt.maximum_weight, 3)
        self.assertNotEqual(receipt.lower_bound, -2 * (1 + 3 + 2))

    def test_independent_actual_piecewise_constant_sources(self):
        rng = random.Random(110027)
        for n in range(1, 6):
            for _ in range(12):
                times = [F(0)]
                for _ in range(n):
                    times.append(times[-1] + F(rng.randrange(1, 5), rng.randrange(1, 5)))
                values = [F(1)] + [F(rng.randrange(-2, 4)) for _ in range(n - 1)] + [F(0)]
                coefficients = [F(rng.randrange(1, 5)) for _ in range(n)]
                pressure = [F(rng.randrange(-4, 7)) for _ in range(n)]
                debts = [F(rng.randrange(5)) for _ in range(n)]
                masses, negative, debt_budget, actual = [], F(0), F(0), F(0)
                for i in range(n):
                    width, left, right = times[i + 1] - times[i], values[i], values[i + 1]
                    masses.append(pressure[i] * width)
                    negative += max(F(0), -pressure[i]) * width
                    debt_budget += debts[i] * width
                    actual += (right - left) ** 2 / (coefficients[i] * width)
                    actual -= (pressure[i] - debts[i]) * width * (left**2 + left * right + right**2) / 3
                result = check_split_integrated_witness(times, coefficients, masses, negative,
                                                        debt_budget, values, 1)
                self.assertGreaterEqual(result.scalar_receipt.cost, actual)

    def test_weight_scaling_and_permutation(self):
        lower, upper, masses = [F(1), F(2)], [F(3), F(4)], [F(-1), F(2)]
        first = split_source_lower(lower, upper, masses, 2, F(3, 4))
        scale = F(7, 3)
        scaled = split_source_lower([scale * x for x in lower], [scale * x for x in upper], masses, 2, F(3, 4))
        reverse = split_source_lower(lower[::-1], upper[::-1], masses[::-1], 2, F(3, 4))
        self.assertEqual(scaled.lower_bound, scale * first.lower_bound)
        self.assertEqual(reverse.lower_bound, first.lower_bound)

    def test_reject_invalid_inputs(self):
        for debt in [-1, True, 0.1, "1e-3"]:
            with self.assertRaises(ValueError):
                split_source_lower([0], [1], [1], 0, debt)
        for lower, upper, masses in [([], [], []), ([2], [1], [0]), ([0], [1], [])]:
            with self.assertRaises(ValueError):
                split_source_lower(lower, upper, masses, 0, 0)
        with self.assertRaises(ValueError):
            check_split_integrated_witness([0, 0], [1], [1], 0, 0, [1, 0], 1)
        with self.assertRaises(ValueError):
            check_split_integrated_witness([0, 1], [1], [1], 0, 0, [0, 1], 1)
        with self.assertRaises(ValueError):
            split_debt_frontier([0], [1], [1], 0, 1).admits_budget(-1)


if __name__ == "__main__":
    unittest.main()
