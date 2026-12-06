"""Exact-rational tests for half-space coefficient-jet joins."""
from fractions import Fraction
import json
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from halfspace_coefficient_jet_audit import (
    BASIS, SCHEMA, audit_document,
)


def coefficients(c0=("1",), c1=("0",), c2=("2",), c3=None):
    result = {"0": list(c0), "1": list(c1), "2": list(c2)}
    if c3 is not None:
        result["3"] = list(c3)
    return result


def cell(lo, hi, coeffs):
    return {"lo": lo, "hi": hi, "eta_coefficients": coeffs}


def document(upper_cells=None, lower_cells=None, order=2):
    if upper_cells is None:
        upper_cells = [cell("0", "1", coefficients())]
    if lower_cells is None:
        lower_cells = [cell("0", "1", coefficients())]
    return {
        "schema": SCHEMA,
        "basis": BASIS,
        "sigma_definition_sha256": "a" * 64,
        "sigma_domain": ["0", "1"],
        "required_join_order": order,
        "upper": {"cells": upper_cells},
        "lower": {"cells": lower_cells},
    }


class HalfspaceCoefficientJetAuditTests(unittest.TestCase):
    def test_general_mirrored_c1_sign_condition_passes(self):
        upper = coefficients(c0=("1", "2"), c1=("3", "4"), c2=("5",))
        lower = coefficients(c0=("1", "2"), c1=("-3", "-4"), c2=("5",))
        report = audit_document(document(
            [cell("0", "1", upper)], [cell("0", "1", lower)]
        ))
        self.assertTrue(report["all_required_joins_passed"])
        defects = report["refined_intervals"][0]["defects"]
        self.assertEqual(defects["J1_c1_upper_plus_lower"], ["0"])

    def test_even_extension_special_case_requires_c1_zero(self):
        same = coefficients(c1=("1/4",))
        report = audit_document(document(
            [cell("0", "1", same)], [cell("0", "1", same)]
        ))
        item = report["refined_intervals"][0]
        self.assertFalse(item["required_join_passed"])
        self.assertEqual(item["defects"]["J1_c1_upper_plus_lower"], ["1/2"])

    def test_appendix_b20_d_term_jump_is_recovered_exactly(self):
        d_term = coefficients(c0=("1/2",), c1=("1/4",), c2=("0",))
        report = audit_document(document(
            [cell("0", "1", d_term)], [cell("0", "1", d_term)]
        ))
        item = report["refined_intervals"][0]
        self.assertEqual(item["defects"]["J1_c1_upper_plus_lower"], ["1/2"])
        surface = item["distributional_hessian"]
        self.assertEqual(surface["second_normal_delta_coefficient"], {
            "numerator_polynomial": ["1/2"], "denominator": "rho"
        })
        self.assertEqual(surface["second_normal_delta_coefficient_note"], "J1(sigma)/rho")

    def test_value_jump_produces_delta_prime(self):
        upper = coefficients(c0=("2",))
        lower = coefficients(c0=("1",))
        item = audit_document(document(
            [cell("0", "1", upper)], [cell("0", "1", lower)]
        ))["refined_intervals"][0]
        surface = item["distributional_hessian"]
        self.assertEqual(item["jet_status"]["C0"], "FAIL")
        self.assertEqual(surface["second_normal_delta_prime"], "present")
        self.assertEqual(surface["second_normal_delta_prime_coefficient"], ["1"])

    def test_first_jet_jump_produces_surface_delta(self):
        upper = coefficients(c1=("1",))
        lower = coefficients(c1=("1",))
        item = audit_document(document(
            [cell("0", "1", upper)], [cell("0", "1", lower)]
        ))["refined_intervals"][0]
        surface = item["distributional_hessian"]
        self.assertEqual(item["defects"]["J1_c1_upper_plus_lower"], ["2"])
        self.assertEqual(surface["second_normal_delta"], "present")
        self.assertEqual(surface["second_normal_delta_coefficient"]["denominator"], "rho")

    def test_second_jet_mismatch_fails_c2_without_surface_measure(self):
        upper = coefficients(c2=("3",))
        lower = coefficients(c2=("2",))
        item = audit_document(document(
            [cell("0", "1", upper)], [cell("0", "1", lower)]
        ))["refined_intervals"][0]
        surface = item["distributional_hessian"]
        self.assertEqual(item["jet_status"]["C2"], "FAIL")
        self.assertEqual(surface["second_normal_delta"], "absent")
        self.assertEqual(surface["second_normal_trace_difference_numerator"], {
            "polynomial": ["2"], "denominator": "rho^2"
        })

    def test_common_refinement_handles_different_partitions(self):
        upper_a = coefficients(c0=("1", "2"), c1=("3",), c2=("5",), c3=("7",))
        upper_b = coefficients(c0=("2", "-1"), c1=("5",), c2=("9", "1"), c3=("8",))
        lower_a = coefficients(c0=("1", "2"), c1=("-3",), c2=("5",), c3=("99",))
        lower_b = coefficients(c0=("2", "-1"), c1=("-5",), c2=("9", "1"), c3=("-99",))
        upper = [cell("0", "1/2", upper_a), cell("1/2", "1", upper_b)]
        lower = [
            cell("0", "1/3", lower_a),
            cell("1/3", "1/2", lower_a),
            cell("1/2", "1", lower_b),
        ]
        report = audit_document(document(upper, lower))
        self.assertTrue(report["all_required_joins_passed"])
        self.assertEqual(report["common_refinement_cell_count"], 3)
        self.assertFalse(report["within_side_spline_joins_checked"])
        self.assertFalse(report["full_certificate_verified"])

    def test_eta_powers_at_least_three_do_not_change_two_jet(self):
        upper = coefficients(c3=("100",))
        lower = coefficients(c3=("-999",))
        report = audit_document(document(
            [cell("0", "1", upper)], [cell("0", "1", lower)]
        ))
        self.assertTrue(report["all_required_joins_passed"])

    def test_exact_rational_difference_below_binary64_resolution_is_detected(self):
        left = Fraction(1, 2**60)
        right = left + Fraction(1, 2**120)
        self.assertEqual(float(left), float(right))
        upper = coefficients(c0=(str(left),))
        lower = coefficients(c0=(str(right),))
        report = audit_document(document(
            [cell("0", "1", upper)], [cell("0", "1", lower)]
        ))
        self.assertFalse(report["all_required_joins_passed"])
        self.assertNotEqual(
            report["refined_intervals"][0]["defects"]["J0_c0_upper_minus_lower"],
            ["0"],
        )

    def test_order_zero_only_enforces_continuity(self):
        upper = coefficients(c1=("1",))
        lower = coefficients(c1=("1",))
        item = audit_document(document(
            [cell("0", "1", upper)], [cell("0", "1", lower)], order=0
        ))["refined_intervals"][0]
        self.assertTrue(item["required_join_passed"])
        self.assertEqual(item["required_status"]["C1"], "not_required")
        self.assertEqual(item["jet_status"]["C1"], "FAIL")

    def test_partition_gap_is_rejected(self):
        upper = [cell("0", "1", coefficients())]
        lower = [cell("0", "1/2", coefficients()), cell("2/3", "1", coefficients())]
        with self.assertRaises(ValueError):
            audit_document(document(upper, lower))

    def test_partition_overlap_or_unsorted_cells_is_rejected(self):
        upper = [cell("0", "2/3", coefficients()), cell("1/2", "1", coefficients())]
        with self.assertRaises(ValueError):
            audit_document(document(upper, [cell("0", "1", coefficients())]))

    def test_floating_point_coefficients_are_rejected(self):
        upper = coefficients(c0=(1.25,))
        with self.assertRaises(ValueError):
            audit_document(document([cell("0", "1", upper)], [cell("0", "1", coefficients())]))

    def test_missing_first_three_eta_coefficients_is_rejected(self):
        bad = {"0": ["1"], "1": ["0"]}
        with self.assertRaises(ValueError):
            audit_document(document(
                [cell("0", "1", bad)], [cell("0", "1", coefficients())]
            ))

    def test_bad_sigma_hash_or_join_order_is_rejected(self):
        bad_hash = document()
        bad_hash["sigma_definition_sha256"] = "not-a-hash"
        with self.assertRaises(ValueError):
            audit_document(bad_hash)
        bad_order = document()
        bad_order["required_join_order"] = True
        with self.assertRaises(ValueError):
            audit_document(bad_order)


    def test_cli_valid_input_reports_precheck_not_certificate(self):
        script = Path(__file__).with_name("halfspace_coefficient_jet_audit.py")
        payload = json.dumps(document())
        result = subprocess.run(
            [sys.executable, "-B", str(script)],
            input=payload, text=True, capture_output=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertTrue(report["all_required_joins_passed"])
        self.assertFalse(report["full_certificate_verified"])

    def test_cli_rejects_json_floats_and_duplicate_keys(self):
        script = Path(__file__).with_name("halfspace_coefficient_jet_audit.py")
        bad = document()
        bad["sigma_domain"] = [0.5, "1"]
        result = subprocess.run(
            [sys.executable, "-B", str(script)],
            input=json.dumps(bad), text=True, capture_output=True, check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertFalse(json.loads(result.stdout)["full_certificate_verified"])

        result = subprocess.run(
            [sys.executable, "-B", str(script)],
            input='{"schema":"first","schema":"second"}',
            text=True, capture_output=True, check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("duplicate JSON key", json.loads(result.stdout)["error"])


if __name__ == "__main__":
    unittest.main()
