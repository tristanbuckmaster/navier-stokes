"""Exact independent controls for the signed Picone escape constructor."""
from fractions import Fraction as F
import itertools
import unittest

if __package__:
    from .signed_picone_escape import (
        analyze_mesh, construct_witness, rational, witness_cost,
    )
else:
    from signed_picone_escape import (
        analyze_mesh, construct_witness, rational, witness_cost,
    )


class SignedPiconeEscapeTests(unittest.TestCase):
    def test_negative_curvature_has_known_polynomial_and_strict_witness(self):
        t, a, f = [0, F(1, 2), 1], [1, 1], [16, 16]
        analysis = analyze_mesh(t, a, f)
        self.assertEqual(analysis.kind, "negative_curvature")
        self.assertEqual(analysis.direction, (F(0), F(1), F(0)))
        self.assertEqual(analysis.curvature, F(-4, 3))
        self.assertEqual(analysis.linear_coefficient, F(-20, 3))
        for initial in (-1000000, -100, 0, 100):
            receipt = construct_witness(t, a, f, initial)
            v = receipt.values[1]
            self.assertEqual(receipt.cost, -(2 + 20 * v + 4 * v * v) / 3)
            self.assertGreater(receipt.margin, 0)
            self.assertEqual(witness_cost(t, a, f, receipt.values), receipt.cost)

    def test_zero_pivot_with_affine_coupling_gives_linear_escape(self):
        t, a, f = [0, F(1, 2), 1], [1, 1], [12, 12]
        analysis = analyze_mesh(t, a, f)
        self.assertEqual(analysis.kind, "null_linear_escape")
        self.assertEqual(analysis.curvature, 0)
        self.assertEqual(analysis.linear_coefficient, -6)
        receipt = construct_witness(t, a, f, -100)
        self.assertEqual(receipt.values, (F(1), F(17), F(0)))
        self.assertEqual(receipt.cost, -102)
        self.assertEqual(receipt.margin, 2)
        # The exact cell integral simplifies to J(1,v,0)=-6v.
        for v in (-11, 0, F(3, 7), 17):
            self.assertEqual(witness_cost(t, a, f, [1, v, 0]), -6 * v)

    def test_zero_pivot_with_next_coupling_is_indefinite(self):
        t, a, f = [0, F(1, 3), F(2, 3), 1], [1] * 3, [27] * 3
        analysis = analyze_mesh(t, a, f)
        self.assertEqual(analysis.kind, "negative_curvature")
        self.assertEqual(analysis.direction, (F(0), F(1), F(9, 2), F(0)))
        self.assertEqual(analysis.curvature, F(-81, 2))
        receipt = construct_witness(t, a, f, -100)
        v, w = receipt.values[1:-1]
        # Here all diagonal cell sums vanish; J=-9v-9vw.
        self.assertEqual(receipt.cost, -9 * v - 9 * v * w)
        self.assertGreater(receipt.margin, 0)

    def test_isolated_null_mode_is_finite_and_not_a_false_escape(self):
        t, a, f = [0, 1, 2], [1, 1], [-6, 12]
        analysis = analyze_mesh(t, a, f)
        self.assertEqual(analysis.kind, "finite_minimum")
        self.assertEqual(analysis.pivots, (F(0),))
        self.assertEqual(analysis.free_null_coordinates, 1)
        for v in (-100, 0, F(2, 3), 100):
            self.assertEqual(witness_cost(t, a, f, [1, v, 0]), 3)
        self.assertEqual(construct_witness(t, a, f, 3).margin, 0)
        self.assertEqual(construct_witness(t, a, f, 3).as_dict()["conclusion"],
                         "inconclusive")
        self.assertEqual(construct_witness(t, a, f, 4).margin, 1)

    def test_positive_prefix_is_back_projected_before_escape(self):
        # Interior A=[[2,-3],[-3,-3]], with first LDL pivot 2 and second -15/2.
        t, a, f = [0, 1, 2, 3], [1] * 3, [-12, 12, 3]
        analysis = analyze_mesh(t, a, f)
        self.assertEqual(analysis.pivots, (F(2), F(-15, 2)))
        self.assertEqual(analysis.direction, (F(0), F(3, 2), F(1), F(0)))
        self.assertEqual(analysis.curvature, F(-15, 2))
        receipt = construct_witness(t, a, f, -100)
        v, w = receipt.values[1:-1]
        self.assertEqual(receipt.cost, 5 + 2 * v + 2 * v*v - 6 * v*w - 3 * w*w)
        self.assertGreater(receipt.margin, 0)

    def test_convex_minimum_matches_completed_square(self):
        t, a, f = [0, F(1, 2), 1], [1, 1], [1, 1]
        analysis = analyze_mesh(t, a, f)
        self.assertEqual(analysis.kind, "finite_minimum")
        self.assertEqual(analysis.values, (F(1), F(25, 44), F(0)))
        receipt = construct_witness(t, a, f, F(3, 4))
        self.assertEqual(receipt.cost, F(343, 528))
        self.assertEqual(receipt.margin, F(53, 528))
        for v in (-2, 0, F(25, 44), 1, 3):
            self.assertEqual(witness_cost(t, a, f, [1, v, 0]) - receipt.cost,
                             F(11, 3) * (v - F(25, 44)) ** 2)

    def test_variable_coefficient_zero_source_matches_continuum_solution(self):
        t, a, f = [0, F(1, 4), F(1, 2), 1], [1, 2, 3], [0] * 3
        result = construct_witness(t, a, f, 1)
        self.assertEqual(result.values, (F(1), F(8, 9), F(2, 3), F(0)))
        # Cauchy--Schwarz gives the exact continuum minimum 1/integral a=4/9.
        self.assertEqual(result.cost, F(4, 9))

    def test_free_null_coordinate_does_not_hide_later_negative_block(self):
        # Interior A=[[2,-2,0],[-2,2,0],[0,0,-1]], b=0. The zero pivot
        # after eliminating the first node must be skipped before the -1.
        t, a, f = [0, 1, 2, 3, 4], [1] * 4, [-6, 6, -6, 15]
        analysis = analyze_mesh(t, a, f)
        self.assertEqual(analysis.kind, "negative_curvature")
        self.assertEqual(analysis.pivots, (F(2), F(0), F(-1)))
        self.assertEqual(analysis.free_null_coordinates, 1)
        self.assertEqual(analysis.direction, (F(0), F(0), F(0), F(1), F(0)))
        self.assertEqual(analysis.curvature, -1)
        self.assertGreater(construct_witness(t, a, f, -10).margin, 0)

    def test_one_cell_only_claims_the_available_finite_witness(self):
        result = construct_witness([0, 1], [1], [100], -100)
        self.assertEqual(result.method, "finite_minimum")
        self.assertEqual(result.values, (F(1), F(0)))
        self.assertEqual(result.cost, F(-97, 3))
        self.assertLess(result.margin, 0)
        # No continuous-space regularity conclusion follows from this failure.
        self.assertEqual(result.as_dict()["conclusion"], "inconclusive")

    def test_mesh_refinement_can_cross_from_finite_minimum_to_escape(self):
        first = construct_witness([0, 1], [1], [11], -1000)
        second = construct_witness([0, F(1, 2), 1], [1, 1], [11, 11], -1000)
        fourth = construct_witness([F(i, 4) for i in range(5)], [1] * 4,
                                    [11] * 4, -1000)
        self.assertEqual(first.cost, F(-8, 3))
        self.assertEqual(second.cost, F(-1217, 48))
        self.assertLess(first.margin, 0)
        self.assertLess(second.margin, 0)
        self.assertEqual(fourth.method, "negative_curvature")
        self.assertGreater(fourth.margin, 0)
        # An independent rational direction has quadratic energy -13/24:
        # derivative integral 10; mass integral 23/24; source coefficient 11.
        self.assertEqual(F(10) - 11 * F(23, 24), F(-13, 24))
        t, a, f = [F(i, 4) for i in range(5)], [1] * 4, [11] * 4
        base, direction = [1, 0, 0, 0, 0], [0, 1, F(3, 2), 1, 0]
        plus = [x + y for x, y in zip(base, direction)]
        minus = [x - y for x, y in zip(base, direction)]
        curvature = (witness_cost(t, a, f, plus) + witness_cost(t, a, f, minus)
                     - 2 * witness_cost(t, a, f, base)) / 2
        self.assertEqual(curvature, F(-13, 24))

    def test_exact_finite_enumeration_replays_every_reported_witness(self):
        # Covers separated/coercive/indefinite signed potentials on three cells.
        t, a = [0, 1, 2, 3], [1, 2, 1]
        for f in itertools.product((-12, -6, 0, 1, 12), repeat=3):
            result = construct_witness(t, a, f, -5)
            self.assertEqual(witness_cost(t, a, f, result.values), result.cost)
            if result.method != "finite_minimum":
                self.assertGreater(result.margin, 0)
            else:
                for j in (1, 2):
                    left, right = list(result.values), list(result.values)
                    left[j] -= F(1, 7)
                    right[j] += F(1, 7)
                    low, high = witness_cost(t, a, f, left), witness_cost(t, a, f, right)
                    self.assertEqual(low, high)  # stationary in each direction
                    self.assertGreaterEqual(low, result.cost)

    def test_envelope_order_clock_and_observable_scaling(self):
        t, a, f, v = [0, F(1, 3), 1], [1, 3], [-2, 1], [1, F(2, 3), 0]
        cost = witness_cost(t, a, f, v)
        self.assertGreater(witness_cost(t, [F(x, 2) for x in a], f, v), cost)
        self.assertGreater(witness_cost(t, a, [x - 1 for x in f], v), cost)
        self.assertEqual(witness_cost([F(x) / 5 + 7 for x in t],
                                      [5 * x for x in a], [5 * x for x in f], v), cost)
        self.assertEqual(witness_cost(t, [F(x, 3) for x in a],
                                      [3 * x for x in f], v), 3 * cost)

    def test_never_upgrades_scalar_evidence_to_pde_evidence(self):
        for f in ([0, 0], [1, 1], [12, 12], [16, 16]):
            result = construct_witness([0, F(1, 2), 1], [1, 1], f, 5).as_dict()
            self.assertFalse(result["same_trajectory_envelopes_verified"])
            self.assertFalse(result["navier_stokes_blowup_proved"])

    def test_exact_input_and_mesh_validation(self):
        for bad in (True, False, 0.5, float("inf"), float("nan"), "0.5", "1/0", " 1", None):
            with self.assertRaises(ValueError):
                rational(bad)
        self.assertEqual(rational("-7/9"), F(-7, 9))
        invalid = [([0, 1], [0], [0]), ([0, 0], [1], [0]),
                   ([0, 1], [1], []), ([0, 1], [1], [True])]
        for args in invalid:
            with self.assertRaises(ValueError):
                construct_witness(*args, initial_lower=1)
        with self.assertRaises(ValueError):
            witness_cost([0, 1], [1], [0], [0, 1])


if __name__ == "__main__":
    unittest.main()
