"""Regression cases for admission during a fresh Git/process burst."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from moana.fleet.resource_pressure import (
    _parse_loadavg,
    _process_census,
    assess_snapshot,
    gate_preflight_report,
    sample_local_resources,
)
from moana.tests.test_resource_pressure import _snapshot, _pair_payload


class ProcessPressureTests(unittest.TestCase):
    def test_slow_collection_does_not_refresh_early_load_or_psi(self):
        clock = [1_000_000_000]
        files = {
            "boot_id": "boot-fixture\n",
            "loadavg": "0.01 0.01 0.01 1/100 123\n",
            "cpu": "some avg10=0 avg60=0 avg300=0 total=10\n",
            "io": "some avg10=0 avg60=0 avg300=0 total=10\nfull avg10=0 avg60=0 avg300=0 total=1\n",
            "memory": "some avg10=0 avg60=0 avg300=0 total=10\nfull avg10=0 avg60=0 avg300=0 total=1\n",
        }

        def delayed_census(_root):
            clock[0] += 40_000_000_000
            return {"process_count": 100, "git_process_count": 0,
                    "d_state_process_count": 0, "process_scan_complete": True,
                    "process_scan_truncated": False}

        with patch("moana.fleet.resource_pressure.time.monotonic_ns", side_effect=lambda: clock[0]), \
                patch.object(Path, "read_text", lambda path, **_kwargs: files[path.name]), \
                patch("moana.fleet.resource_pressure._effective_cpu_capacity", return_value=4.0), \
                patch("moana.fleet.resource_pressure._process_census", side_effect=delayed_census):
            snapshot = sample_local_resources("/proc-fixture", cgroup_path="/")
        self.assertEqual(snapshot["sampled_monotonic_ns"], 1_000_000_000)
        report = assess_snapshot(snapshot, age_sec=(clock[0] - snapshot["sampled_monotonic_ns"]) / 1e9)
        self.assertFalse(report["passed"])
        self.assertIn("snapshot_age_unknown_or_stale", report["reasons"])

    def test_git_fanout_denies_before_load_and_psi_averages_rise(self):
        snapshot = _snapshot(1_000_000_000, load=0.01, cpu=0.0)
        snapshot["git_process_count"] = 9
        report = assess_snapshot(snapshot, age_sec=0)
        self.assertFalse(report["passed"])
        self.assertIn("git_process_count_exceeded", report["reasons"])
        self.assertNotIn("load_per_cpu_exceeded", report["reasons"])
        self.assertNotIn("cpu_some_psi_exceeded", report["reasons"])

    def test_runnable_burst_denies_before_averaged_load_rises(self):
        snapshot = _snapshot(1_000_000_000, load=0.01, cpu=0.0)
        snapshot["runnable_tasks"] = 5
        report = assess_snapshot(snapshot, age_sec=0)
        self.assertIn("runnable_tasks_per_cpu_exceeded", report["reasons"])
        self.assertNotIn("load_per_cpu_exceeded", report["reasons"])

    def test_boundary_values_and_tightening_only_policy(self):
        snapshot = _snapshot(1_000_000_000)
        snapshot.update(runnable_tasks=4, git_process_count=8)
        self.assertTrue(assess_snapshot(snapshot, age_sec=0)["passed"])
        tightened = assess_snapshot(snapshot, age_sec=0, policy={"git_process_count_max": 0})
        self.assertIn("git_process_count_exceeded", tightened["reasons"])
        for policy in ({"git_process_count_max": 9}, {"git_process_count_max": True},
                       {"git_process_count_max": 1.5}, {"runnable_tasks_per_cpu_max": 1.1}):
            with self.subTest(policy=policy):
                self.assertEqual(assess_snapshot(snapshot, age_sec=0, policy=policy)["reasons"],
                                 ["pressure_policy_invalid"])

    def test_old_schema_and_missing_census_fail_closed(self):
        snapshot = _snapshot(1_000_000_000)
        snapshot["schema_version"] = 1
        del snapshot["git_process_count"]
        del snapshot["process_scan_complete"]
        report = assess_snapshot(snapshot, age_sec=0)
        self.assertIn("snapshot_schema_invalid", report["reasons"])
        self.assertIn("process_census_counts_invalid", report["reasons"])
        self.assertIn("process_scan_incomplete", report["reasons"])

    def test_malformed_counts_and_flags_deny_without_overflow(self):
        mutations = [
            {"runnable_tasks": True}, {"runnable_tasks": "1"},
            {"runnable_tasks": -1}, {"runnable_tasks": 101},
            {"runnable_tasks": 10**1000, "total_tasks": 10**1000},
            {"total_tasks": 0}, {"total_tasks": 1.0},
            {"process_count": 0}, {"process_count": 8193},
            {"git_process_count": True}, {"git_process_count": 101},
            {"process_scan_complete": 1}, {"process_scan_truncated": 0},
            {"d_state_process_count": 101},
        ]
        for mutation in mutations:
            with self.subTest(mutation=mutation):
                snapshot = _snapshot(1_000_000_000)
                snapshot.update(mutation)
                self.assertFalse(assess_snapshot(snapshot, age_sec=0)["passed"])

    def test_loadavg_requires_instantaneous_counts_and_consistent_record(self):
        self.assertEqual(_parse_loadavg("0.01 0.02 0.03 9/1000 123\n"), (0.01, 9, 1000))
        for value in ("1 2 3", "1 2 3 1 10", "1 2 3 1/0 10", "1 2 3 3/2 10",
                      "1 2 3 -1/10 10", "1 2 3 nan/10 10", "nan 2 3 1/10 10",
                      "1 -1 3 1/10 10", "1 2 3 1/10 10 extra", "1 2 3 1/10 bad"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    _parse_loadavg(value)

    def test_census_counts_git_helpers_and_names_with_parentheses(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            records = {
                101: b"101 (git) R 1 0 0\n",
                102: b"102 (git-upload-pack) S 101 0 0\n",
                103: b"103 (git-remote-http) D 101 0 0\n",
                104: b"104 (odd ) task) D 1 0 0\n",
                105: b"105 (nonutf8-\xff) S 1 0 0\n",
                106: b"106 (gitignore) S 1 0 0\n",
            }
            for pid, record in records.items():
                (root / str(pid)).mkdir()
                (root / str(pid) / "stat").write_bytes(record)
            census = _process_census(root)
            self.assertEqual(census["process_count"], 6)
            self.assertEqual(census["git_process_count"], 3)
            self.assertEqual(census["d_state_process_count"], 2)
            self.assertTrue(census["process_scan_complete"])

    def test_process_disappearance_is_a_normal_race(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "101").mkdir()
            census = _process_census(Path(tmp))
            self.assertTrue(census["process_scan_complete"])
            self.assertEqual(census["process_count"], 0)

    def test_malformed_or_oversized_stat_marks_census_incomplete(self):
        for record in (b"broken", b"101 (git) ? 1", b"102 (git) R 1",
                       b"101 (git) R bogus", b"x" * 4097):
            with self.subTest(record=record[:30]), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                (root / "101").mkdir()
                (root / "101/stat").write_bytes(record)
                census = _process_census(root)
                self.assertFalse(census["process_scan_complete"])

    def test_unreadable_proc_denies_census(self):
        with patch("moana.fleet.resource_pressure.os.scandir", side_effect=PermissionError):
            self.assertFalse(_process_census(Path("/proc"))["process_scan_complete"])

    def test_scan_budget_limits_work_and_marks_counts_incomplete(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for pid in range(101, 105):
                (root / str(pid)).mkdir()
                (root / str(pid) / "stat").write_text(f"{pid} (git) R 1 0 0\n")
            census = _process_census(root, max_processes=3)
            self.assertEqual(census["process_count"], 3)
            self.assertFalse(census["process_scan_complete"])
            self.assertTrue(census["process_scan_truncated"])

    def test_git_pressure_on_hub_blocks_otherwise_healthy_worker(self):
        first, second = _snapshot(1_000_000_000), _snapshot(7_000_000_000)
        first["git_process_count"] = 9
        base = {"preflight_passed": True, "minimum_workers": 1,
                "preflight_eligible_workers": ["x24-01"], "dispatch_blockers": []}
        snapshots = {
            "hub": _pair_payload(first, second),
            "workers": {"x24-01": _pair_payload(_snapshot(1_000_000_000),
                                               _snapshot(7_000_000_000))},
        }
        report = gate_preflight_report(base, snapshots)
        self.assertFalse(report["preflight_passed"])
        self.assertIn("first:git_process_count_exceeded", report["hub_pressure_reasons"])
        self.assertFalse(report["dispatch_permitted"])
        self.assertEqual(report["admitted_workers"], [])


if __name__ == "__main__":
    unittest.main()
