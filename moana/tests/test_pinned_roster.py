import copy
import json
import tempfile
import unittest
from pathlib import Path

from moana.fleet.pinned_roster import evaluate_manifest, load_manifest, validate_manifest


EXAMPLE = Path(__file__).parents[1] / "fleet" / "pinned_roster.example.json"


class PinnedRosterTests(unittest.TestCase):
    def setUp(self):
        self.manifest = load_manifest(EXAMPLE)

    def test_example_is_valid_but_never_authorizes_dispatch(self):
        report = evaluate_manifest(self.manifest)
        self.assertTrue(report["valid"], report["errors"])
        self.assertFalse(report["dispatch_permitted"])
        self.assertFalse(report["subagent_dispatch_permitted"])
        self.assertEqual([], report["admitted_workers"])
        self.assertEqual(["x24-01"], report["conditional_compute_candidates"])
        self.assertEqual(["x24-02"], report["observer_only_slots"])
        self.assertEqual(["x24-i8g"], report["repository_observation_slots"])
        self.assertEqual(["x24-original"], report["control_plane_witness_slots"])
        self.assertEqual(["lanai2"], report["auxiliary_compute_candidates"])

    def test_exact_pinned_role_and_capability_map(self):
        expected = {
            "x24-01": ("conditional_compute", {"observe", "conditional_compute_candidate"}),
            "x24-02": ("observer_only", {"observe"}),
            "x24-i8g": ("repository_observation", {"repository_read"}),
            "x24-original": ("control_plane_witness", {"control_plane_witness"}),
        }
        for worker in self.manifest["workers"]:
            role, capabilities = expected[worker["logical_id"]]
            self.assertEqual(role, worker["role"])
            self.assertEqual(capabilities, set(worker["capabilities"]))

    def test_role_swap_is_rejected(self):
        candidate = copy.deepcopy(self.manifest)
        candidate["workers"][1]["role"] = "conditional_compute"
        candidate["workers"][1]["capabilities"] = ["observe", "conditional_compute_candidate"]
        errors = validate_manifest(candidate)
        self.assertIn("x24-02_role_mismatch", errors)
        self.assertIn("x24-02_capabilities_mismatch", errors)

    def test_only_x24_01_has_conditional_compute_candidate_role(self):
        report = evaluate_manifest(self.manifest)
        self.assertEqual(["x24-01"], report["conditional_compute_candidates"])
        self.assertNotIn("x24-02", report["conditional_compute_candidates"])
        self.assertNotIn("x24-i8g", report["conditional_compute_candidates"])
        self.assertNotIn("x24-original", report["conditional_compute_candidates"])

    def test_role_label_never_enables_compute(self):
        for worker in self.manifest["workers"]:
            candidate = copy.deepcopy(self.manifest)
            target = next(w for w in candidate["workers"] if w["logical_id"] == worker["logical_id"])
            target["compute_jobs_enabled"] = True
            self.assertIn(
                f'{worker["logical_id"]}_role_does_not_grant_compute_admission',
                validate_manifest(candidate),
            )

    def test_lanai2_cannot_be_inserted_as_a_pinned_x24_slot(self):
        candidate = copy.deepcopy(self.manifest)
        candidate["workers"][0] = {
            "logical_id": "lanai2",
            "role": "auxiliary_coordinator_compute",
            "capabilities": ["auxiliary_compute_candidate"],
            "compute_jobs_enabled": False,
        }
        errors = validate_manifest(candidate)
        self.assertIn("lanai2_must_not_occupy_pinned_x24_slot", errors)
        self.assertIn("worker_roster_must_match_exact_pinned_x24_ids", errors)

    def test_lanai2_auxiliary_must_not_claim_an_x24_slot(self):
        candidate = copy.deepcopy(self.manifest)
        candidate["auxiliary"][0]["pinned_x24_slot"] = True
        self.assertIn("lanai2_must_not_be_pinned_x24_slot", validate_manifest(candidate))

    def test_lanai2_compute_still_requires_separate_admission(self):
        candidate = copy.deepcopy(self.manifest)
        candidate["auxiliary"][0]["compute_jobs_enabled"] = True
        self.assertIn("lanai2_requires_separate_admission", validate_manifest(candidate))

    def test_hub_is_control_plane_only(self):
        candidate = copy.deepcopy(self.manifest)
        candidate["hub"]["compute_jobs_enabled"] = True
        self.assertIn("hub_compute_must_remain_disabled", validate_manifest(candidate))

    def test_dispatch_and_subagent_dispatch_are_fail_closed(self):
        for key, error in (
            ("dispatch_enabled", "dispatch_must_remain_disabled"),
            ("subagent_dispatch_enabled", "subagent_dispatch_must_remain_disabled"),
        ):
            candidate = copy.deepcopy(self.manifest)
            candidate[key] = True
            self.assertIn(error, validate_manifest(candidate))
            report = evaluate_manifest(candidate)
            self.assertFalse(report["dispatch_permitted"])
            self.assertEqual([], report["admitted_workers"])

    def test_missing_or_extra_worker_is_rejected(self):
        candidate = copy.deepcopy(self.manifest)
        candidate["workers"].pop()
        self.assertIn("worker_roster_must_match_exact_pinned_x24_ids", validate_manifest(candidate))
        candidate = copy.deepcopy(self.manifest)
        candidate["workers"][0]["logical_id"] = "x24-04"
        self.assertIn("worker_id_not_in_pinned_roster", validate_manifest(candidate))
        self.assertIn("worker_roster_must_match_exact_pinned_x24_ids", validate_manifest(candidate))

    def test_duplicate_worker_identity_is_rejected(self):
        candidate = copy.deepcopy(self.manifest)
        candidate["workers"][1]["logical_id"] = candidate["workers"][0]["logical_id"]
        self.assertIn("worker_id_duplicate", validate_manifest(candidate))

    def test_untrusted_device_identity_fields_are_not_part_of_role_manifest(self):
        candidate = copy.deepcopy(self.manifest)
        candidate["workers"][0]["device_id"] = "guessed-device-id"
        self.assertIn("worker_record_invalid", validate_manifest(candidate))

    def test_duplicate_json_keys_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "duplicate.json"
            path.write_text('{"schema_version":1,"schema_version":1}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate_json_key"):
                load_manifest(path)

    def test_boolean_schema_version_is_rejected(self):
        candidate = copy.deepcopy(self.manifest)
        candidate["schema_version"] = True
        self.assertIn("schema_version_must_be_integer_1", validate_manifest(candidate))


if __name__ == "__main__":
    unittest.main()
