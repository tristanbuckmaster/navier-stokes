#!/usr/bin/env python3
"""Standard-library tests for the Appendix B.40 reference checker."""
import copy
import unittest
from fractions import Fraction

from b40_tree_matrix_reference import (
    CheckFailure, Interval, SCHEMA, verify_payload,
)


def valid_payload():
    return {
        "schema": SCHEMA,
        "global": {
            "p": ["2", "3"],
            "m": ["1", "1"],
            "w": ["1", "1"],
        },
        "nodes": [{
            "id": "root",
            "U": [0, 1],
            "p_xi": {"0": "1", "1": "2"},
            "H": [["2", "0"], ["0", "3"]],
            "K": [["0", "0"], ["0", "0"]],
            "H_prime": [["0", "0"], ["0", "0"]],
            "K_prime": [["0", "0"], ["0", "0"]],
            "Y_prime": [[], []],
            "Y": [[], []],
        }],
    }


class IntervalTests(unittest.TestCase):
    def test_decimal_scientific_endpoints_are_exact(self):
        value = Interval.parse("[1.0e-3, 2.5e-3]")
        self.assertEqual(value.lo, Fraction(1, 1000))
        self.assertEqual(value.hi, Fraction(1, 400))

    def test_float_and_boolean_inputs_are_rejected(self):
        for raw in (0.1, True):
            with self.subTest(raw=raw):
                with self.assertRaises(CheckFailure):
                    Interval.parse(raw)

    def test_reversed_interval_is_rejected(self):
        with self.assertRaises(CheckFailure):
            Interval.parse("[2, 1]")

    def test_nonfinite_and_zero_denominator_inputs_are_rejected(self):
        for raw in ("NaN", "Infinity", "1/0"):
            with self.subTest(raw=raw):
                with self.assertRaises(CheckFailure):
                    Interval.parse(raw)

    def test_multiplication_uses_all_four_endpoint_products(self):
        product = Interval.parse("[-1, 2]") * Interval.parse("[-3, 4]")
        self.assertEqual(product.lo, Fraction(-6))
        self.assertEqual(product.hi, Fraction(8))


class B40Tests(unittest.TestCase):
    def test_exact_diagonal_identity_passes(self):
        self.assertTrue(verify_payload(valid_payload())["passed"])

    def test_nonzero_gram_terms_cancel_exactly(self):
        data = valid_payload()
        node = data["nodes"][0]
        node["Y_prime"] = [["1"], ["0"]]
        node["Y"] = [["0"], ["1"]]
        node["H"] = [["3", "0"], ["0", "2"]]
        self.assertTrue(verify_payload(data)["passed"])

    def test_row_sum_failure_is_rejected(self):
        data = valid_payload()
        node = data["nodes"][0]
        node["H"] = [["2", "0.1"], ["0.1", "3"]]
        data["global"]["m"] = ["0.05", "0.05"]
        with self.assertRaisesRegex(CheckFailure, "B.40 row"):
            verify_payload(data)

    def test_interval_upper_bound_not_midpoint_is_used(self):
        data = valid_payload()
        node = data["nodes"][0]
        node["H"] = [["2", "[0.09, 0.11]"],
                     ["[0.09, 0.11]", "3"]]
        data["global"]["m"] = ["0.10", "0.10"]
        with self.assertRaisesRegex(CheckFailure, "B.40 row"):
            verify_payload(data)

    def test_exact_endpoint_equality_passes(self):
        data = valid_payload()
        node = data["nodes"][0]
        node["H"] = [["2", "[0.09, 0.11]"],
                     ["[0.09, 0.11]", "3"]]
        data["global"]["m"] = ["0.11", "0.11"]
        self.assertTrue(verify_payload(data)["passed"])

    def test_weighted_row_bound_uses_diagonal_scaling(self):
        data = valid_payload()
        node = data["nodes"][0]
        node["H"] = [["2", "0.1"], ["0.1", "3"]]
        data["global"]["m"] = ["0.1", "0.2"]
        data["global"]["w"] = ["1", "2"]
        self.assertTrue(verify_payload(data)["passed"])

    def test_pivot_gap_is_checked_with_worst_case_endpoints(self):
        data = valid_payload()
        data["global"]["p"][0] = "[2.0, 2.1]"
        data["global"]["m"][0] = "[0.9, 1.0]"
        data["nodes"][0]["p_xi"]["0"] = "[1.0, 1.1]"
        with self.assertRaisesRegex(CheckFailure, "p_xi"):
            verify_payload(data)

    def test_nonpositive_weight_is_rejected(self):
        data = valid_payload()
        data["global"]["w"][0] = "[0, 1]"
        with self.assertRaisesRegex(CheckFailure, "not certified positive"):
            verify_payload(data)

    def test_negative_error_matrix_entry_is_rejected(self):
        data = valid_payload()
        data["nodes"][0]["H_prime"][0][0] = "[-0.01, 0.01]"
        with self.assertRaisesRegex(CheckFailure, "is negative"):
            verify_payload(data)

    def test_asymmetric_matrix_is_rejected(self):
        data = valid_payload()
        data["nodes"][0]["H"][0][1] = "0.1"
        with self.assertRaisesRegex(CheckFailure, "symmetry"):
            verify_payload(data)

    def test_ragged_rectangular_matrix_is_rejected(self):
        data = valid_payload()
        data["nodes"][0]["Y"] = [["1"], []]
        with self.assertRaisesRegex(CheckFailure, "ragged"):
            verify_payload(data)

    def test_missing_pivot_entry_is_rejected(self):
        data = valid_payload()
        del data["nodes"][0]["p_xi"]["1"]
        with self.assertRaisesRegex(CheckFailure, "keys must match U"):
            verify_payload(data)

    def test_duplicate_node_ids_are_rejected(self):
        data = valid_payload()
        data["nodes"].append(copy.deepcopy(data["nodes"][0]))
        with self.assertRaisesRegex(CheckFailure, "duplicate node id"):
            verify_payload(data)

    def test_schema_version_is_explicit(self):
        data = valid_payload()
        data["schema"] = "unknown"
        with self.assertRaises(CheckFailure):
            verify_payload(data)

    def test_zero_column_gram_matrices_are_supported(self):
        self.assertTrue(verify_payload(valid_payload())["passed"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
