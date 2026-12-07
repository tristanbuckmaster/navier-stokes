#!/usr/bin/env python3
"""Adversarial finite-inventory coverage regressions; no PDE evidence implied."""
import copy
from itertools import combinations_with_replacement
import json
import importlib.util
from pathlib import Path
import tempfile
import unittest

import check_d19_finite_inventory as coverage


def q(real="1", imag="0"):
    return {"real": real, "imag": imag}


def mode(name, radial, ell, m, n, family="toroidal", amplitude=None):
    return {"mode_id": name, "family": family, "radial_order": radial,
            "ell": ell, "m": m, "n": n, "amplitude": amplitude or q()}


def fixture(extra=False):
    modes = [mode("a", 9, 19, 19, 1),
             mode("b", 10, 20, 19, -1, family="poloidal")]
    if extra:
        modes += [mode("c", 9, 2, 0, 0, family="poloidal"),
                  mode("d", 10, 38, 38, 0)]
    inventory = {"schema_version": coverage.INVENTORY_SCHEMA,
                 "target": dict(coverage.TARGET),
                 "basis_convention": "synthetic-v1", "modes": modes}
    certificate = {"schema_version": "moana.kernel.certificate.v1",
                   "certificate_id": "ns.dss.d19-order19-pressure-resonance.v1",
                   "domain_id": "pde.navier-stokes", "target": dict(coverage.TARGET),
                   "pair_contributions": [], "complete_mode_set": True}
    binding = {"schema_version": coverage.BINDING_SCHEMA,
               "inventory_sha256": "", "certificate_sha256": "", "pairs": []}
    add_pair(inventory, certificate, binding, "a", "b", "plus", q("1"))
    return inventory, certificate, binding


def add_pair(inventory, certificate, binding, left, right, name, coupling=None):
    modes = {m["mode_id"]: m for m in inventory["modes"]}
    a, b = modes[left], modes[right]
    certificate["pair_contributions"].append({
        "pair_id": name, "a": a["radial_order"], "b": b["radial_order"],
        "mode_a": {k: a[k] for k in ("ell", "m", "n")},
        "mode_b": {k: b[k] for k in ("ell", "m", "n")},
        "amplitude_a": copy.deepcopy(a["amplitude"]),
        "amplitude_b": copy.deepcopy(b["amplitude"]),
        "coupling": coupling or q(),
    })
    binding["pairs"].append({"pair_id": name, "mode_a_id": left, "mode_b_id": right})
    rebind(inventory, certificate, binding)


def rebind(inventory, certificate, binding):
    binding["inventory_sha256"] = coverage.canonical_sha256(inventory)
    binding["certificate_sha256"] = coverage.canonical_sha256(certificate)


