"""Exact time-integration and strict-witness controls for the budget adapter."""
from fractions import Fraction as F
import unittest

from q5_curvature_integrated_variance import (
    integrated_variance_budget, check_integrated_variance_witness,
)
from signed_picone_integrated import check_integrated_witness


class IntegratedVarianceTests(unittest.TestCase):
    def test_exact_piecewise_sources_obey_both_mass_bounds(self):
        # x=sqrt(v), y=sqrt(H); choose worst allowed covariance -nu*x*y
        # independently in each subcell. All integrals below are exact.
        for nu in (F(0), F(1, 3), F(2)):
            for xs, ys, ps in (([1, 2, 3], [2, 3, 1], [-4, 2, 5]),
                               ([0, 1, 0], [7, 0, 2], [1, -2, 0]),
                               ([3, 3, 3], [1, 1, 1], [0, 0, 0])):
                widths = (F(1, 7), F(2, 5), F(3, 4))
                p = sum((dt*z for dt, z in zip(widths, ps)), F(0))
                n = sum((dt*max(-z, 0) for dt, z in zip(widths, ps)), F(0))
                h = sum((dt*y*y for dt, y in zip(widths, ys)), F(0))
                s = sum((dt*x*x for dt, x in zip(widths, xs)), F(0))
                f = [z + 7*x*x - nu*x*y for x, y, z in zip(xs, ys, ps)]
                mass = sum((dt*z for dt, z in zip(widths, f)), F(0))
                neg = sum((dt*max(-z, 0) for dt, z in zip(widths, f)), F(0))
                bound = integrated_variance_budget(p, n, h, nu, s)
                self.assertLessEqual(bound.source_formula.lower, mass)
                self.assertGreaterEqual(bound.negative_mass_upper, neg)

    def test_negative_cap_improves_an_excessively_weak_pressure_lower(self):
        bound = integrated_variance_budget(-100, 2, 0, 1, 1)
        self.assertEqual(bound.effective_pressure_mass_lower, -2)
        self.assertEqual(bound.source_formula.lower, 5)
        self.assertEqual(bound.negative_mass_upper, 2)

    def test_integrated_masses_scale_without_an_extra_width_factor(self):
        # Here every root is rational, so precision does not obscure scaling.
        reference = integrated_variance_budget(2, 1, 4, 1, 9)
        for scale in (F(1, 3), F(7, 2)):
            scaled = integrated_variance_budget(2*scale, scale, 4*scale, 1, 9*scale)
            self.assertEqual(scaled.source_formula.lower, scale * reference.source_formula.lower)
            self.assertEqual(scaled.negative_mass_upper, scale * reference.negative_mass_upper)

    def test_retained_variance_creates_a_strict_integrated_witness(self):
        times, values = [0, F(1, 2), 1], [1, F(1, 2), 0]
        old = check_integrated_witness(times, [1, 1], [-1, 0], [1, 0], values, F(3, 2))
        self.assertEqual(old.scalar_receipt.cost, 2)
        self.assertFalse(old.scalar_receipt.strict_margin_positive)
        new = check_integrated_variance_witness(
            times, [0, 0], [0, 0], [28, 0], 1, values, F(3, 2),
            variance_mass_lower=[1, 0], bits=16)
        budget = new["cell_budgets"][0]
        lower = F(budget["signed_mass_lower"])
        self.assertGreater(lower, F(41, 24))
        self.assertEqual(F(budget["negative_mass_upper"]), 1)
        # First weight range is [1/4,1], hence credit >= (L+1)/4 - 1.
        expected = 1 - ((lower + 1) / 4 - 1)
        self.assertEqual(F(new["witness_receipt"]["witness_cost"]), expected)
        self.assertLess(expected, F(127, 96))
        self.assertGreater(F(new["witness_receipt"]["strict_margin"]), F(17, 96))
        self.assertTrue(new["witness_receipt"]["strict_margin_positive"])
        self.assertTrue(new["witness_receipt"]["source_data_are_integrated_masses"])
        self.assertTrue(new["witness_receipt"]["negative_caps_are_independent_cell_caps"])
        for key in ("pressure_mass_bounds_verified", "pressure_negative_caps_verified",
                    "curvature_mass_bounds_verified", "variance_mass_bounds_verified",
                    "same_trajectory_envelopes_verified", "navier_stokes_blowup_proved"):
            self.assertIs(new[key], False)

    def test_variance_does_not_fabricate_a_smaller_negative_cap(self):
        old = integrated_variance_budget(0, 3, 28, 1, 0)
        strong = integrated_variance_budget(0, 3, 28, 1, 100)
        self.assertGreater(strong.source_formula.lower, old.source_formula.lower)
        self.assertEqual(strong.negative_mass_upper, old.negative_mass_upper)

    def test_invalid_input_does_not_yield_a_receipt(self):
        for args in ((0, -1, 1, 1, 0), (0, 1, -1, 1, 0),
                     (0, 1, 1, -1, 0), (0, 1, 1, 1, -1),
                     (0, 0.0, 1, 1, 0), (0, False, 1, 1, 0)):
            with self.assertRaises(ValueError):
                integrated_variance_budget(*args)
        for negative, curvature, variance in (([], [1], [0]), ([0], [], [0]),
                                              ([0], [1], [])):
            with self.assertRaises(ValueError):
                check_integrated_variance_witness([0, 1], [0], negative, curvature,
                                                   1, [1, 0], 0,
                                                   variance_mass_lower=variance)
        with self.assertRaises(ValueError):
            check_integrated_variance_witness([0, 0], [0], [0], [1], 1, [1, 0], 0)


if __name__ == "__main__":
    unittest.main()
