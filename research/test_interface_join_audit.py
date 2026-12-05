"""Exact-rational tests for interface join and surface-term auditing."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from interface_join_audit import SCHEMA, audit_document


def sample(kind="mirrored_plane"):
    if kind == "mirrored_plane":
        strain_lower, strain_upper = ["1", "-2", "3"], ["1", "2", "3"]
        vort_lower, vort_upper = ["2", "-4", "6"], ["2", "4", "6"]
    else:
        strain_lower = strain_upper = ["1", "2", "3"]
        vort_lower = vort_upper = ["2", "4", "6"]
    return {
        "schema": SCHEMA,
        "interfaces": [{
            "id": "test-interface",
            "kind": kind,
            "multipliers": {
                "strain": {"lower": strain_lower, "upper": strain_upper},
                "vorticity": {"lower": vort_lower, "upper": vort_upper},
                "eps": {"lower": ["1"], "upper": ["1"]},
                "mu": {"lower": ["2"], "upper": ["2"]},
            },
        }],
    }


class InterfaceJoinAuditTests(unittest.TestCase):
    def test_mirrored_plane_parity_passes(self):
        report = audit_document(sample())
        self.assertTrue(report["trace_joins_passed"])
        self.assertFalse(report["full_certificate_verified"])
        self.assertEqual(report["interfaces"][0]["multipliers"]["strain"]
                         ["normal_derivative_jump"], "0")

    def test_ordinary_mesh_join_uses_no_parity_flip(self):
        report = audit_document(sample("mesh"))
        self.assertTrue(report["trace_joins_passed"])

    def test_passing_trace_does_not_claim_global_regularity_or_certificate(self):
        report = audit_document(sample())
        strain = report["interfaces"][0]["multipliers"]["strain"]
        self.assertTrue(strain["schema_join_satisfied"])
        self.assertFalse(strain["global_regularity_checked"])
        self.assertFalse(report["full_certificate_verified"])

    def test_absolute_value_witness_exposes_hessian_surface_term(self):
        document = sample()
        row = document["interfaces"][0]["multipliers"]["strain"]
        row["lower"] = ["0", "1", "0"]
        row["upper"] = ["0", "1", "0"]
        report = audit_document(document)
        result = report["interfaces"][0]["multipliers"]["strain"]
        self.assertFalse(result["schema_join_satisfied"])
        self.assertEqual(result["normal_derivative_jump"], "2")
        self.assertEqual(result["hessian_surface_term"], "present")

    def test_smooth_odd_profile_passes_mirrored_derivative_join(self):
        document = sample()
        row = document["interfaces"][0]["multipliers"]["strain"]
        row["lower"] = ["0", "-1", "0"]
        row["upper"] = ["0", "1", "0"]
        report = audit_document(document)
        self.assertTrue(report["interfaces"][0]["multipliers"]["strain"]
                        ["schema_join_satisfied"])

    def test_second_derivative_mismatch_is_schema_failure_without_delta(self):
        document = sample()
        row = document["interfaces"][0]["multipliers"]["strain"]
        row["lower"] = ["1", "-2", "3"]
        row["upper"] = ["1", "2", "4"]
        result = audit_document(document)["interfaces"][0]["multipliers"]["strain"]
        self.assertFalse(result["schema_join_satisfied"])
        self.assertEqual(result["normal_derivative_jump"], "0")
        self.assertEqual(result["hessian_surface_term"], "absent")

    def test_eps_mu_only_require_value_join_in_trace_schema(self):
        document = sample()
        eps = document["interfaces"][0]["multipliers"]["eps"]
        eps["lower"] = ["1", "2"]
        eps["upper"] = ["1", "9"]
        result = audit_document(document)["interfaces"][0]["multipliers"]["eps"]
        self.assertTrue(result["schema_join_satisfied"])
        self.assertEqual(result["normal_derivative_jump"], "11")
        self.assertEqual(result["hessian_surface_term"], "not_used_by_current_formula")
        self.assertTrue(result["lipschitz_hypothesis_required"])
        self.assertFalse(result["lipschitz_hypothesis_checked"])

    def test_value_jump_creates_first_derivative_surface_term(self):
        document = sample()
        document["interfaces"][0]["multipliers"]["eps"]["upper"] = ["3"]
        result = audit_document(document)["interfaces"][0]["multipliers"]["eps"]
        self.assertFalse(result["schema_join_satisfied"])
        self.assertEqual(result["function_value_jump"], "2")
        self.assertEqual(result["first_derivative_surface_term"], "present")

    def test_missing_required_strain_derivative_fails_closed(self):
        document = sample()
        document["interfaces"][0]["multipliers"]["strain"]["lower"] = ["1", "2"]
        document["interfaces"][0]["multipliers"]["strain"]["upper"] = ["1", "2"]
        with self.assertRaises(ValueError):
            audit_document(document)

    def test_floating_point_trace_is_rejected(self):
        document = sample()
        document["interfaces"][0]["multipliers"]["eps"]["lower"] = [1.25]
        with self.assertRaises(ValueError):
            audit_document(document)

    def test_unknown_or_missing_multiplier_is_rejected(self):
        document = sample()
        document["interfaces"][0]["multipliers"]["other"] = {"lower": ["0"], "upper": ["0"]}
        with self.assertRaises(ValueError):
            audit_document(document)

    def test_duplicate_interface_id_is_rejected(self):
        document = sample()
        document["interfaces"].append(copy.deepcopy(document["interfaces"][0]))
        with self.assertRaises(ValueError):
            audit_document(document)

    def test_exact_rational_normalization(self):
        document = sample()
        eps = document["interfaces"][0]["multipliers"]["eps"]
        eps["lower"], eps["upper"] = ["2/6"], ["1/3"]
        result = audit_document(document)["interfaces"][0]["multipliers"]["eps"]
        self.assertTrue(result["schema_join_satisfied"])
        self.assertEqual(result["function_value_jump"], "0")


if __name__ == "__main__":
    unittest.main()
