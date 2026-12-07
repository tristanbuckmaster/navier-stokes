"""Independent determinant, direct-energy and refinement checks."""
from fractions import Fraction as F
from itertools import permutations
import random
import unittest

from signed_picone import MAX_CELLS
from signed_picone_zero_search import find_zero_trace_witness, search_dyadic_zero_trace


def cell_energy(times, coefficients, sources, values):
    result = F(0)
    for i, (a, source) in enumerate(zip(coefficients, sources)):
        h = times[i + 1] - times[i]
        left, right = values[i:i + 2]
        result += (right - left) ** 2 / (a * h)
        result -= source * h * (left * left + left * right + right * right) / 3
    return result


def polarized_matrix(times, coefficients, sources):
    """Build a dense matrix from basis energies, not the production assembly."""
    size = len(coefficients) - 1
    basis = []
    for i in range(size):
        values = [F(0)] * len(times)
        values[i + 1] = F(1)
        basis.append(values)
    diag = [cell_energy(times, coefficients, sources, v) for v in basis]
    matrix = [[F(0)] * size for _ in range(size)]
    for i in range(size):
        matrix[i][i] = diag[i]
        for j in range(i):
            values = [x + y for x, y in zip(basis[i], basis[j])]
            matrix[i][j] = matrix[j][i] = (
                cell_energy(times, coefficients, sources, values) - diag[i] - diag[j]) / 2
    return matrix


def determinant(matrix):
    """Small exact Leibniz oracle, independent of LDL/Schur recurrences."""
    size = len(matrix)
    result = F(0)
    for order in permutations(range(size)):
        inversions = sum(order[i] > order[j]
                         for i in range(size) for j in range(i + 1, size))
        product = F((-1) ** inversions)
        for i, j in enumerate(order):
            product *= matrix[i][j]
        result += product
    return result


