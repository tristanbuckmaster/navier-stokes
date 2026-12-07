"""Exact checks of the real D19/screw finite model and its evidence boundary."""
from fractions import Fraction as F
import unittest

import check_d19_real_screw_model as real


class RealScrewModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.unit = {mode[0]: F(1) for mode in real.BASE_MODES}
        cls.couplings = real.model.derive_couplings()

    def test_exact_real_model_and_all_phase_cancellation(self):
        report = real.run_model()
        unit = report["cases"]["unit_amplitudes"]
        self.assertEqual(unit["mean_positive_m_complex_coefficient"],
                         {"real": "0", "imag": "-6890467/220"})
        self.assertEqual(unit["mean_real_sine_coefficient"], "6890467/110")
        self.assertEqual((unit["mode_count"], unit["pair_count"]), (24, 16))
        self.assertTrue(unit["finite_pair_coverage_verified"])
        cancellation = report["cases"]["exact_cancellation"]
        self.assertTrue(all(F(value) > 0 for value in cancellation["amplitudes"].values()))
        self.assertTrue(all(value == {"real": "0", "imag": "0"} for value in
                            cancellation["positive_m_phase_coefficients"].values()))
        self.assertTrue(report["real_valued_fields_verified"])
        self.assertTrue(report["D19_and_screw_symmetry_verified"])
        self.assertTrue(report["phase_is_independent_of_radius"])
        for flag in ("actual_profile_coefficients_used", "finite_energy_initial_data",
                     "navier_stokes_solution_verified", "blowup_claim"):
            self.assertFalse(report[flag])

    def test_full_cartesian_basis_symmetry(self):
        self.assertEqual(real.verify_basis_symmetry(), 6)

    def test_reality_alone_does_not_imply_half_turn_symmetry(self):
        inventory = real.mode_inventory(self.unit)
        for row in inventory["modes"]:
            if row["family"] == "P" and row["ell"] == 20:
                row["amplitude"] = {"real": "1/2", "imag": "0"}
        with self.assertRaisesRegex(ValueError, "half-turn"):
            real.verify_mode_symmetry(inventory)

    def test_missing_or_wrong_conjugate_is_rejected(self):
        inventory = real.mode_inventory(self.unit)
        inventory["modes"][0]["amplitude"] = {"real": "1/3", "imag": "0"}
        with self.assertRaisesRegex(ValueError, "reality"):
            real.verify_mode_symmetry(inventory)
        inventory = real.mode_inventory(self.unit)
        inventory["modes"].pop()
        with self.assertRaisesRegex(ValueError, "24 typed"):
            real.verify_mode_symmetry(inventory)

    def test_unknown_family_or_basis_is_rejected(self):
        for field, replacement in (("family", "unknown"), ("ell", 22)):
            inventory = real.mode_inventory(self.unit)
            inventory["modes"][0][field] = replacement
            with self.assertRaisesRegex(ValueError, "24 typed"):
                real.verify_mode_symmetry(inventory)
        inventory = real.mode_inventory(self.unit)
        inventory["basis_convention"] = "different-convention"
        with self.assertRaisesRegex(ValueError, "24 typed"):
            real.verify_mode_symmetry(inventory)

    def test_all_zero_coupling_rows_still_required(self):
        inventory, certificate, binding = real.build_inputs(self.couplings, self.unit)
        zero = next(row for row in certificate["pair_contributions"]
                    if row["coupling"] == {"real": "0", "imag": "0"})
        certificate["pair_contributions"].remove(zero)
        binding["pairs"] = [link for link in binding["pairs"]
                            if link["pair_id"] != zero["pair_id"]]
        binding["certificate_sha256"] = real.coverage.canonical_sha256(certificate)
        result = real.coverage.verify_inventory_binding(inventory, certificate, binding)
        self.assertEqual(result["expected_pair_count"], 16)
        self.assertFalse(result["finite_pair_coverage_verified"])

    def test_independent_coefficient_formula_for_nonunit_rational_amplitudes(self):
        values = [F(2, 3), F(-7, 5), F(4, 9), F(6, 7), F(-8, 11), F(5, 13)]
        amplitudes = dict(zip((m[0] for m in real.BASE_MODES), values))
        p, t, p20, t20, p21, t21 = values
        q = F(6403, 210) * p * p20 - 60040 * t * t20
        q += -20828 * p * t21 + F(4203484, 231) * t * p21
        direct = real.direct_phase_projection(amplitudes)
        self.assertEqual(direct[0], (F(0), q / 2))
        self.assertEqual(direct[-2], (F(0), q / 4))
        self.assertEqual(direct[2], direct[-2])
        inventory, certificate, binding = real.build_inputs(self.couplings, amplitudes)
        self.assertTrue(real.coverage.verify_inventory_binding(
            inventory, certificate, binding)["finite_pair_coverage_verified"])
        self.assertEqual(real.model.pack_module().verify_certificate(certificate)[
            "source_sum_exact"], {"real": "0", "imag": str(q / 2)})

    def test_ambiguous_amplitudes_are_rejected(self):
        for value in (True, 0.5, "1/2"):
            amplitudes = dict(self.unit, P19=value)
            with self.assertRaises(ValueError):
                real.mode_inventory(amplitudes)
        amplitudes = dict(self.unit)
        amplitudes.pop("P19")
        with self.assertRaises(ValueError):
            real.mode_inventory(amplitudes)


if __name__ == "__main__":
    unittest.main(verbosity=2)

