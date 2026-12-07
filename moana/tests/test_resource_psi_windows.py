"""Short PSI stalls must not pass merely because averaged pressure is low."""
import unittest
from pathlib import Path
from unittest.mock import patch

from moana.fleet.resource_pressure import (
    assess_snapshot,
    assess_snapshot_pair,
    gate_preflight_report,
    parse_psi_text,
    sample_local_resources,
)
from moana.tests.test_resource_pressure import _snapshot, _pair_payload


def _pair():
    return _snapshot(1_000_000_000), _snapshot(7_000_000_000)


def _assess(first, second, **kwargs):
    return assess_snapshot_pair(
        first, second, first_age_sec=10.0, second_age_sec=4.0, **kwargs
    )


class PSIReadWindowTests(unittest.TestCase):
    def test_recent_cpu_stall_denies_with_both_averages_healthy(self):
        first, second = _pair()
        second["psi"]["cpu"]["some"]["total"] += 1_200_000  # 20% of six seconds
        self.assertTrue(assess_snapshot(first, age_sec=10)["passed"])
        self.assertTrue(assess_snapshot(second, age_sec=4)["passed"])
        report = _assess(first, second)
        self.assertFalse(report["passed"])
        self.assertIn("cpu_some_psi_interval_exceeded", report["reasons"])

    def test_each_counter_reserves_submicrosecond_quantization_margin(self):
        for resource, row, limit in (
            ("cpu", "some", 10), ("io", "some", 5), ("io", "full", 1),
            ("memory", "some", 5), ("memory", "full", 1),
        ):
            with self.subTest(resource=resource, row=row):
                first, second = _pair()
                second["psi"][resource][row]["total"] += 60_000 * limit - 1
                self.assertTrue(_assess(first, second)["passed"])
                second["psi"][resource][row]["total"] += 1
                report = _assess(first, second)
                self.assertIn(f"{resource}_{row}_psi_interval_exceeded", report["reasons"])

    def test_reported_threshold_cannot_certify_actual_nanosecond_rate(self):
        first, second = _pair()
        first["psi"]["cpu"]["some"]["total"] = 0
        second["psi"]["cpu"]["some"]["total"] = 600_000
        # Actual cumulative ns could be 0 -> 600000999, both flooring to
        # these microsecond totals. Actual stall rate is then above 10%.
        self.assertIn("cpu_some_psi_interval_exceeded", _assess(first, second)["reasons"])

    def test_zero_reported_delta_does_not_certify_literal_zero_stall(self):
        first, second = _pair()
        for snapshot in (first, second):
            for key in ("avg10", "avg60", "avg300"):
                snapshot["psi"]["cpu"]["some"][key] = 0.0
        report = _assess(first, second, policy={"cpu_some_pct_max": 0})
        self.assertIn("cpu_some_psi_interval_exceeded", report["reasons"])

    def test_counter_subtraction_is_exact_above_binary64_integer_precision(self):
        first, second = _pair()
        first["psi"]["cpu"]["some"]["total"] = 1 << 60
        second["psi"]["cpu"]["some"]["total"] = (1 << 60) + 600_001
        self.assertIn("cpu_some_psi_interval_exceeded", _assess(first, second)["reasons"])

    def test_read_brackets_use_minimum_elapsed_time_for_admission(self):
        first, second = _pair()
        first["sample_completed_monotonic_ns"] = 4_000_000_000
        first["psi_read_windows_ns"]["cpu"]["finished"] = 4_000_000_000
        second["psi"]["cpu"]["some"]["total"] += 300_001
        # Using the six-second snapshot gap would incorrectly see only 5%.
        # The actual CPU reads can be only three seconds apart: >10%.
        self.assertIn("cpu_some_psi_interval_exceeded", _assess(first, second)["reasons"])

    def test_separate_resource_windows_are_not_replaced_by_snapshot_gap(self):
        first, second = _pair()
        first["sample_completed_monotonic_ns"] = 6_000_000_000
        first["psi_read_windows_ns"]["memory"]["finished"] = 6_000_000_000
        second["psi"]["memory"]["full"]["total"] += 10_001
        report = _assess(first, second)
        self.assertIn("memory_full_psi_interval_exceeded", report["reasons"])
        self.assertNotIn("cpu_some_psi_interval_exceeded", report["reasons"])

    def test_overlapping_or_touching_windows_deny_even_zero_stall_delta(self):
        for end in (7_000_000_000, 8_000_000_000):
            with self.subTest(end=end):
                first, second = _pair()
                first["sample_completed_monotonic_ns"] = end
                first["psi_read_windows_ns"]["io"]["finished"] = end
                self.assertIn("io_psi_read_windows_overlap", _assess(first, second)["reasons"])

    def test_counter_decrease_denies_instead_of_becoming_negative_pressure(self):
        for resource, row in (
            ("cpu", "some"), ("io", "some"), ("io", "full"),
            ("memory", "some"), ("memory", "full"),
        ):
            with self.subTest(resource=resource, row=row):
                first, second = _pair()
                second["psi"][resource][row]["total"] -= 1
                self.assertIn(f"{resource}_{row}_psi_counter_decreased",
                              _assess(first, second)["reasons"])

    def test_schema_two_is_denied_and_cannot_synthesize_missing_timing(self):
        first, second = _pair()
        first["schema_version"] = 2
        del first["psi_read_windows_ns"]
        del first["sample_completed_monotonic_ns"]
        report = _assess(first, second)
        self.assertIn("first:snapshot_schema_invalid", report["reasons"])
        self.assertIn("first:cpu_psi_read_window_invalid", report["reasons"])
        first["schema_version"] = 3
        self.assertFalse(_assess(first, second)["passed"])

    def test_malformed_read_brackets_fail_closed(self):
        bad_windows = [
            None, {}, {"started": True, "finished": 1_000_000_000},
            {"started": "1000000000", "finished": 1_000_000_000},
            {"started": 999_999_999, "finished": 1_000_000_000},
            {"started": 1_000_000_001, "finished": 1_000_000_000},
            {"started": 1_000_000_000, "finished": 1_000_000_001},
            {"started": 1_000_000_000, "finished": 1_000_000_000, "extra": 0},
        ]
        for window in bad_windows:
            with self.subTest(window=window):
                snapshot = _snapshot(1_000_000_000)
                snapshot["psi_read_windows_ns"]["cpu"] = window
                self.assertIn("cpu_psi_read_window_invalid",
                              assess_snapshot(snapshot, age_sec=2)["reasons"])

    def test_acquisition_cannot_end_after_trusted_observation(self):
        snapshot = _snapshot(1_000_000_000)
        snapshot["sample_completed_monotonic_ns"] = 3_000_000_000
        self.assertIn("snapshot_acquisition_exceeds_age",
                      assess_snapshot(snapshot, age_sec=1)["reasons"])

    def test_unsigned_counter_range_is_enforced_without_float_conversion(self):
        for total in (True, -1, 1.0, "1", 1 << 64, 10**1000):
            with self.subTest(total_type=type(total).__name__):
                snapshot = _snapshot(1_000_000_000)
                snapshot["psi"]["cpu"]["some"]["total"] = total
                self.assertIn("cpu_some_psi_missing_or_invalid",
                              assess_snapshot(snapshot, age_sec=1)["reasons"])
        self.assertEqual(parse_psi_text(
            f"some avg10=0 avg60=0 avg300=0 total={(1 << 64) - 1}"
        )["some"]["total"], (1 << 64) - 1)
        with self.assertRaises(ValueError):
            parse_psi_text(f"some avg10=0 avg60=0 avg300=0 total={1 << 64}")

    def test_extreme_timestamp_gap_denies_without_float_overflow(self):
        first, second = _pair()
        second["sampled_monotonic_ns"] = 10**1000
        self.assertIn("snapshot_pair_gap_out_of_range", _assess(first, second)["reasons"])

    def test_tightened_interval_policy_is_applied(self):
        first, second = _pair()
        second["psi"]["cpu"]["some"]["total"] += 300_001
        report = _assess(first, second, policy={"cpu_some_pct_max": 5})
        self.assertIn("cpu_some_psi_interval_exceeded", report["reasons"])

    def test_burst_on_hub_blocks_workers_without_dispatch(self):
        first, second = _pair()
        second["psi"]["io"]["full"]["total"] += 60_001
        base = {"preflight_passed": True, "minimum_workers": 1,
                "preflight_eligible_workers": ["x24-01"], "dispatch_blockers": []}
        report = gate_preflight_report(base, {
            "hub": _pair_payload(first, second),
            "workers": {"x24-01": _pair_payload(*_pair())},
        })
        self.assertFalse(report["preflight_passed"])
        self.assertIn("io_full_psi_interval_exceeded", report["hub_pressure_reasons"])
        self.assertFalse(report["dispatch_permitted"])
        self.assertEqual(report["admitted_workers"], [])

    def test_collector_brackets_each_read_and_preserves_initial_age(self):
        clock = [1_000_000_000]
        files = {
            "boot_id": "boot-fixture\n", "loadavg": "0 0 0 1/100 123\n",
            "cpu": "some avg10=0 avg60=0 avg300=0 total=10\n",
            "io": "some avg10=0 avg60=0 avg300=0 total=10\nfull avg10=0 avg60=0 avg300=0 total=1\n",
            "memory": "some avg10=0 avg60=0 avg300=0 total=10\nfull avg10=0 avg60=0 avg300=0 total=1\n",
        }

        def read(path, **_kwargs):
            clock[0] += 100_000_000
            return files[path.name]

        census = {"process_count": 100, "git_process_count": 0,
                  "d_state_process_count": 0, "process_scan_complete": True,
                  "process_scan_truncated": False}
        with patch("moana.fleet.resource_pressure.time.monotonic_ns", side_effect=lambda: clock[0]), \
                patch.object(Path, "read_text", read), \
                patch("moana.fleet.resource_pressure._effective_cpu_capacity", return_value=4.0), \
                patch("moana.fleet.resource_pressure._process_census", return_value=census):
            snapshot = sample_local_resources("/proc-fixture", cgroup_path="/",
                                              monotonic_ns=1_000_000_000)
        self.assertEqual(snapshot["sampled_monotonic_ns"], 1_000_000_000)
        self.assertEqual(snapshot["psi_read_windows_ns"]["cpu"],
                         {"started": 1_200_000_000, "finished": 1_300_000_000})
        self.assertEqual(snapshot["psi_read_windows_ns"]["memory"],
                         {"started": 1_400_000_000, "finished": 1_500_000_000})
        self.assertEqual(snapshot["sample_completed_monotonic_ns"], 1_500_000_000)
        self.assertTrue(assess_snapshot(snapshot, age_sec=1)["passed"])


if __name__ == "__main__":
    unittest.main()
