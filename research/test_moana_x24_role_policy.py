import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from validate_moana_x24_role_policy import preflight, validate_policy

POLICY_PATH = Path(__file__).with_name("moana_x24_role_policy.json")
BASE_POLICY = json.loads(POLICY_PATH.read_text())


def make_queue(workers, resources=None, evidence=None, dispatch_overrides=None, **task_fields):
    dispatch = {
        "max_concurrent_jobs_per_worker": 1,
        "cpu_slots_per_job": 2,
        "max_memory_gib": 4,
        "max_cpu_seconds": 600,
        "max_wall_seconds": 1800,
        "cross_vpc_payloads": "github-metadata-only",
    }
    dispatch.update(dispatch_overrides or {})
    task = {
        "id": "NS-TEST-001",
        "status": "queued",
        "preferred_workers": list(workers),
        "resources": resources or {"cpu_slots": 1, "memory_gib": 2, "cpu_seconds": 300, "wall_seconds": 900},
        "admission_evidence": evidence or {},
    }
    task.update(task_fields)
    return {"dispatch_policy": dispatch, "tasks": [task]}


class MoanaRolePolicyTests(unittest.TestCase):
    def setUp(self):
        self.policy = copy.deepcopy(BASE_POLICY)

    def test_policy_has_exact_pinned_roles(self):
        workers, errors = validate_policy(self.policy)
        self.assertEqual(set(workers), {"x24-01", "x24-02", "x24-i8g", "x24-original"})
        self.assertEqual(errors, [])

    def test_x24_01_requires_all_receipt_references(self):
        task = preflight(make_queue(["x24-01"]), self.policy)["tasks"][0]
        self.assertFalse(task["candidate_for_external_verification"])
        self.assertFalse(task["dispatch_allowed"])
        self.assertTrue(any("missing valid SHA-256" in x for x in task["blockers"]))

    def test_complete_receipt_references_still_do_not_dispatch(self):
        required = self.policy["pinned_roster"][0]["required_evidence"]
        evidence = {name: "sha256:" + "a" * 64 for name in required}
        task = preflight(make_queue(["x24-01"], evidence=evidence), self.policy)["tasks"][0]
        self.assertTrue(task["candidate_for_external_verification"])
        self.assertTrue(task["external_verification_required"])
        self.assertFalse(task["dispatch_allowed"])
        self.assertTrue(any("external signature" in x for x in task["blockers"]))

    def test_observer_and_witness_roles_never_receive_compute(self):
        for worker_id in ("x24-02", "x24-i8g", "x24-original"):
            with self.subTest(worker_id=worker_id):
                task = preflight(make_queue([worker_id]), self.policy)["tasks"][0]
                self.assertFalse(task["candidate_for_external_verification"])
                self.assertFalse(task["dispatch_allowed"])
                self.assertTrue(any("cannot receive compute/build" in x for x in task["blockers"]))
    def test_host_aliases_are_not_logical_worker_ids(self):
        for alias in ("x24-123", "x24-152", "x24-24", "x24-75"):
            with self.subTest(alias=alias):
                task = preflight(make_queue([alias]), self.policy)["tasks"][0]
                self.assertFalse(task["candidate_for_external_verification"])
                self.assertTrue(any("host alias" in x for x in task["blockers"]))

    def test_lanai2_is_not_a_substitute_x24(self):
        task = preflight(make_queue(["lanai2"]), self.policy)["tasks"][0]
        self.assertFalse(task["candidate_for_external_verification"])
        self.assertTrue(any("cannot substitute" in x for x in task["blockers"]))

    def test_mixed_compute_and_observer_candidates_are_rejected(self):
        required = self.policy["pinned_roster"][0]["required_evidence"]
        evidence = {name: "sha256:" + "b" * 64 for name in required}
        task = preflight(make_queue(["x24-01", "x24-02"], evidence=evidence), self.policy)["tasks"][0]
        self.assertFalse(task["candidate_for_external_verification"])
        self.assertTrue(any("cannot receive compute/build" in x for x in task["blockers"]))

    def test_unknown_host_alias_is_not_inferred(self):
        task = preflight(make_queue(["ip-10-74-16-123"]), self.policy)["tasks"][0]
        self.assertFalse(task["candidate_for_external_verification"])
        self.assertTrue(any("unknown logical worker ID" in x for x in task["blockers"]))

    def test_public_or_full_artifact_transport_is_rejected(self):
        report = preflight(
            make_queue(["x24-01"], dispatch_overrides={"cross_vpc_payloads": "full-artifacts"}),
            self.policy,
        )
        self.assertFalse(report["dispatch_allowed"])
        self.assertTrue(any("metadata-only" in x for x in report["global_blockers"]))

    def test_resource_limit_is_enforced(self):
        task = preflight(make_queue(["x24-01"], resources={"cpu_slots": 3}), self.policy)["tasks"][0]
        self.assertTrue(any("cpu_slots" in x for x in task["blockers"]))

    def test_boolean_is_not_accepted_as_a_numeric_resource(self):
        task = preflight(make_queue(["x24-01"], resources={"cpu_slots": True}), self.policy)["tasks"][0]
        self.assertTrue(any("cpu_slots" in x for x in task["blockers"]))
    def test_build_requires_kukulu_and_mauimake_receipts(self):
        task = preflight(make_queue(["x24-01"], requires_build=True), self.policy)["tasks"][0]
        self.assertTrue(any("Kūkülü admission and MauiMake lease" in x for x in task["blockers"]))

    def test_invalid_role_policy_fails_closed(self):
        self.policy["pinned_roster"][1]["compute_mode"] = "conditional"
        report = preflight(make_queue(["x24-01"]), self.policy)
        self.assertFalse(report["dispatch_allowed"])
        self.assertTrue(any("x24-02: compute_mode must be never" in x for x in report["global_blockers"]))

    def test_duplicate_task_ids_are_rejected(self):
        queue = make_queue(["x24-01"])
        queue["tasks"].append(dict(queue["tasks"][0]))
        report = preflight(queue, self.policy)
        self.assertTrue(any("duplicate task id" in x for x in report["tasks"][1]["blockers"]))

    def test_preflight_never_authorizes_dispatch(self):
        required = self.policy["pinned_roster"][0]["required_evidence"]
        evidence = {name: "sha256:" + "c" * 64 for name in required}
        report = preflight(make_queue(["x24-01"], evidence=evidence), self.policy)
        self.assertIs(report["dispatch_allowed"], False)
        self.assertIs(report["tasks"][0]["dispatch_allowed"], False)


if __name__ == "__main__":
    unittest.main(verbosity=2)
