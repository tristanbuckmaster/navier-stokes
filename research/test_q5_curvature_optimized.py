"""Exact sharpness, directed-root, and receiver checks independent of floats."""
from fractions import Fraction as F
import unittest

if __package__:
    from .q5_curvature_optimized import (
        optimized_source_enclosure, sqrt_enclosure, evaluate_optimized_cells,
    )
    from .q5_centered_curvature import source_lower_bound, evaluate_cell_envelopes
else:
    from q5_curvature_optimized import (
        optimized_source_enclosure, sqrt_enclosure, evaluate_optimized_cells,
    )
    from q5_centered_curvature import source_lower_bound, evaluate_cell_envelopes


class OptimizedCurvatureTests(unittest.TestCase):
    def test_sqrt_brackets_by_exact_squares(self):
        for value in (F(0), F(1), F(2), F(1, 3), F(49, 16),
                      F(10**80 + 19, 10**31 + 7)):
            for bits in (1, 7, 32, 128, 256):
                lo, hi = sqrt_enclosure(value, bits=bits)
                self.assertGreaterEqual(lo, 0)
                self.assertLessEqual(lo * lo, value)
                self.assertGreaterEqual(hi * hi, value)
                self.assertLessEqual(hi - lo, F(1, 1 << bits))
        self.assertEqual(sqrt_enclosure("49/16", bits=8), (F(7, 4), F(7, 4)))

    def test_minimizer_is_sharp_in_the_scalar_class(self):
        # Set S=s^2,H=h^2: all actual square roots are rational and can be
        # checked without using the production root algorithm.
        for s in (F(0), F(1, 8), F(1), F(4)):
            for h in (F(0), F(1), F(7), F(30)):
                for nu in (F(0), F(1, 3), F(2)):
                    p = F(-3, 7)
                    xstar = max(s, nu * h / 14)
                    exact = p + 7 * xstar * xstar - nu * h * xstar
                    bound = optimized_source_enclosure(p, h*h, nu, s*s, bits=32)
                    self.assertLessEqual(bound.lower, exact)
                    self.assertGreaterEqual(bound.upper, exact)
                    self.assertLessEqual(bound.upper - bound.lower, F(1, 2**32))
                    for x in (s, xstar, xstar + 1, xstar + F(7, 3)):
                        self.assertGreaterEqual(p + 7*x*x - nu*h*x, exact)

    def test_exact_transition_and_degenerate_cases(self):
        at = optimized_source_enclosure(3, 196, 1, 1)
        self.assertEqual((at.lower, at.upper), (-4, -4))
        for p, h, nu, s, expected in ((-2, 0, 3, 2, 12),
                                     (-2, 9, 0, 2, 12),
                                     (3, 28, 1, 0, 2)):
            bound = optimized_source_enclosure(p, h, nu, s)
            self.assertEqual((bound.lower, bound.upper), (expected, expected))

    def test_never_worse_than_curvature_only_bound(self):
        for h in (F(1, 1000), F(28), F(200)):
            for s in (F(0), F(1, 1000), F(1), F(10)):
                for bits in (1, 8, 64):
                    b = optimized_source_enclosure(-3, h, F(2, 3), s, bits=bits)
                    self.assertGreaterEqual(b.lower, source_lower_bound(-3, h, F(2, 3)))
                    for theta in (F(1, 7), F(1), F(8, 3), F(7)):
                        theta_bound = source_lower_bound(-3, h, F(2, 3),
                                                        theta=theta, variance_lower=s)
                        self.assertGreaterEqual(b.upper, theta_bound)

    def test_more_precision_tightens_enclosure(self):
        previous = optimized_source_enclosure(0, 28, 1, 1, bits=1)
        for bits in (2, 4, 8, 16, 32, 64):
            current = optimized_source_enclosure(0, 28, 1, 1, bits=bits)
            self.assertGreaterEqual(current.lower, previous.lower)
            self.assertLessEqual(current.upper, previous.upper)
            previous = current

    def test_variance_can_make_the_conditional_witness_strict(self):
        coarse = evaluate_cell_envelopes([0, 1], [0], [28], 1, "1/2",
                                         variance_lower=[1])
        better = evaluate_optimized_cells([0, 1], [0], [28], 1, "1/2",
                                           variance_lower=[1], bits=16)
        self.assertFalse(coarse["witness_receipt"]["strict_margin_positive"])
        self.assertTrue(better["witness_receipt"]["strict_margin_positive"])
        b = optimized_source_enclosure(0, 28, 1, 1, bits=16)
        self.assertGreater(b.lower, F(41, 24))
        # Independent endpoint-linear witness phi=1-t: J=1-f/3.
        self.assertEqual(F(better["witness_receipt"]["witness_cost"]), 1 - b.lower / 3)
        self.assertGreater(F(1, 2) - (1 - b.lower / 3), F(5, 72))
        for key in ("pressure_swirl_bounds_verified", "curvature_bounds_verified",
                    "variance_bounds_verified", "same_trajectory_envelopes_verified",
                    "navier_stokes_blowup_proved"):
            self.assertIs(better[key], False)

    def test_invalid_or_inexact_inputs_fail_closed(self):
        for value in (True, 0.5, "0.5", "nan", object()):
            with self.assertRaises(ValueError):
                optimized_source_enclosure(0, value, 1, 1)
        for bits in (True, 0, -1, 1.0, 257):
            with self.assertRaises(ValueError):
                optimized_source_enclosure(0, 1, 1, 1, bits=bits)
        for args in ((0, -1, 1, 1), (0, 1, -1, 1), (0, 1, 1, -1)):
            with self.assertRaises(ValueError):
                optimized_source_enclosure(*args)
        with self.assertRaises(ValueError):
            sqrt_enclosure(-1)
        with self.assertRaises(ValueError):
            sqrt_enclosure(1 << 16384)
        for pressures, curvatures, variances in (([], [], []), ([0], [], [0]),
                                                ([0], [1], [])):
            with self.assertRaises(ValueError):
                evaluate_optimized_cells([0, 1], pressures, curvatures, 1, 0,
                                         variance_lower=variances)


if __name__ == "__main__":
    unittest.main()
