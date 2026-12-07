"""Exact controls for negative/zero-pivot Picone witness extraction."""
from fractions import Fraction as F
import itertools
import random
import unittest

from signed_picone import witness_cost
from signed_picone_direction import find_noncoercive_witness


def determinant(matrix):
    """Independent dense determinant, with row pivoting and exact fractions."""
    matrix = [row[:] for row in matrix]
    value = F(1)
    for column in range(len(matrix)):
        pivot_row = next((row for row in range(column, len(matrix))
                          if matrix[row][column]), None)
        if pivot_row is None:
            return F(0)
        if pivot_row != column:
            matrix[column], matrix[pivot_row] = matrix[pivot_row], matrix[column]
            value = -value
        pivot = matrix[column][column]
        value *= pivot
        for row in range(column + 1, len(matrix)):
            factor = matrix[row][column] / pivot
            for j in range(column + 1, len(matrix)):
                matrix[row][j] -= factor * matrix[column][j]
    return value


class NoncoerciveDirectionTests(unittest.TestCase):
    def test_negative_first_pivot_yields_verified_integer_scaled_witness(self):
        result = find_noncoercive_witness([0, F(1, 2), 1], [1, 1], [16, 16], -10)
        witness = result.witness
        self.assertEqual(witness.kind, "negative_ldlt_pivot")
        self.assertEqual(witness.direction, (F(1),))
        self.assertEqual(witness.quadratic, F(-4, 3))
        self.assertEqual(witness.boundary_pairing, F(-10, 3))
        self.assertEqual(witness.scale, 3)
        self.assertEqual(witness.values, (F(1), F(3), F(0)))
        self.assertEqual(witness.receipt.cost, F(-98, 3))
        self.assertEqual(witness.receipt.margin, F(68, 3))
        positive_pairing = find_noncoercive_witness([0, 1, 2], [1, 1], [-12, 24], -10).witness
        self.assertEqual(positive_pairing.boundary_pairing, 1)
        self.assertEqual(positive_pairing.scale, -3)
        self.assertEqual(positive_pairing.receipt.cost, -19)

    def test_zero_pivot_with_boundary_coupling_escapes_linearly(self):
        result = find_noncoercive_witness([0, F(1, 2), 1], [1, 1], [12, 12], -10)
        witness = result.witness
        self.assertEqual(witness.kind, "null_direction_boundary_coupling")
        self.assertEqual(witness.quadratic, 0)
        self.assertEqual(witness.boundary_pairing, -3)
        self.assertEqual(witness.scale, 2)
        self.assertEqual(witness.receipt.cost, -12)
        self.assertEqual(witness.receipt.margin, 2)
        positive_pairing = find_noncoercive_witness([0, 1, 2], [1, 1], [-12, 18], -10).witness
        self.assertEqual(positive_pairing.boundary_pairing, 1)
        self.assertEqual(positive_pairing.scale, -8)
        self.assertEqual(positive_pairing.receipt.cost, -11)

    def test_zero_pivot_with_outgoing_coupling_builds_negative_direction(self):
        result = find_noncoercive_witness([0, 1, 2, 3], [1, 1, 1], [3, 3, 0], -10)
        witness = result.witness
        self.assertEqual(witness.kind, "zero_pivot_nonzero_coupling")
        self.assertEqual(witness.direction, (F(1), F(3, 5)))
        self.assertEqual(witness.quadratic, F(-36, 25))
        self.assertEqual(witness.receipt.cost, F(-549, 25))
        self.assertEqual(witness.receipt.margin, F(299, 25))
        for last_source in (3, 6, 30):
            # The next diagonal is respectively zero, negative, and more
            # negative; the same construction must remain strictly negative.
            other = find_noncoercive_witness([0, 1, 2, 3], [1] * 3,
                                             [3, 3, last_source], -10).witness
            self.assertEqual(other.kind, "zero_pivot_nonzero_coupling")
            self.assertLess(other.quadratic, 0)
            self.assertTrue(other.receipt.strict_margin_positive)

    def test_later_negative_pivot_uses_back_substituted_direction(self):
        result = find_noncoercive_witness([0, 1, 2, 3], [1, 1, 1], [0, 0, 10], -10)
        witness = result.witness
        self.assertEqual(witness.interior_node, 2)
        self.assertEqual(witness.direction, (F(1, 2), F(1)))
        self.assertEqual(witness.quadratic, F(-11, 6))
        self.assertEqual(witness.receipt.cost, F(-37, 2))

    def test_neutral_null_block_does_not_mask_later_negative_block(self):
        result = find_noncoercive_witness([0, 1, 2, 3, 4], [1] * 4,
                                          [-6, 6, -6, 15], -10)
        self.assertEqual(result.neutral_null_blocks, 1)
        self.assertEqual(result.witness.direction, (F(0), F(0), F(1)))
        self.assertEqual(result.witness.quadratic, -1)
        self.assertEqual(result.witness.values, (F(1), F(0), F(0), F(4), F(0)))
        self.assertEqual(result.witness.receipt.cost, -13)

    def test_neutral_null_block_without_escape_is_reported_precisely(self):
        result = find_noncoercive_witness([0, 1, 2, 3], [1] * 3, [-6, 6, -6], 4)
        self.assertIsNone(result.witness)
        self.assertEqual(result.status, "semidefinite_without_affine_escape")
        self.assertEqual(result.neutral_null_blocks, 1)
        # No escaping direction does not prove finite continuation: here the
        # baseline cost is 3, so an ordinary witness already beats m*=4.
        self.assertEqual(witness_cost([0, 1, 2, 3], [1] * 3,
                                      [-6, 6, -6], [1, 0, 0, 0]), 3)

    def test_later_neutral_null_block_does_not_divide_by_zero(self):
        result = find_noncoercive_witness([0, 1, 2, 3], [1] * 3, [0, -6, 12], 0)
        self.assertIsNone(result.witness)
        self.assertEqual(result.status, "semidefinite_without_affine_escape")

    def test_positive_definite_and_no_interior_cases_are_not_pde_decisions(self):
        result = find_noncoercive_witness([0, F(1, 2), 1], [1, 1], [0, 0], 2)
        self.assertEqual(result.status, "positive_definite_interior")
        self.assertIsNone(result.witness)
        one_cell = find_noncoercive_witness([0, 1], [1], [100], 0)
        self.assertEqual(one_cell.status, "no_interior_variables")
        self.assertIsNone(one_cell.witness)
        self.assertFalse(one_cell.as_dict()["navier_stokes_blowup_proved"])

    def test_huge_negative_initial_bound_and_exact_square_boundary(self):
        for initial in (-10**30, F(-2, 3), F(-2, 3) - F(4, 3) * 9):
            result = find_noncoercive_witness([0, F(1, 2), 1], [1, 1], [16, 16], initial)
            self.assertTrue(result.witness.receipt.strict_margin_positive)
            self.assertIs(type(result.witness.scale), int)

    def test_returned_receipts_keep_conditionals_and_false_pde_flags(self):
        result = find_noncoercive_witness([0, F(1, 2), 1], [1, 1], [12, 12], -10)
        data = result.as_dict()
        self.assertFalse(data["same_trajectory_envelopes_verified"])
        self.assertFalse(data["navier_stokes_blowup_proved"])
        self.assertEqual(data["witness"]["receipt"]["conclusion"], "conditional_scalar_noncontinuation")
        self.assertFalse(data["witness"]["receipt"]["same_trajectory_envelopes_verified"])
        self.assertFalse(data["witness"]["receipt"]["navier_stokes_blowup_proved"])

    def test_invalid_meshes_and_inexact_inputs_are_rejected(self):
        cases = [
            ([0, 1], [0], [0], 0),
            ([0, 0], [1], [0], 0),
            ([0, 1], [1], [], 0),
            ([0, 1], [True], [0], 0),
            ([0, 1], [1], [0], 0.5),
        ]
        for args in cases:
            with self.subTest(args=args), self.assertRaises(ValueError):
                find_noncoercive_witness(*args)

    def test_random_small_matrices_against_all_principal_minors(self):
        rng = random.Random(110512)
        for n in range(2, 6):
            times = [F(i, n) for i in range(n + 1)]
            for trial in range(15):
                coefficients = [F(rng.randrange(1, 5)) for _ in range(n)]
                sources = [F(rng.randrange(-10, 61)) for _ in range(n)]
                result = find_noncoercive_witness(times, coefficients, sources, -100)
                with self.subTest(cells=n, trial=trial):
                    if result.witness is not None:
                        self.assertTrue(result.witness.receipt.strict_margin_positive)
                        actual = witness_cost(times, coefficients, sources, result.witness.values)
                        self.assertEqual(actual, result.witness.receipt.cost)
                    else:
                        # Recover the whole quadratic matrix by energy
                        # polarization, independently of tridiagonal LDL.
                        baseline = [F(1)] + [F(0)] * n
                        constant = witness_cost(times, coefficients, sources, baseline)
                        matrix = [[F(0)] * (n - 1) for _ in range(n - 1)]
                        linear = []
                        for j in range(n - 1):
                            plus, minus = baseline[:], baseline[:]
                            plus[j + 1], minus[j + 1] = F(1), F(-1)
                            jp = witness_cost(times, coefficients, sources, plus)
                            jm = witness_cost(times, coefficients, sources, minus)
                            matrix[j][j] = (jp + jm) / 2 - constant
                            linear.append((jp - jm) / 2)
                        for j in range(n - 1):
                            for k in range(j + 1, n - 1):
                                both = baseline[:]
                                both[j + 1] = both[k + 1] = F(1)
                                mixed = witness_cost(times, coefficients, sources, both)
                                matrix[j][k] = matrix[k][j] = (
                                    mixed - constant - linear[j] - linear[k]
                                    - matrix[j][j] - matrix[k][k]
                                ) / 2
                        for size in range(1, n):
                            for indices in itertools.combinations(range(n - 1), size):
                                minor = [[matrix[i][j] for j in indices] for i in indices]
                                self.assertGreaterEqual(determinant(minor), 0)


if __name__ == "__main__":
    unittest.main()
