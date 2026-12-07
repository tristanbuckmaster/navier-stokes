"""Receipt arithmetic modes preserve the existing evidence and task gates."""
from copy import deepcopy
import unittest

from moana_contracts import classify_claim, validate_result_manifest
from test_moana_contracts import RESULT, SHA_A, SHA_D, TASK


class ExactArithmeticReceiptTests(unittest.TestCase):
    def exact_result(self):
        result = deepcopy(RESULT)
        result["proof_status"] = "interval-validated"
        result["proof_artifacts"] = {
            "interval_certificate_sha256": SHA_D,
            "interval_arithmetic_kind": "exact-rational",
        }
        return result

    def rejected(self, result, error, task=TASK):
        errors = validate_result_manifest(result, task)
        self.assertIn(error, errors)
        self.assertEqual(classify_claim(result, errors), "rejected")

    def test_exact_rational_receipt_needs_no_invented_precision(self):
        result = self.exact_result()
        before = deepcopy(result)
        errors = validate_result_manifest(result, TASK)
        self.assertEqual(errors, [])
        self.assertEqual(classify_claim(result, errors), "interval-validated")
        self.assertNotIn("interval_precision_bits", result["proof_artifacts"])
        self.assertEqual(result, before)

    def test_legacy_and_explicit_finite_precision_remain_accepted(self):
        for explicit in (False, True):
            for bits in (1, 53, 256, 4096):
                with self.subTest(explicit=explicit, bits=bits):
                    result = self.exact_result()
                    artifacts = result["proof_artifacts"]
                    del artifacts["interval_arithmetic_kind"]
                    artifacts["interval_precision_bits"] = bits
                    if explicit:
                        artifacts["interval_arithmetic_kind"] = "finite-precision"
                    self.assertEqual(validate_result_manifest(result, TASK), [])

    def test_exact_rational_forbids_every_precision_value_including_sentinels(self):
        for value in (None, 0, -1, 256, 256.0, True, False, "infinite",
                      "exact", "256", float("inf"), float("nan"), [], {}):
            with self.subTest(value=value):
                result = self.exact_result()
                result["proof_artifacts"]["interval_precision_bits"] = value
                self.rejected(result, "interval_precision_forbidden_for_exact_rational")

    def test_finite_precision_rejects_missing_float_boolean_or_string_bits(self):
        for explicit in (False, True):
            for value in (None, 0, -1, 256.0, True, False, "256", "infinite",
                          float("inf"), float("nan"), [], {}):
                with self.subTest(explicit=explicit, value=value):
                    result = self.exact_result()
                    artifacts = result["proof_artifacts"]
                    del artifacts["interval_arithmetic_kind"]
                    if explicit:
                        artifacts["interval_arithmetic_kind"] = "finite-precision"
                    if value is not None:
                        artifacts["interval_precision_bits"] = value
                    self.rejected(result, "interval_precision_missing_or_invalid")

    def test_unknown_or_nonstrict_arithmetic_kind_fails_closed(self):
        for kind in (None, True, False, 1, 1.0, float("nan"), [], {},
                     "", "exact", "rational", "exact_rational",
                     "EXACT-RATIONAL", " exact-rational ", "binary64"):
            with self.subTest(kind=kind):
                result = self.exact_result()
                result["proof_artifacts"]["interval_arithmetic_kind"] = kind
                self.rejected(result, "interval_arithmetic_kind_invalid")

    def test_exact_rational_still_requires_valid_certificate_digest(self):
        for digest in (None, "", "a" * 63, "A" * 64, 1.0, True, [], {}):
            with self.subTest(digest=digest):
                result = self.exact_result()
                if digest is None:
                    del result["proof_artifacts"]["interval_certificate_sha256"]
                else:
                    result["proof_artifacts"]["interval_certificate_sha256"] = digest
                self.rejected(result, "interval_certificate_missing_or_invalid")

    def test_exact_rational_still_requires_nonempty_all_passing_tests(self):
        for tests, error in (
            ([], "proof_tests_missing"),
            ([{"name": "domain-replay", "status": "fail"}], "proof_test_not_passed:tests[0]"),
            ([{"name": "domain-replay", "status": "skip"}], "proof_test_not_passed:tests[0]"),
        ):
            with self.subTest(tests=tests):
                result = self.exact_result()
                result["tests"] = tests
                self.rejected(result, error)

    def test_exact_rational_cannot_bypass_execution_or_task_identity(self):
        for field, value, error in (
            ("exit_code", 1, "execution_failed:exit_code"),
            ("exit_code", False, "invalid:exit_code"),
            ("task_id", "other-task", "task_id_mismatch"),
            ("kernel_sha256", SHA_A, "kernel_digest_mismatch"),
            ("input_sha256", [SHA_A], "input_digest_mismatch"),
        ):
            with self.subTest(field=field):
                result = self.exact_result()
                result[field] = value
                self.rejected(result, error)
        task = deepcopy(TASK)
        task["transport"]["transfer_cost_path_verified"] = False
        self.rejected(self.exact_result(), "invalid_task:transport_cost_path_not_verified", task)

    def test_arithmetic_kind_does_not_promote_exploratory_or_numerical_results(self):
        for status, classification in (("exploratory", "exploratory"),
                                       ("numerical", "numerical-only")):
            for artifacts in ({}, {"interval_arithmetic_kind": "exact-rational"},
                              {"interval_arithmetic_kind": [], "interval_precision_bits": 1.5}):
                with self.subTest(status=status, artifacts=artifacts):
                    result = deepcopy(RESULT)
                    result["proof_status"] = status
                    result["proof_artifacts"] = artifacts
                    result["tests"] = [{"name": "exploratory-control", "status": "fail"}]
                    errors = validate_result_manifest(result, TASK)
                    self.assertEqual(errors, [])
                    self.assertEqual(classify_claim(result, errors), classification)

    def test_exact_arithmetic_does_not_supply_lean_or_independent_proof_evidence(self):
        for status, error in (("lean-kernel-checked", "lean_version_missing"),
                              ("independently-proved", "independent_review_not_recorded")):
            with self.subTest(status=status):
                result = self.exact_result()
                result["proof_status"] = status
                self.rejected(result, error)


if __name__ == "__main__":
    unittest.main(verbosity=2)
