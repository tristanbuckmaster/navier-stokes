import unittest
from datetime import datetime, timezone

from moana_stability import plan_dispatch_with_stable_resource_window
from test_moana_admission import HASH_A, HASH_B, four_workers, make_policy


NOW = datetime(2026, 12, 7, 2, 40, 10, tzinfo=timezone.utc)


def sample_pair():
    first = four_workers(telemetry_snapshot_sha256=HASH_A, telemetry_age_seconds=10)
    second = four_workers(telemetry_snapshot_sha256=HASH_B, telemetry_age_seconds=2)
    return first, second


class StableResourceWindowTests(unittest.TestCase):
    def plan(self, first=None, second=None, **kwargs):
        if first is None or second is None:
            first, second = sample_pair()
        return plan_dispatch_with_stable_resource_window(
            first, second, [{"task_id": "task-1", "cpu_slots": 1}], make_policy(),
            "2026-12-07T02:40:00Z", "2026-12-07T02:40:08Z", now=NOW, **kwargs,
        )

    def test_two_fresh_independent_samples_allow_pure_plan(self):
        result = self.plan()
        self.assertTrue(result["dispatch_allowed"])
        self.assertTrue(result["stability_window"]["passed"])
        self.assertTrue(result["stability_window"]["dispatch_is_planned_only"])

    def test_identity_drift_between_samples_rejects_all_workers(self):
        first, second = sample_pair()
        second[0]["vpc_id"] = "vpc-other"
        result = self.plan(first, second)
        self.assertFalse(result["dispatch_allowed"])
        self.assertIn("x24-01:stability_identity_changed:vpc_id", result["stability_window"]["reason_codes"])

    def test_unhealthy_first_sample_blocks_even_if_second_is_healthy(self):
        first, second = sample_pair()
        first[2]["io_psi_some_avg10_pct"] = 8
        result = self.plan(first, second)
        self.assertFalse(result["dispatch_allowed"])
        self.assertTrue(any("x24-03:first:limit_exceeded:io_psi_some_avg10_pct" == x for x in result["stability_window"]["reason_codes"]))

    def test_duplicate_snapshot_hash_rejects_replay(self):
        first, second = sample_pair()
        second[1]["telemetry_snapshot_sha256"] = HASH_A
        result = self.plan(first, second)
        self.assertFalse(result["dispatch_allowed"])
        self.assertIn("x24-02:telemetry_snapshot_not_independent", result["stability_window"]["reason_codes"])

    def test_malformed_second_snapshot_digest_blocks_whole_window(self):
        first, second = sample_pair()
        second[0]["telemetry_snapshot_sha256"] = "g" * 64
        result = self.plan(first, second)
        self.assertFalse(result["dispatch_allowed"])
        self.assertIn(
            "x24-01:second:missing_or_invalid_evidence_hash:telemetry_snapshot_sha256",
            result["stability_window"]["reason_codes"],
        )

    def test_future_second_snapshot_blocks_whole_window(self):
        result = plan_dispatch_with_stable_resource_window(
            *sample_pair(), [{"task_id": "task-1", "cpu_slots": 1}], make_policy(),
            "2026-12-07T02:40:00Z", "2026-12-07T02:40:13Z", now=NOW,
        )
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "stability_sample_from_future")

    def test_missing_worker_blocks_whole_window(self):
        first, second = sample_pair()
        second.pop()
        result = self.plan(first, second)
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "stability_worker_roster_mismatch")

    def test_too_short_or_too_long_interval_rejects(self):
        result = plan_dispatch_with_stable_resource_window(
            *sample_pair(), [{"task_id": "task-1", "cpu_slots": 1}], make_policy(),
            "2026-12-07T02:40:00Z", "2026-12-07T02:40:02Z", now=NOW,
        )
        self.assertEqual(result["reason"], "stability_sample_interval_out_of_range")

    def test_stale_first_sample_rejects(self):
        result = plan_dispatch_with_stable_resource_window(
            *sample_pair(), [{"task_id": "task-1", "cpu_slots": 1}], make_policy(),
            "2026-12-07T02:39:54Z", "2026-12-07T02:40:08Z", now=NOW,
        )
        self.assertEqual(result["reason"], "stability_sample_stale")

    def test_timezone_naive_sample_rejects(self):
        result = plan_dispatch_with_stable_resource_window(
            *sample_pair(), [{"task_id": "task-1", "cpu_slots": 1}], make_policy(),
            "2026-12-07T02:40:00", "2026-12-07T02:40:08Z", now=NOW,
        )
        self.assertEqual(result["reason"], "first_sample_time_timezone_missing")

    def test_nonfinite_age_and_interval_policies_fail_closed(self):
        first, second = sample_pair()
        args = (first, second, [{"task_id": "task-1", "cpu_slots": 1}])
        result = plan_dispatch_with_stable_resource_window(
            *args, make_policy(max_telemetry_age_seconds=float("nan")),
            "2026-12-07T02:40:00Z", "2026-12-07T02:40:08Z", now=NOW,
        )
        self.assertEqual(result["reason"], "stability_telemetry_age_policy_invalid")
        result = plan_dispatch_with_stable_resource_window(
            *args, make_policy(), "2026-12-07T02:40:00Z", "2026-12-07T02:40:08Z",
            now=NOW, max_interval_seconds=float("inf"),
        )
        self.assertEqual(result["reason"], "stability_interval_policy_invalid")
        result = plan_dispatch_with_stable_resource_window(
            *args, make_policy(), "2026-12-07T02:40:00Z", "2026-12-07T02:40:08Z",
            now=NOW, min_interval_seconds=True,
        )
        self.assertEqual(result["reason"], "stability_interval_policy_invalid")


if __name__ == "__main__":
    unittest.main()
