#!/usr/bin/env python3
"""Exact end-to-end regressions for a complete typed finite model."""
from fractions import Fraction as F
import unittest

import check_d19_complete_typed_model as model
import check_d19_finite_inventory as coverage


class CompleteTypedModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.couplings = model.derive_couplings()

    def test_two_derivative_routes_give_all_eight_exact_couplings(self):
        expected = {
            ("P19", "P20"): (F(6403, 210), F(0)),
            ("P19", "T20"): (F(0), F(0)),
            ("P19", "P21"): (F(0), F(0)),
            ("P19", "T21"): (F(0), F(-20828)),
            ("T19", "P20"): (F(0), F(0)),
            ("T19", "T20"): (F(-60040), F(0)),
            ("T19", "P21"): (F(0), F(4203484, 231)),
            ("T19", "T21"): (F(0), F(0)),
        }
        self.assertEqual(self.couplings, expected)

    def test_complete_unit_model_and_nonzero_amplitude_cancellation(self):
        report = model.run_model()
        unit = report["cases"]["unit_amplitudes"]
        cancel = report["cases"]["exact_cancellation"]
        self.assertEqual(unit["sum"], {"real": "-12601997/210", "imag": "-607784/231"})
        self.assertEqual(unit["modulus_squared"], "19252989874014689/5336100")
        self.assertEqual(cancel["sum"], {"real": "0", "imag": "0"})
        self.assertTrue(all(F(x) > 0 for x in cancel["amplitudes"].values()))
        for case in (unit, cancel):
            self.assertEqual(case["pair_count"], 8)
            self.assertTrue(case["finite_pair_coverage_verified"])
        self.assertFalse(report["actual_profile_coefficients_used"])
        self.assertFalse(report["real_finite_energy_initial_data"])
        self.assertFalse(report["blowup_claim"])

    def test_omitting_even_a_zero_coupling_fails_full_inventory_coverage(self):
        unit = {m[0]: F(1) for m in model.MODES}
        inventory, certificate, binding = model.build_inputs(self.couplings, unit)
        row_id = "P19.T20"
        certificate["pair_contributions"] = [
            row for row in certificate["pair_contributions"] if row["pair_id"] != row_id]
        binding["pairs"] = [pair for pair in binding["pairs"] if pair["pair_id"] != row_id]
        binding["certificate_sha256"] = coverage.canonical_sha256(certificate)
        result = coverage.verify_inventory_binding(inventory, certificate, binding)
        self.assertFalse(result["finite_pair_coverage_verified"])
        self.assertEqual(result["missing_pairs"], [["P19", "T20"]])

    def test_six_modes_remain_distinct_despite_shared_numeric_labels(self):
        unit = {m[0]: F(1) for m in model.MODES}
        inventory, certificate, binding = model.build_inputs(self.couplings, unit)
        typed = coverage.parse_inventory(inventory)
        self.assertEqual(len(typed), 6)
        numeric = {(m["radial_order"], m["ell"], m["m"], m["n"])
                   for m in typed.values()}
        self.assertEqual(len(numeric), 3)
        self.assertEqual(len(coverage.expected_pairs(typed)), 8)


if __name__ == "__main__":
    unittest.main(verbosity=2)
