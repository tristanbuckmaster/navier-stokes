#!/usr/bin/env python3
"""Standard-library tests for the B.39 weighted diagonal-dominance checker."""
import copy
import unittest

from b39_tree_diagonal_dominance import (
    CheckFailure, SCHEMA, verify_payload,
)


def zero():
    return [["0", "0"], ["0", "0"]]


def identity(scale="2"):
    return [[scale, "0"], ["0", scale]]


def node(node_id, children):
    return {
        "id": node_id,
        "children": children,
        "U": [0, 1],
        "N": identity(),
        "V": zero(),
        "H": identity(),
        "K": zero(),
        "H_prime": zero(),
        "K_prime": zero(),
    }


def valid_payload():
    return {
        "schema": SCHEMA,
        "root": "root",
        "global": {"m": ["1", "1"], "w": ["1", "1"]},
        "nodes": [node("root", ["leaf"]), node("leaf", [])],
    }


class B39Tests(unittest.TestCase):
    def test_two_node_tree_passes(self):
        self.assertTrue(verify_payload(valid_payload())["passed"])

    def test_single_node_tree_passes(self):
        data = valid_payload()
        data["nodes"] = [node("root", [])]
        self.assertTrue(verify_payload(data)["passed"])

    def test_absolute_error_matrix_can_cover_off_diagonal(self):
        data = valid_payload()
        for item in data["nodes"]:
            item["N"] = [["2", "-0.3"], ["-0.3", "2"]]
            item["H"] = identity("1")
            item["H_prime"] = [["0", "0.35"], ["0.35", "0"]]
            item["K"] = [["1", "-0.3"], ["-0.3", "1"]]
            item["K_prime"] = [["0", "0.35"], ["0.35", "0"]]
        self.assertTrue(verify_payload(data)["passed"])

    def test_first_b39_inequality_failure_is_rejected(self):
        data = valid_payload()
        data["nodes"][0]["N"] = [["1.1", "-0.3"], ["-0.3", "1.1"]]
        data["nodes"][0]["H"] = identity("1")
        data["nodes"][0]["H_prime"] = [["0", "0.1"], ["0.1", "0"]]
        with self.assertRaisesRegex(CheckFailure, "B39_first"):
            verify_payload(data)

    def test_second_b39_inequality_failure_is_rejected(self):
        data = valid_payload()
        data["nodes"][0]["K"] = [["0.1", "-0.3"], ["-0.3", "0.1"]]
        data["nodes"][0]["K_prime"] = [["0", "0.1"], ["0.1", "0"]]
        with self.assertRaisesRegex(CheckFailure, "B39_second"):
            verify_payload(data)

    def test_root_V_must_have_psd_sufficient_witness(self):
        data = valid_payload()
        data["nodes"][0]["V"] = [["-1", "0"], ["0", "1"]]
        with self.assertRaisesRegex(CheckFailure, "V_root"):
            verify_payload(data)

    def test_weighted_scaling_is_used(self):
        data = valid_payload()
        data["global"]["w"] = ["1", "2"]
        for item in data["nodes"]:
            item["N"] = [["0.2", "-0.1"], ["-0.1", "0.05"]]
            item["H"] = zero()
        self.assertTrue(verify_payload(data)["passed"])

    def test_nonpositive_weight_is_rejected(self):
        data = valid_payload()
        data["global"]["w"][0] = "[0, 1]"
        with self.assertRaisesRegex(CheckFailure, "not certified positive"):
            verify_payload(data)

    def test_negative_error_matrix_entry_is_rejected(self):
        data = valid_payload()
        data["nodes"][0]["H_prime"][0][1] = "[-0.1, 0.1]"
        data["nodes"][0]["H_prime"][1][0] = "[-0.1, 0.1]"
        with self.assertRaisesRegex(CheckFailure, "is negative"):
            verify_payload(data)

    def test_asymmetric_matrix_is_rejected(self):
        data = valid_payload()
        data["nodes"][0]["N"][0][1] = "0.1"
        with self.assertRaisesRegex(CheckFailure, "symmetry"):
            verify_payload(data)

    def test_unknown_child_is_rejected(self):
        data = valid_payload()
        data["nodes"][0]["children"] = ["missing"]
        with self.assertRaisesRegex(CheckFailure, "unknown child"):
            verify_payload(data)

    def test_cycle_is_rejected(self):
        data = valid_payload()
        data["nodes"][1]["children"] = ["root"]
        with self.assertRaisesRegex(CheckFailure, "root node must not have a parent"):
            verify_payload(data)

    def test_orphan_node_is_rejected(self):
        data = valid_payload()
        data["nodes"][0]["children"] = []
        with self.assertRaisesRegex(CheckFailure, "exactly one parent"):
            verify_payload(data)

    def test_shared_child_is_rejected(self):
        data = valid_payload()
        data["nodes"] = [
            node("root", ["left", "right"]),
            node("left", ["right"]),
            node("right", []),
        ]
        with self.assertRaisesRegex(CheckFailure, "exactly one parent"):
            verify_payload(data)

    def test_duplicate_child_is_rejected(self):
        data = valid_payload()
        data["nodes"][0]["children"] = ["leaf", "leaf"]
        with self.assertRaisesRegex(CheckFailure, "duplicate child"):
            verify_payload(data)

    def test_duplicate_node_id_is_rejected(self):
        data = valid_payload()
        data["nodes"].append(copy.deepcopy(data["nodes"][1]))
        with self.assertRaisesRegex(CheckFailure, "duplicate node id"):
            verify_payload(data)

    def test_invalid_pivot_index_is_rejected(self):
        data = valid_payload()
        data["nodes"][0]["U"] = [0, 2]
        with self.assertRaisesRegex(CheckFailure, "invalid or duplicate"):
            verify_payload(data)


if __name__ == "__main__":
    unittest.main(verbosity=2)
