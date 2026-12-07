import importlib.util
import json
import unittest
from fractions import Fraction
from pathlib import Path

PACK = Path(__file__).parents[1] / "packs" / "navier_stokes" / "c2_pressure_tail"
SPEC = importlib.util.spec_from_file_location("c2_pressure_tail_verify", PACK / "verify.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class C2PressureTailPackTests(unittest.TestCase):
    def test_example_exact_constant_and_exponent(self):
        result = MODULE.verify_certificate(MODULE.example_certificate())
        self.assertEqual(result["C1_exact"], "339")
        self.assertEqual(result["coefficient_upper_rational"], "7119/4")
        self.assertEqual(result["decay_exponent"], "5")
        self.assertEqual(result["status"], "example-only-bound-computed")
        self.assertFalse(result["blowup_claim"])
        self.assertFalse(result["profile_hypotheses_verified"])

    def test_rational_factor_is_strict_upper_bound_for_three_sqrt_three(self):
        self.assertLess(Fraction(27), Fraction(441, 16))
        self.assertEqual(MODULE.RATIONAL_COEFFICIENT_UPPER, Fraction(21, 4))

    def test_zero_seminorms_give_zero_constant(self):
        bounds = {f"{prefix}{i}": Fraction(0) for prefix in ("K", "M") for i in range(3)}
        self.assertEqual(MODULE.source_constant(bounds), 0)

    def test_nonexample_requires_auditable_method(self):
        cert = MODULE.example_certificate()
        cert["example_only"] = False
        cert["evidence"]["bound_method"] = "exact-analytic"
        result = MODULE.verify_certificate(cert)
        self.assertEqual(result["status"], "conditional-bound-computed")
        self.assertFalse(result["input_seminorm_bounds_independently_validated"])

    def test_rejects_radius_below_one(self):
        cert = MODULE.example_certificate()
        cert["radius_lower"] = "1/2"
        with self.assertRaisesRegex(ValueError, "at least 1"):
            MODULE.verify_certificate(cert)

    def test_rejects_zero_delta(self):
        cert = MODULE.example_certificate()
        cert["delta"] = "0"
        with self.assertRaisesRegex(ValueError, "positive"):
            MODULE.verify_certificate(cert)

    def test_rejects_noncanonical_rational(self):
        cert = MODULE.example_certificate()
        cert["seminorm_bounds"]["K0"] = "2/4"
        with self.assertRaisesRegex(ValueError, "reduced canonical"):
            MODULE.verify_certificate(cert)

    def test_rejects_negative_seminorm(self):
        cert = MODULE.example_certificate()
        cert["seminorm_bounds"]["M2"] = "-1"
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            MODULE.verify_certificate(cert)

    def test_rejects_unknown_fields(self):
        cert = MODULE.example_certificate()
        cert["unverified_claim"] = True
        with self.assertRaisesRegex(ValueError, "exactly"):
            MODULE.verify_certificate(cert)

    def test_rejects_bad_hash(self):
        cert = MODULE.example_certificate()
        cert["evidence"]["profile_sha256"] = "not-a-hash"
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            MODULE.verify_certificate(cert)

    def test_rejects_boolean_precision(self):
        cert = MODULE.example_certificate()
        cert["evidence"]["precision_bits"] = True
        with self.assertRaisesRegex(ValueError, "positive integer"):
            MODULE.verify_certificate(cert)

    def test_deterministic_serialized_result(self):
        cert = MODULE.example_certificate()
        a = json.dumps(MODULE.verify_certificate(cert), sort_keys=True)
        b = json.dumps(MODULE.verify_certificate(cert), sort_keys=True)
        self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main()
