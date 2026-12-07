"""Regression: cgroup width must not hide a tighter thread-affinity limit."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from moana.fleet.resource_pressure import _effective_cpu_capacity, assess_snapshot
from moana.tests.test_resource_pressure import _snapshot


class CPUAffinityCapacityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.task = self.root / "task"
        self.task.mkdir()
        (self.task / "cpuset.cpus.effective").write_text("0-7\n")
        (self.task / "cpu.max").write_text("max 100000\n")
        (self.root / "cpu.max").write_text("max 100000\n")

    def capacity(self, affinity):
        with patch("moana.fleet.resource_pressure.os.sched_getaffinity", return_value=affinity) as sample:
            result = _effective_cpu_capacity(self.root, "/task")
        sample.assert_called_once_with(0)
        return result

    def test_one_cpu_affinity_caps_a_wide_cgroup(self):
        self.assertEqual(self.capacity({3}), 1.0)

    def test_intersection_uses_cpu_identity_not_minimum_count(self):
        (self.task / "cpuset.cpus.effective").write_text("0-3,8-9\n")
        # Both inputs have multiple CPUs, but only CPU 9 is shared.
        self.assertEqual(self.capacity({4, 5, 9}), 1.0)

    def test_disjoint_affinity_and_cpuset_fail_closed(self):
        with self.assertRaisesRegex(ValueError, "disjoint"):
            self.capacity({8, 9})

    def test_ancestor_fractional_quota_still_caps_the_intersection(self):
        (self.task / "cpu.max").write_text("250000 100000\n")
        (self.root / "cpu.max").write_text("50000 100000\n")
        self.assertEqual(self.capacity({1, 2, 3}), 0.5)

    def test_missing_cpuset_uses_affinity_with_ancestor_quota(self):
        (self.task / "cpuset.cpus.effective").unlink()
        self.assertEqual(self.capacity({2, 9}), 2.0)
        (self.root / "cpu.max").write_text("150000 100000\n")
        self.assertEqual(self.capacity({2, 9}), 1.5)

    def test_missing_affinity_cannot_be_replaced_by_wide_cpuset(self):
        for error in (OSError("unavailable"), AttributeError("unavailable")):
            with self.subTest(error=type(error).__name__), patch(
                "moana.fleet.resource_pressure.os.sched_getaffinity", side_effect=error
            ), self.assertRaisesRegex(ValueError, "affinity unavailable"):
                _effective_cpu_capacity(self.root, "/task")

    def test_empty_or_malformed_affinity_fails_closed(self):
        for affinity in (set(), {True}, {-1}, {1.5}, {"1"}, [1], None):
            with self.subTest(affinity=affinity), self.assertRaisesRegex(ValueError, "affinity invalid"):
                self.capacity(affinity)

    def test_large_cpu_range_is_not_materialized(self):
        (self.task / "cpuset.cpus.effective").write_text("0-1000000000\n")
        self.assertEqual(self.capacity({0, 999999999}), 2.0)

    def test_invalid_or_overlapping_cpuset_still_fails(self):
        for cpuset in ("", "0-3,2-5", "3-1", "invalid"):
            with self.subTest(cpuset=cpuset):
                (self.task / "cpuset.cpus.effective").write_text(cpuset)
                with self.assertRaises(ValueError):
                    self.capacity({0, 1})

    def test_affinity_restriction_changes_pressure_admission(self):
        snapshot = _snapshot(1_000_000_000, load=2.0, cpu_capacity=self.capacity(set(range(8))))
        snapshot["runnable_tasks"] = 2
        self.assertTrue(assess_snapshot(snapshot, age_sec=0)["passed"])
        snapshot["effective_cpu_capacity"] = self.capacity({3})
        report = assess_snapshot(snapshot, age_sec=0)
        self.assertFalse(report["passed"])
        self.assertIn("load_per_cpu_exceeded", report["reasons"])
        self.assertIn("runnable_tasks_per_cpu_exceeded", report["reasons"])


if __name__ == "__main__":
    unittest.main()