class ZeroTraceSearchTests(unittest.TestCase):
    def test_negative_and_exact_null_tents(self):
        for source, cost in ((16, F(-4, 3)), (12, F(0))):
            result = find_zero_trace_witness([0, F(1, 2), 1], [1, 1], [source] * 2)
            self.assertEqual(result.status, "nonpositive_witness")
            self.assertEqual(result.witness.values, (0, 1, 0))
            self.assertEqual(result.witness.quadratic_cost, cost)

    def test_positive_does_not_become_zero_by_float_rounding(self):
        epsilon = F(1, 10 ** 40)
        result = find_zero_trace_witness([0, F(1, 2), 1], [1, 1], [12 - epsilon] * 2)
        self.assertIsNone(result.witness)
        self.assertEqual(result.positive_pivots, (epsilon / 3,))

    def test_neutral_null_direction_is_found_without_boundary_pairing(self):
        result = find_zero_trace_witness([0, 1, 2, 3], [1] * 3, [-6, 6, -6])
        self.assertEqual(result.witness.values, (0, 1, 1, 0))
        self.assertEqual(result.witness.quadratic_cost, 0)

    def test_zero_first_pivot_with_nonzero_next_coupling(self):
        result = find_zero_trace_witness([0, 1, 2, 3], [1] * 3, [3] * 3)
        self.assertEqual(result.witness.values, (0, 1, 0, 0))
        self.assertEqual(result.witness.quadratic_cost, 0)

    def test_positive_prefix_back_substitution_then_exact_zero(self):
        result = find_zero_trace_witness([0, 1, 2, 3], [1] * 3, [0, 0, F(9, 2)])
        self.assertEqual(result.positive_pivots, (F(2),))
        self.assertEqual(result.witness.values, (0, F(1, 2), 1, 0))
        self.assertEqual(result.witness.quadratic_cost, 0)

    def test_one_cell_has_no_nonzero_p1_zero_trace_function(self):
        result = find_zero_trace_witness([0, 1], [1], [100])
        self.assertEqual(result.status, "no_interior_variables")
        self.assertIsNone(result.witness)
        self.assertFalse(result.as_dict()["continuum_positivity_certified"])

    def test_refinement_finds_direction_missed_by_coarse_spaces(self):
        result = search_dyadic_zero_trace([0, 1], [1], [10], max_refinements=3)
        self.assertEqual(result.checked_cell_counts, (1, 2, 4, 8))
        self.assertEqual(result.refinements, 3)
        self.assertLess(result.result.witness.quadratic_cost, 0)
        for cells in (2, 4):
            coarse = find_zero_trace_witness([F(i, cells) for i in range(cells + 1)],
                                             [1] * cells, [10] * cells)
            self.assertEqual(coarse.status, "positive_definite_p1")

    def test_preserves_discontinuous_envelopes_under_bisection(self):
        result = search_dyadic_zero_trace([0, F(1, 3), 1], [2, 3], [-5, -7],
                                          max_refinements=1)
        self.assertEqual(result.result.times, (0, F(1, 6), F(1, 3), F(2, 3), 1))
        self.assertEqual(result.result.coefficient_lower, (2, 2, 3, 3))
        self.assertEqual(result.result.source_lower, (-5, -5, -7, -7))

    def test_exhausted_budgets_are_explicit_and_inconclusive(self):
        for options, status in (({"max_refinements": 0}, "refinement_budget_exhausted"),
                                ({"max_refinements": 4, "max_cells": 3},
                                 "cell_budget_exhausted")):
            result = search_dyadic_zero_trace([0, 1], [1], [10], **options)
            self.assertEqual(result.status, status)
            self.assertIsNone(result.result.witness)
            self.assertTrue(result.as_dict()["budget_exhaustion_is_inconclusive"])

    def test_scope_and_no_initial_value_requirement(self):
        result = search_dyadic_zero_trace([0, 1], [1], [100])
        receipt = result.as_dict()["result"]
        self.assertFalse(receipt["same_trajectory_envelopes_verified"])
        self.assertFalse(receipt["navier_stokes_blowup_proved"])
        self.assertFalse(receipt["continuum_positivity_certified"])
        self.assertFalse(receipt["witness"]["initial_lower_required"])

    def test_invalid_inputs_and_limits(self):
        for options in ({"max_refinements": True}, {"max_refinements": -1},
                        {"max_refinements": 21}, {"max_cells": True},
                        {"max_cells": MAX_CELLS + 1}, {"max_cells": 0}):
            with self.assertRaises(ValueError):
                search_dyadic_zero_trace([0, 1], [1], [10], **options)
        for args in (([0, 0, 1], [1, 1], [0, 0]),
                     ([0, 1], [True], [1]), ([0, 1], [0], [1]),
                     ([0, 1], [1], [1.0]), ([0, 1], [1], [])):
            with self.assertRaises(ValueError):
                find_zero_trace_witness(*args)
        with self.assertRaises(ValueError):
            search_dyadic_zero_trace([0, 1, 2], [1, 1], [0, 0], max_cells=1)

    def test_independent_leading_minor_oracle_and_direct_energy(self):
        rng = random.Random(110091)
        for cells in range(2, 7):
            for _ in range(20):
                times = [F(0)]
                for _ in range(cells):
                    times.append(times[-1] + F(rng.randint(1, 5), rng.randint(1, 5)))
                coefficients = [F(rng.randint(1, 5), rng.randint(1, 5))
                                for _ in range(cells)]
                sources = [F(rng.randint(-9, 15), rng.randint(1, 5))
                           for _ in range(cells)]
                matrix = polarized_matrix(times, coefficients, sources)
                positive = all(determinant([row[:k] for row in matrix[:k]]) > 0
                               for k in range(1, cells))
                result = find_zero_trace_witness(times, coefficients, sources)
                self.assertEqual(result.witness is None, positive)
                if result.witness is not None:
                    self.assertTrue(any(result.witness.values))
                    self.assertEqual(result.witness.values[0], 0)
                    self.assertEqual(result.witness.values[-1], 0)
                    direct = cell_energy(times, coefficients, sources, result.witness.values)
                    self.assertEqual(result.witness.quadratic_cost, direct)
                    self.assertLessEqual(direct, 0)


if __name__ == "__main__":
    unittest.main()
