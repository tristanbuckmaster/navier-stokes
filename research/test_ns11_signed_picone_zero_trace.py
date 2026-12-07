"""Independent direct-energy checks for zero-trace Picone certificates."""
from fractions import Fraction as F
import random
import unittest

from signed_picone import MAX_CELLS
from signed_picone_direction import find_noncoercive_witness
from signed_picone_zero_trace import check_zero_trace


def direct_cell_energy(times, coefficients, sources, values):
    """Independent cell formula; does not call the production evaluator."""
    answer = F(0)
    for i, (a, f) in enumerate(zip(coefficients, sources)):
        h = times[i + 1] - times[i]
        left, right = values[i:i + 2]
        answer += (right - left) ** 2 / (a * h)
        answer -= f * h * (left * left + left * right + right * right) / 3
    return answer


class ZeroTracePiconeTests(unittest.TestCase):
    def test_exact_negative_tent_needs_no_initial_value(self):
        receipt = check_zero_trace([0, "1/2", 1], [1, 1], [16, 16], [0, 1, 0])
        self.assertEqual(receipt.quadratic_cost, F(-4, 3))
        self.assertTrue(receipt.nonpositive)
        self.assertFalse(receipt.as_dict()["initial_lower_required"])
        self.assertEqual(receipt.as_dict()["conclusion"],
                         "conditional_scalar_noncontinuation")

    def test_exact_null_tent_is_accepted(self):
        receipt = check_zero_trace([0, "1/2", 1], [1, 1], [12, 12], [0, 1, 0])
        self.assertEqual(receipt.quadratic_cost, 0)
        self.assertTrue(receipt.nonpositive)

    def test_positive_tent_is_inconclusive(self):
        receipt = check_zero_trace([0, "1/2", 1], [1, 1], [0, 0], [0, 1, 0])
        self.assertEqual(receipt.quadratic_cost, 4)
        self.assertFalse(receipt.nonpositive)
        self.assertEqual(receipt.as_dict()["conclusion"], "inconclusive")

    def test_neutral_null_block_without_affine_escape(self):
        times, a, f = [0, 1, 2, 3], [1, 1, 1], [-6, 6, -6]
        direction_search = find_noncoercive_witness(times, a, f, -100)
        self.assertEqual(direction_search.status, "semidefinite_without_affine_escape")
        receipt = check_zero_trace(times, a, f, [0, 1, 1, 0])
        self.assertEqual(receipt.quadratic_cost, 0)
        self.assertTrue(receipt.nonpositive)

    def test_zero_vector_is_rejected(self):
        for times, a, f, values in (
            ([0, 1], [1], [100], [0, 0]),
            ([0, F(1, 2), 1], [1, 1], [100, 100], [0, 0, 0]),
        ):
            with self.assertRaisesRegex(ValueError, "must be nonzero"):
                check_zero_trace(times, a, f, values)

    def test_endpoint_and_length_validation(self):
        for values in ([1, 1, 0], [0, 1, 1], [0, 1], []):
            with self.assertRaises(ValueError):
                check_zero_trace([0, F(1, 2), 1], [1, 1], [12, 12], values)

    def test_exact_input_and_mesh_validation(self):
        for bad in (True, False, 0.5, float("nan"), float("inf"),
                    "0.5", "1/0", " 1", None):
            with self.assertRaises(ValueError):
                check_zero_trace([0, "1/2", 1], [1, 1], [12, 12], [0, bad, 0])
        invalid = [
            ([], [], [], []),
            ([0, 1, 1], [1, 1], [0, 0], [0, 1, 0]),
            ([0, 1, 2], [1, 0], [0, 0], [0, 1, 0]),
            ([0, 1, 2], [1, 1], [0], [0, 1, 0]),
            (list(range(MAX_CELLS + 2)), [1] * (MAX_CELLS + 1),
             [0] * (MAX_CELLS + 1), [0] * (MAX_CELLS + 2)),
        ]
        for args in invalid:
            with self.assertRaises(ValueError):
                check_zero_trace(*args)

    def test_no_tolerance_at_positive_null_boundary(self):
        epsilon = F(1, 10 ** 30)
        receipt = check_zero_trace([0, "1/2", 1], [1, 1],
                                   [12 - epsilon] * 2, [0, 1, 0])
        self.assertEqual(receipt.quadratic_cost, epsilon / 3)
        self.assertFalse(receipt.nonpositive)

    def test_sign_and_amplitude_scaling(self):
        args = ([0, F(1, 3), 1], [2, 3], [-4, 8])
        base = check_zero_trace(*args, [0, F(2, 7), 0]).quadratic_cost
        self.assertEqual(check_zero_trace(*args, [0, F(-2, 7), 0]).quadratic_cost,
                         base)
        self.assertEqual(check_zero_trace(*args, [0, F(6, 7), 0]).quadratic_cost,
                         9 * base)

    def test_weaker_envelopes_raise_cost(self):
        t, v = [0, F(1, 3), 1], [0, 1, 0]
        base = check_zero_trace(t, [2, 3], [-1, 2], v).quadratic_cost
        self.assertGreater(check_zero_trace(t, [1, 2], [-1, 2], v).quadratic_cost,
                           base)
        self.assertGreater(check_zero_trace(t, [2, 3], [-2, 1], v).quadratic_cost,
                           base)

    def test_time_change_preserves_cost(self):
        t, a, f, v = [F(0), F(1, 3), F(1)], [1, 3], [-2, 1], [0, F(2, 3), 0]
        base = check_zero_trace(t, a, f, v).quadratic_cost
        transformed = check_zero_trace([x / 5 + 7 for x in t],
                                       [5 * x for x in a], [5 * x for x in f], v)
        self.assertEqual(transformed.quadratic_cost, base)

    def test_independent_direct_formula_on_deterministic_controls(self):
        rng = random.Random(11007)
        for cell_count in range(2, 8):
            for _ in range(10):
                t = [F(0)]
                for _ in range(cell_count):
                    t.append(t[-1] + F(rng.randint(1, 5), rng.randint(1, 5)))
                a = [F(rng.randint(1, 7), rng.randint(1, 5))
                     for _ in range(cell_count)]
                f = [F(rng.randint(-9, 15), rng.randint(1, 5))
                     for _ in range(cell_count)]
                v = [F(0)] + [F(rng.randint(-5, 5), rng.randint(1, 5))
                               for _ in range(cell_count - 1)] + [F(0)]
                if not any(v):
                    v[1] = F(1)
                receipt = check_zero_trace(t, a, f, v)
                self.assertEqual(receipt.quadratic_cost, direct_cell_energy(t, a, f, v))
                self.assertEqual(receipt.nonpositive, receipt.quadratic_cost <= 0)
                self.assertFalse(receipt.as_dict()["same_trajectory_envelopes_verified"])
                self.assertFalse(receipt.as_dict()["navier_stokes_blowup_proved"])


if __name__ == "__main__":
    unittest.main()