class FiniteInventoryTests(unittest.TestCase):
    def test_complete_fixture_keeps_analytic_claims_false(self):
        result = coverage.verify_inventory_binding(*fixture())
        self.assertTrue(result["finite_pair_coverage_verified"])
        self.assertEqual(result["expected_pair_count"], 1)
        for key in ("basis_family_semantics_verified",
                    "profile_inventory_completeness_verified",
                    "coupling_integrals_verified", "tail_error_bound_verified",
                    "aggregate_arithmetic_replayed", "blowup_claim"):
            self.assertFalse(result[key])

    def test_missing_cancelling_pair_detected_despite_complete_claim(self):
        inventory, certificate, binding = fixture(extra=True)
        result = coverage.verify_inventory_binding(inventory, certificate, binding)
        self.assertFalse(result["finite_pair_coverage_verified"])
        self.assertEqual(result["missing_pairs"], [["c", "d"]])
        self.assertTrue(certificate["complete_mode_set"])
        # The supplied partial sum +1 becomes zero on including the missing -1.
        add_pair(inventory, certificate, binding, "c", "d", "minus", q("-1"))
        result = coverage.verify_inventory_binding(inventory, certificate, binding)
        self.assertTrue(result["finite_pair_coverage_verified"])
        self.assertEqual(sum(int(r["coupling"]["real"])
                             for r in certificate["pair_contributions"]), 0)

    def test_family_identity_is_not_collapsed_into_ell_m_n(self):
        inventory, certificate, binding = fixture()
        other = copy.deepcopy(inventory["modes"][0])
        other.update(mode_id="a_poloidal", family="poloidal")
        inventory["modes"].append(other)
        rebind(inventory, certificate, binding)
        result = coverage.verify_inventory_binding(inventory, certificate, binding)
        self.assertEqual(result["missing_pairs"], [["a_poloidal", "b"]])
        add_pair(inventory, certificate, binding, "a_poloidal", "b", "other-family")
        self.assertTrue(coverage.verify_inventory_binding(
            inventory, certificate, binding)["finite_pair_coverage_verified"])

    def test_duplicate_typed_mode_alias_rejected(self):
        inventory, certificate, binding = fixture()
        alias = copy.deepcopy(inventory["modes"][0])
        alias["mode_id"] = "alias"
        inventory["modes"].append(alias)
        rebind(inventory, certificate, binding)
        with self.assertRaisesRegex(ValueError, "duplicate typed mode"):
            coverage.verify_inventory_binding(inventory, certificate, binding)

    def test_reversed_duplicate_pair_rejected(self):
        inventory, certificate, binding = fixture()
        add_pair(inventory, certificate, binding, "b", "a", "reverse")
        with self.assertRaisesRegex(ValueError, "duplicate unordered"):
            coverage.verify_inventory_binding(inventory, certificate, binding)

    def test_single_reversed_pair_is_valid(self):
        inventory, certificate, binding = fixture()
        certificate["pair_contributions"].clear()
        binding["pairs"].clear()
        add_pair(inventory, certificate, binding, "b", "a", "reverse")
        self.assertTrue(coverage.verify_inventory_binding(
            inventory, certificate, binding)["finite_pair_coverage_verified"])

    def test_unexpected_pair_is_not_coverage(self):
        inventory, certificate, binding = fixture()
        add_pair(inventory, certificate, binding, "a", "a", "wrong-channel")
        result = coverage.verify_inventory_binding(inventory, certificate, binding)
        self.assertFalse(result["finite_pair_coverage_verified"])
        self.assertEqual(result["unexpected_pairs"], [["a", "a"]])

    def test_row_amplitude_radial_and_label_drift_rejected(self):
        for field, value, error in (("amplitude_a", q("2"), "amplitude"),
                                     ("a", 8, "radial"),
                                     ("mode_a", {"ell": 20, "m": 19, "n": 1}, "labels")):
            with self.subTest(field=field):
                inventory, certificate, binding = fixture()
                certificate["pair_contributions"][0][field] = value
                rebind(inventory, certificate, binding)
                with self.assertRaisesRegex(ValueError, error):
                    coverage.verify_inventory_binding(inventory, certificate, binding)

    def test_digest_replay_and_stale_inventory_rejected(self):
        for which in ("inventory", "certificate"):
            with self.subTest(which=which):
                inventory, certificate, binding = fixture()
                if which == "inventory":
                    inventory["basis_convention"] = "changed"
                else:
                    certificate["complete_mode_set"] = False
                with self.assertRaisesRegex(ValueError, "does not bind"):
                    coverage.verify_inventory_binding(inventory, certificate, binding)

    def test_boolean_or_float_integer_alias_rejected(self):
        for value in (True, 9.0):
            inventory, certificate, binding = fixture()
            inventory["modes"][0]["radial_order"] = value
            rebind(inventory, certificate, binding)
            with self.assertRaisesRegex(ValueError, "integer"):
                coverage.verify_inventory_binding(inventory, certificate, binding)
        for value in (False, 0.0):
            inventory, certificate, binding = fixture()
            certificate["target"]["n"] = value
            rebind(inventory, certificate, binding)
            with self.assertRaisesRegex(ValueError, "integer"):
                coverage.verify_inventory_binding(inventory, certificate, binding)

    def test_all_rows_require_binding_and_binding_requires_row(self):
        inventory, certificate, binding = fixture()
        binding["pairs"].clear()
        with self.assertRaisesRegex(ValueError, "every aggregate row"):
            coverage.verify_inventory_binding(inventory, certificate, binding)
        inventory, certificate, binding = fixture()
        binding["pairs"][0]["pair_id"] = "unknown"
        with self.assertRaisesRegex(ValueError, "unbound aggregate"):
            coverage.verify_inventory_binding(inventory, certificate, binding)

    def test_noncanonical_rationals_and_wrong_screw_mode_rejected(self):
        for rational in ("2/2", "-0", "0.5", "1/0"):
            inventory, certificate, binding = fixture()
            inventory["modes"][0]["amplitude"] = q(rational)
            rebind(inventory, certificate, binding)
            with self.assertRaises(ValueError):
                coverage.verify_inventory_binding(inventory, certificate, binding)
        inventory, certificate, binding = fixture()
        inventory["modes"][0]["n"] = 0
        rebind(inventory, certificate, binding)
        with self.assertRaisesRegex(ValueError, "screw"):
            coverage.verify_inventory_binding(inventory, certificate, binding)

    def test_complement_index_matches_exhaustive_independent_enumeration(self):
        modes = []
        for radial in (0, 1, 9, 10, 18, 19):
            for m in (0, 19, 38):
                for n in (-2, -1, 0, 1, 2):
                    if (n - m // 19) % 2:
                        continue
                    for family in ("toroidal", "poloidal"):
                        modes.append(mode("i" + str(len(modes)), radial, abs(m), m, n,
                                          family=family))
        by_id = {m["mode_id"]: m for m in modes}
        exhaustive = set()
        for a, b in combinations_with_replacement(sorted(by_id), 2):
            x, y = by_id[a], by_id[b]
            if (x["radial_order"] + y["radial_order"] == 19
                    and x["m"] + y["m"] == 38 and x["n"] + y["n"] == 0):
                exhaustive.add((a, b))
        self.assertGreater(len(exhaustive), 0)
        self.assertEqual(coverage.expected_pairs(by_id), exhaustive)

    def test_existing_pack_example_has_a_compatible_finite_binding(self):
        source = (Path(__file__).resolve().parents[1] / "moana-kernel" / "packs"
                  / "navier_stokes" / "d19_order19_resonance" / "verify.py")
        spec = importlib.util.spec_from_file_location("d19_pack_under_test", source)
        pack = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(pack)
        certificate = pack.example_certificate()
        inventory, _, binding = fixture()
        binding["pairs"][0]["pair_id"] = certificate["pair_contributions"][0]["pair_id"]
        rebind(inventory, certificate, binding)
        result = coverage.verify_inventory_binding(inventory, certificate, binding)
        self.assertTrue(result["finite_pair_coverage_verified"])
        self.assertEqual(pack.verify_certificate(certificate)["status"],
                         "example-only-computed")
        self.assertFalse(result["blowup_claim"])

    def test_empty_selected_set_is_only_vacuous_finite_coverage(self):
        inventory, certificate, binding = fixture()
        inventory["modes"] = inventory["modes"][:1]
        certificate["pair_contributions"] = []
        binding["pairs"] = []
        rebind(inventory, certificate, binding)
        result = coverage.verify_inventory_binding(inventory, certificate, binding)
        self.assertTrue(result["finite_pair_coverage_verified"])
        self.assertEqual(result["expected_pair_count"], 0)
        self.assertFalse(result["profile_inventory_completeness_verified"])
        self.assertFalse(result["blowup_claim"])

    def test_duplicate_json_keys_and_nonfinite_numbers_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            for content in ('{"a":1,"a":2}', '{"a":NaN}', '{"a":Infinity}'):
                path.write_text(content)
                with self.assertRaises(ValueError):
                    coverage.read_json(path)

    def test_hash_ignores_object_order_but_binds_values(self):
        self.assertEqual(coverage.canonical_sha256({"b": 2, "a": 1}),
                         coverage.canonical_sha256({"a": 1, "b": 2}))
        self.assertNotEqual(coverage.canonical_sha256({"a": 1}),
                            coverage.canonical_sha256({"a": 2}))


if __name__ == "__main__":
    unittest.main()
