import copy
import importlib.util
import unittest
from fractions import Fraction as F
from pathlib import Path

PACK = Path(__file__).parents[1] / "packs" / "navier_stokes" / "d19_order19_resonance"
SPEC = importlib.util.spec_from_file_location("d19_order19_resonance_verify", PACK / "verify.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class D19Order19ResonanceTests(unittest.TestCase):
    def test_synthetic_model_pair_exact_sum_is_not_promoted_to_claim(self):
        result = MODULE.verify_certificate(MODULE.example_certificate())
        self.assertEqual(result["source_sum_exact"], {"real": "6403/210", "imag": "0"})
        self.assertEqual(result["status"], "example-only-computed")
        self.assertTrue(result["example_partial_sum_nonzero"])
        self.assertFalse(result["conditional_nonzero_from_supplied_bounds"])
        self.assertFalse(result["blowup_claim"])

    def test_exact_gaussian_product(self):
        cert = MODULE.example_certificate()
        row = cert["pair_contributions"][0]
        row["coupling"] = {"real": "1", "imag": "1"}
        row["amplitude_a"] = {"real": "2", "imag": "0"}
        row["amplitude_b"] = {"real": "0", "imag": "3"}
        result = MODULE.verify_certificate(cert)
        self.assertEqual(result["source_sum_exact"], {"real": "-6", "imag": "6"})

    def test_conditional_nonzero_requires_declared_complete_modes_and_tail_gap(self):
        cert = MODULE.example_certificate()
        cert["example_only"] = False
        cert["evidence"]["method"] = "exact-rational"
        result = MODULE.verify_certificate(cert)
        self.assertTrue(result["conditional_nonzero_from_supplied_bounds"])
        self.assertFalse(result["mode_set_completeness_independently_validated"])
        self.assertFalse(result["tail_error_bound_independently_validated"])

    def test_partial_mode_list_never_certifies_total_nonzero(self):
        cert = MODULE.example_certificate()
        cert["example_only"] = False
        cert["evidence"]["method"] = "exact-rational"
        cert["complete_mode_set"] = False
        result = MODULE.verify_certificate(cert)
        self.assertFalse(result["conditional_nonzero_from_supplied_bounds"])

    def test_tail_error_larger_than_partial_sum_blocks_nonzero(self):
        cert = MODULE.example_certificate()
        cert["example_only"] = False
        cert["evidence"]["method"] = "exact-rational"
        cert["tail_error_bound"] = "40"
        result = MODULE.verify_certificate(cert)
        self.assertFalse(result["conditional_nonzero_from_supplied_bounds"])
        self.assertLess(F(result["nonzero_margin_squared_exact"]), 0)

    def test_rejects_wrong_radial_order_sum(self):
        cert = MODULE.example_certificate()
        cert["pair_contributions"][0]["a"] = 8
        with self.assertRaisesRegex(ValueError, "sum to 19"):
            MODULE.verify_certificate(cert)

    def test_rejects_wrong_azimuthal_sum(self):
        cert = MODULE.example_certificate()
        cert["pair_contributions"][0]["mode_b"]["m"] = 0
        cert["pair_contributions"][0]["mode_b"]["n"] = -2
        with self.assertRaisesRegex(ValueError, "sum to 38"):
            MODULE.verify_certificate(cert)

    def test_rejects_wrong_log_frequency_sum(self):
        cert = MODULE.example_certificate()
        cert["pair_contributions"][0]["mode_b"]["n"] = 1
        with self.assertRaisesRegex(ValueError, "sum to zero"):
            MODULE.verify_certificate(cert)

    def test_rejects_screw_parity_violation(self):
        cert = MODULE.example_certificate()
        cert["pair_contributions"][0]["mode_a"]["n"] = 0
        with self.assertRaisesRegex(ValueError, "screw rule"):
            MODULE.verify_certificate(cert)

    def test_rejects_duplicate_pair_ids(self):
        cert = MODULE.example_certificate()
        row = copy.deepcopy(cert["pair_contributions"][0])
        cert["pair_contributions"].append(row)
        with self.assertRaisesRegex(ValueError, "unique"):
            MODULE.verify_certificate(cert)

    def test_rejects_noncanonical_rational(self):
        cert = MODULE.example_certificate()
        cert["pair_contributions"][0]["coupling"]["real"] = "12806/420"
        with self.assertRaisesRegex(ValueError, "reduced canonical"):
            MODULE.verify_certificate(cert)

    def test_rejects_malformed_evidence_hash(self):
        cert = MODULE.example_certificate()
        cert["evidence"]["tail_bound_sha256"] = "not-a-hash"
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            MODULE.verify_certificate(cert)

    def test_rejects_unknown_certificate_fields(self):
        cert = MODULE.example_certificate()
        cert["blowup_claim"] = True
        with self.assertRaisesRegex(ValueError, "exactly"):
            MODULE.verify_certificate(cert)


if __name__ == "__main__":
    unittest.main(verbosity=2)
