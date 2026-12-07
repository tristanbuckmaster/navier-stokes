"""The default collector must not mistake the host mount for its task cgroup."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from moana.fleet.resource_pressure import assess_snapshot, sample_local_resources


class CurrentCgroupDiscoveryTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.base = Path(temporary.name)
        self.proc = self.base / "proc"
        self.cgroup = self.base / "cgroup mount"
        self.task = self.cgroup / "batch/task"
        self.task.mkdir(parents=True)
        for directory in ("thread-self", "self", "sys/kernel/random", "pressure", "101"):
            (self.proc / directory).mkdir(parents=True)
        self.membership = self.proc / "thread-self/cgroup"
        self.membership.write_text("1:name=systemd:/\n0::/batch/task\n")
        # A threaded cgroup need not match the thread-group leader's cgroup.
        (self.proc / "self/cgroup").write_text("0::/\n")
        self.mountinfo = self.proc / "thread-self/mountinfo"
        self.mountinfo.write_text(self.mount_record())
        (self.cgroup / "cpuset.cpus.effective").write_text("0-3\n")
        (self.cgroup / "cpu.max").write_text("max 100000\n")
        (self.task.parent / "cpu.max").write_text("max 100000\n")
        (self.task / "cpuset.cpus.effective").write_text("0-3\n")
        (self.task / "cpu.max").write_text("50000 100000\n")
        (self.proc / "sys/kernel/random/boot_id").write_text("fixture-boot\n")
        (self.proc / "loadavg").write_text("1.0 1.0 1.0 1/10 101\n")
        (self.proc / "101/stat").write_text("101 (collector) R 1 0 0\n")
        (self.proc / "pressure/cpu").write_text("some avg10=0 avg60=0 avg300=0 total=1\n")
        for resource in ("io", "memory"):
            (self.proc / f"pressure/{resource}").write_text(
                "some avg10=0 avg60=0 avg300=0 total=1\n"
                "full avg10=0 avg60=0 avg300=0 total=0\n"
            )
        self.affinity = patch("moana.fleet.resource_pressure.os.sched_getaffinity",
                              return_value={0, 1, 2, 3})
        self.affinity.start()
        self.addCleanup(self.affinity.stop)

    def mount_record(self, *, root="/", filesystem="cgroup2"):
        mountpoint = str(self.cgroup).replace("\\", r"\134").replace(" ", r"\040")
        return f"30 20 0:28 {root} {mountpoint} rw - {filesystem} cgroup rw\n"

    def sample(self, **kwargs):
        # Schema 3 requires real read brackets to share the fixture clock.
        with patch("moana.fleet.resource_pressure.time.monotonic_ns", return_value=1_000_000_000):
            return sample_local_resources(self.proc, cgroup_root=self.cgroup,
                                          monotonic_ns=1_000_000_000, **kwargs)

    def test_default_uses_thread_quota_instead_of_unlimited_host_root(self):
        # The old default path '/' incorrectly admitted this pressure level.
        old_root_snapshot = self.sample(cgroup_path="/")
        self.assertEqual(old_root_snapshot["effective_cpu_capacity"], 4.0)
        self.assertTrue(assess_snapshot(old_root_snapshot, age_sec=0)["passed"])
        current_snapshot = self.sample()
        self.assertEqual(current_snapshot["effective_cpu_capacity"], 0.5)
        report = assess_snapshot(current_snapshot, age_sec=0)
        self.assertFalse(report["passed"])
        self.assertIn("load_per_cpu_exceeded", report["reasons"])
        self.assertIn("runnable_tasks_per_cpu_exceeded", report["reasons"])

    def test_unlimited_child_still_obeys_fractional_ancestor_quota(self):
        (self.task / "cpu.max").write_text("max 100000\n")
        (self.task.parent / "cpu.max").write_text("25000 100000\n")
        self.assertEqual(self.sample()["effective_cpu_capacity"], 0.25)

    def test_root_membership_is_valid_when_explicitly_observed(self):
        self.membership.write_text("0::/\n")
        self.assertEqual(self.sample()["effective_cpu_capacity"], 4.0)

    def test_missing_or_ambiguous_v2_membership_never_defaults_to_root(self):
        for record in ("", "1:cpu:/batch/task\n", "0::/\n0::/batch/task\n",
                       "0:cpu:/batch/task\n", "0::relative\n", "garbage\n"):
            with self.subTest(record=record):
                self.membership.write_text(record)
                with self.assertRaises(ValueError):
                    self.sample()

    def test_noncanonical_namespace_and_traversal_paths_fail_closed(self):
        for path in ("/../task", "/../../task", "/batch/../task", "/batch/./task",
                     "//batch/task", "/batch/task/", "/batch\x00/task"):
            with self.subTest(path=path):
                self.membership.write_text(f"0::{path}\n")
                with self.assertRaisesRegex(ValueError, "not canonical"):
                    self.sample()

    def test_missing_membership_or_mountinfo_is_not_root_fallback(self):
        for path in (self.membership, self.mountinfo):
            saved = path.read_bytes()
            path.unlink()
            with self.subTest(path=path.name), self.assertRaisesRegex(ValueError, "unavailable"):
                self.sample()
            path.write_bytes(saved)

    def test_nonroot_mount_denies_hidden_ancestor_quotas(self):
        self.mountinfo.write_text(self.mount_record(root="/batch"))
        with self.assertRaisesRegex(ValueError, "hides ancestor"):
            self.sample()

    def test_absent_wrong_type_or_stacked_mount_is_rejected(self):
        for record in ("", self.mount_record(filesystem="tmpfs"),
                       self.mount_record() + self.mount_record(filesystem="tmpfs")):
            with self.subTest(record=record):
                self.mountinfo.write_text(record)
                with self.assertRaisesRegex(ValueError, "missing, ambiguous, or hidden"):
                    self.sample()

    def test_malformed_mountinfo_is_rejected(self):
        for record in ("broken\n", "30 20 0:28 / /bad\\777 rw - cgroup2 cgroup rw\n"):
            with self.subTest(record=record):
                self.mountinfo.write_text(record)
                with self.assertRaises(ValueError):
                    self.sample()

    def test_nonexistent_cgroup_does_not_fall_back_to_mount_root(self):
        self.membership.write_text("0::/missing\n")
        with self.assertRaisesRegex(ValueError, "directory is missing"):
            self.sample()

    def test_oversized_or_non_utf8_membership_is_rejected(self):
        for record in (b"x" * 65537, b"0::/\xff\n"):
            with self.subTest(length=len(record)):
                self.membership.write_bytes(record)
                with self.assertRaises(ValueError):
                    self.sample()

    def test_cgroup_migration_during_census_rejects_mixed_context_sample(self):
        def migrate(_root):
            self.membership.write_text("0::/\n")
            return {"process_count": 1, "git_process_count": 0,
                    "d_state_process_count": 0, "process_scan_complete": True,
                    "process_scan_truncated": False}

        with patch("moana.fleet.resource_pressure._process_census", side_effect=migrate):
            with self.assertRaisesRegex(ValueError, "changed during"):
                self.sample()

    def test_explicit_path_remains_a_trusted_launcher_override(self):
        self.membership.unlink()
        self.mountinfo.unlink()
        self.assertEqual(self.sample(cgroup_path="/batch/task")["effective_cpu_capacity"], 0.5)


if __name__ == "__main__":
    unittest.main()
