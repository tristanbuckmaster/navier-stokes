"""Independent exact arithmetic checks for the signed Picone witness receiver."""
from fractions import Fraction as F
import unittest

from signed_picone import (
    NonCoerciveMeshError, check_witness, minimize_p1, rational, witness_cost,
)


class SignedPiconeTests(unittest.TestCase):
    def test_retains_favorable_source(self):
        receipt = check_witness([0, 1], [1], [1], [1, 0], F(3, 4))
        self.assertEqual(receipt.cost, F(2, 3))
        self.assertEqual(receipt.margin, F(1, 12))
        self.assertTrue(receipt.strict_margin_positive)
        clipped = check_witness([0, 1], [1], [0], [1, 0], F(3, 4))
        self.assertEqual(clipped.cost, F(1))
        self.assertFalse(clipped.strict_margin_positive)
        self.assertFalse(receipt.as_dict()["navier_stokes_blowup_proved"])
        self.assertFalse(receipt.as_dict()["same_trajectory_envelopes_verified"])

    def test_two_cell_minimum_against_explicit_polynomial(self):
        result = minimize_p1([0, F(1, 2), 1], [1, 1], [1, 1])
        self.assertEqual(result.values, (F(1), F(25, 44), F(0)))
        self.assertEqual(result.cost, F(343, 528))
        self.assertEqual(result.ldlt_pivots, (F(11, 3),))
        # Direct expansion J(1,v,0)=11/6-(25/6)v+(11/3)v^2.
        for v in (F(-2), F(0), F(25, 44), F(1), F(3)):
            direct = F(11, 6) - F(25, 6) * v + F(11, 3) * v * v
            self.assertEqual(witness_cost([0, F(1, 2), 1],
                                         [1, 1], [1, 1], [1, v, 0]), direct)
            self.assertEqual(direct - result.cost,
                             F(11, 3) * (v - F(25, 44)) ** 2)

    def test_variable_coefficient_zero_source_exact_solution(self):
        times = [F(0), F(1, 4), F(1, 2), F(1)]
        coefficients = [F(1), F(2), F(3)]
        result = minimize_p1(times, coefficients, [0, 0, 0])
        # Cauchy--Schwarz gives J_min=1/integral a=4/9.
        self.assertEqual(result.cost, F(4, 9))
        self.assertEqual(result.values, (F(1), F(8, 9), F(2, 3), F(0)))

    def test_noncoercive_minimization_rejected_but_witness_accepted(self):
        for f in (12, 16):
            with self.assertRaises(NonCoerciveMeshError) as caught:
                minimize_p1([0, F(1, 2), 1], [1, 1], [f, f])
            self.assertEqual(caught.exception.interior_node, 1)
        receipt = check_witness([0, F(1, 2), 1], [1, 1], [16, 16],
                                [1, 10, 0], 0)
        self.assertEqual(receipt.cost, F(-602, 3))
        self.assertTrue(receipt.strict_margin_positive)

    def test_one_cell_does_not_require_continuous_coercivity(self):
        result = minimize_p1([0, 1], [1], [100])
        self.assertEqual(result.values, (F(1), F(0)))
        self.assertEqual(result.ldlt_pivots, ())
        self.assertEqual(result.cost, F(-97, 3))

    def test_signed_source_order_and_conservative_coefficient(self):
        times, values = [0, F(1, 3), 1], [1, F(-1, 2), 0]
        base = witness_cost(times, [2, 3], [-1, 2], values)
        weaker_source = witness_cost(times, [2, 3], [-2, 1], values)
        weaker_coefficient = witness_cost(times, [1, 2], [-1, 2], values)
        self.assertGreater(weaker_source, base)
        self.assertGreater(weaker_coefficient, base)

    def test_negative_source_matches_nonnegative_debt_formula(self):
        self.assertEqual(witness_cost([0, 1], [2], [-3], [1, 0]), F(3, 2))

    def test_nested_mesh_refinement_lowers_cost(self):
        results = []
        for n in (1, 2, 4, 8):
            results.append(minimize_p1([F(i, n) for i in range(n + 1)],
                                       [1] * n, [1] * n).cost)
        self.assertTrue(all(left > right for left, right in zip(results, results[1:])))

    def test_stationarity_and_energy_gap_for_three_interior_nodes(self):
        t = [F(i, 4) for i in range(5)]
        a, f = [1, 2, 1, 3], [-2, 1, -1, 2]
        result = minimize_p1(t, a, f)
        for j in range(1, 4):
            plus, minus = list(result.values), list(result.values)
            plus[j] += F(1, 7)
            minus[j] -= F(1, 7)
            # At stationarity opposite perturbations have equal cost.
            jp, jm = witness_cost(t, a, f, plus), witness_cost(t, a, f, minus)
            self.assertEqual(jp, jm)
            self.assertGreater(jp, result.cost)

    def test_clock_and_observable_scaling(self):
        t, a, f, v = [0, F(1, 3), 1], [1, 3], [-2, 1], [1, F(2, 3), 0]
        cost = witness_cost(t, a, f, v)
        self.assertEqual(witness_cost([F(x) / 5 + 7 for x in t],
                                      [5 * x for x in a],
                                      [5 * x for x in f], v), cost)
        self.assertEqual(witness_cost(t, [F(x) / 3 for x in a],
                                      [3 * x for x in f], v), 3 * cost)

    def test_exact_input_validation(self):
        for bad in (True, False, 0.5, float("nan"), float("inf"),
                    "0.5", "1/0", " 1", None):
            with self.assertRaises(ValueError):
                rational(bad)
        self.assertEqual(rational("-7/9"), F(-7, 9))
        invalid = [
            ([0, 1], [0], [0], [1, 0]),
            ([0, 0], [1], [0], [1, 0]),
            ([0, 1], [1], [], [1, 0]),
            ([0, 1], [1], [0], [0, 1]),
            ([0, F(1, 2), 1], [1, 1], [0, 0], [1, 0]),
        ]
        for args in invalid:
            with self.assertRaises(ValueError):
                witness_cost(*args)

    def test_equality_margin_is_inconclusive(self):
        receipt = check_witness([0, 1], [1], [0], [1, 0], 1)
        self.assertEqual(receipt.margin, 0)
        self.assertFalse(receipt.strict_margin_positive)
        self.assertEqual(receipt.as_dict()["conclusion"], "inconclusive")


if __name__ == "__main__":
    unittest.main()
