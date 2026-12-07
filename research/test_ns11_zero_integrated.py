"""Exact envelope/composition regressions for zero-trace integrated sources."""
from fractions import Fraction as F
import random
import unittest

from q5_curvature_debt import source_mass_inputs
from signed_picone_zero_integrated import (
    check_zero_trace_global_integrated, check_zero_trace_integrated,
)


class ZeroTraceIntegratedTests(unittest.TestCase):
    def setUp(self):
        self.t, self.a, self.v = [0, 1, 2, 3], [1, 1, 1], [0, 1, 1, 0]

    def global_fixture(self, middle_mass, budget=F(1, 4)):
        return check_zero_trace_global_integrated(
            self.t, self.a, [0, middle_mass, 0], budget, self.v)

    def test_global_strict_fixture(self):
        receipt = self.global_fixture(F(5, 2))
        self.assertEqual(receipt.kinetic_cost, 2)
        self.assertEqual(receipt.weighted_source_lower, F(9, 4))
        self.assertEqual(receipt.scalar_receipt.quadratic_cost, F(-1, 4))
        self.assertTrue(receipt.scalar_receipt.nonpositive)
        self.assertEqual(receipt.source_receipt.lower_bound,
                         receipt.source_receipt.dual_value)

    def test_global_exact_null_fixture(self):
        receipt = self.global_fixture(F(9, 4))
        self.assertEqual(receipt.scalar_receipt.quadratic_cost, 0)
        self.assertTrue(receipt.scalar_receipt.nonpositive)

    def test_global_budget_is_not_repeated_per_cell(self):
        global_receipt = self.global_fixture(F(9, 4))
        repeated = check_zero_trace_integrated(
            self.t, self.a, [0, F(9, 4), 0], [F(1, 4)] * 3, self.v)
        self.assertEqual(global_receipt.scalar_receipt.quadratic_cost, 0)
        self.assertEqual(repeated.scalar_receipt.quadratic_cost, F(1, 4))
        self.assertFalse(repeated.scalar_receipt.nonpositive)

    def test_independent_cell_cap_null_fixture(self):
        receipt = check_zero_trace_integrated(
            self.t, self.a, [0, F(9, 4), 0], [F(1, 8), 0, F(1, 8)], self.v)
        self.assertEqual(receipt.cell_source_lowers, (F(-1, 8), F(9, 4), F(-1, 8)))
        self.assertEqual(receipt.scalar_receipt.quadratic_cost, 0)
        self.assertTrue(receipt.scalar_receipt.nonpositive)

    def test_receipt_requires_no_initial_value_and_preserves_scope(self):
        for result in (self.global_fixture(F(9, 4)),
                       check_zero_trace_integrated(self.t, self.a, [0, 3, 0],
                                                   [0, 0, 0], self.v)):
            report = result.as_dict()
            self.assertFalse(report["initial_lower_required"])
            self.assertNotIn("initial_lower", report)
            self.assertFalse(report["navier_stokes_blowup_proved"])
            self.assertFalse(report["same_trajectory_envelopes_verified"])
            self.assertFalse(report["extremal_sources_are_pde_realizable"])
            self.assertTrue(report["source_data_are_integrated_masses"])
            self.assertEqual(report["conclusion"], "conditional_scalar_noncontinuation")

    def test_boundary_tent_masses_alone_give_no_positive_credit(self):
        receipt = check_zero_trace_global_integrated(
            [0, F(1, 2), 1], [1, 1], [100, 100], 0, [0, 1, 0])
        self.assertEqual(receipt.weighted_source_lower, 0)
        self.assertEqual(receipt.scalar_receipt.quadratic_cost, 4)
        self.assertFalse(receipt.scalar_receipt.nonpositive)

    def test_sign_crossing_uses_zero_square_minimum(self):
        receipt = check_zero_trace_global_integrated(
            self.t, self.a, [100, 100, 100], 0, [0, 1, -1, 0])
        self.assertEqual(receipt.cell_weight_ranges, ((F(0), F(1)),) * 3)
        self.assertEqual(receipt.scalar_receipt.quadratic_cost, 6)

    def test_invalid_witness_mesh_mass_and_budget_inputs(self):
        for values in ([0, 0, 0, 0], [1, 1, 1, 0], [0, 1, 1, 1], [0, 1, 0]):
            with self.assertRaises(ValueError):
                check_zero_trace_global_integrated(self.t, self.a, [0, 3, 0], 0, values)
            with self.assertRaises(ValueError):
                check_zero_trace_integrated(self.t, self.a, [0, 3, 0], [0, 0, 0], values)
        for masses, budget in (([0, 3], 0), ([0, 3, 0], -1),
                               ([0, 3.0, 0], 0), ([0, 3, 0], True)):
            with self.assertRaises(ValueError):
                check_zero_trace_global_integrated(self.t, self.a, masses, budget, self.v)
        for debts in ([0, 0], [0, -1, 0], [0, False, 0]):
            with self.assertRaises(ValueError):
                check_zero_trace_integrated(self.t, self.a, [0, 3, 0], debts, self.v)
        with self.assertRaises(ValueError):
            check_zero_trace_global_integrated([0, 1, 1, 3], self.a, [0, 3, 0], 0, self.v)

    def test_time_change_keeps_integrated_masses_unchanged(self):
        base = self.global_fixture(F(9, 4))
        scaled = check_zero_trace_global_integrated(
            [F(t, 5) + 7 for t in self.t], [5, 5, 5], [0, F(9, 4), 0],
            F(1, 4), self.v)
        self.assertEqual(scaled.scalar_receipt.quadratic_cost,
                         base.scalar_receipt.quadratic_cost)
        self.assertEqual(scaled.kinetic_cost, base.kinetic_cost)

    def test_amplitude_scaling_is_quadratic(self):
        base = self.global_fixture(F(5, 2))
        scaled = check_zero_trace_global_integrated(
            self.t, self.a, [0, F(5, 2), 0], F(1, 4), [0, -3, -3, 0])
        self.assertEqual(scaled.kinetic_cost, 9 * base.kinetic_cost)
        self.assertEqual(scaled.weighted_source_lower, 9 * base.weighted_source_lower)
        self.assertEqual(scaled.scalar_receipt.quadratic_cost,
                         9 * base.scalar_receipt.quadratic_cost)

    def test_synthetic_curvature_budget_composition(self):
        for pressure_middle, expected in ((F(5, 2), F(0)), (F(11, 4), F(-1, 4))):
            supplied = [source_mass_inputs(0, 0, 0),
                        source_mass_inputs(pressure_middle, 0, 7),
                        source_mass_inputs(0, 0, 0)]
            masses = [mass for mass, _ in supplied]
            global_debt = sum((debt for _, debt in supplied), F(0))
            receipt = check_zero_trace_global_integrated(
                self.t, self.a, masses, global_debt, self.v)
            self.assertEqual(global_debt, F(1, 4))
            self.assertEqual(receipt.scalar_receipt.quadratic_cost, expected)
            self.assertTrue(receipt.scalar_receipt.nonpositive)

    def test_bounds_dominate_independent_actual_piecewise_constant_sources(self):
        rng = random.Random(11008)
        for n in range(2, 7):
            for _ in range(10):
                t = [F(0)]
                for _ in range(n):
                    t.append(t[-1] + F(rng.randint(1, 4), rng.randint(1, 4)))
                a = [F(rng.randint(1, 5)) for _ in range(n)]
                f = [F(rng.randint(-4, 9)) for _ in range(n)]
                v = [F(0)] + [F(rng.randint(-3, 3)) for _ in range(n - 1)] + [F(0)]
                if not any(v):
                    v[1] = F(1)
                masses, debts, actual = [], [], F(0)
                for i in range(n):
                    h, left, right = t[i + 1] - t[i], v[i], v[i + 1]
                    masses.append(f[i] * h)
                    debts.append(max(F(0), -f[i]) * h)
                    actual += (right - left) ** 2 / (a[i] * h)
                    actual -= f[i] * h * (left * left + left * right + right * right) / 3
                per_cell = check_zero_trace_integrated(t, a, masses, debts, v)
                global_result = check_zero_trace_global_integrated(t, a, masses, sum(debts), v)
                self.assertGreaterEqual(per_cell.scalar_receipt.quadratic_cost, actual)
                self.assertGreaterEqual(global_result.scalar_receipt.quadratic_cost, actual)
                # One global cap contains every independently capped feasible source.
                self.assertGreaterEqual(global_result.scalar_receipt.quadratic_cost,
                                        per_cell.scalar_receipt.quadratic_cost)


if __name__ == "__main__":
    unittest.main()
