import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from moana.fleet.resource_pressure import (
    assess_snapshot,
    assess_snapshot_pair,
    gate_preflight_report,
    parse_psi_text,
    sample_local_resources,
    _count_cpu_list,
)


def _row(value=1.0, total=1000):
    return {"avg10": value, "avg60": value, "avg300": value, "total": total}


def _snapshot(
    when,
    *,
    boot="boot-a",
    cpu=1.0,
    io=1.0,
    io_full=0.1,
    memory=1.0,
    memory_full=0.1,
    d_state=0,
    complete=True,
    load=1.0,
    cpu_capacity=4.0,
):
    return {
        "schema_version": 3,
        "boot_id": boot,
        "sampled_monotonic_ns": when,
        "sample_completed_monotonic_ns": when,
        "psi_read_windows_ns": {
            name: {"started": when, "finished": when}
            for name in ("cpu", "io", "memory")
        },
        "effective_cpu_capacity": cpu_capacity,
        "load_1m": load,
        "runnable_tasks": 1,
        "total_tasks": 100,
        "process_count": 100,
        "git_process_count": 0,
        "process_scan_complete": complete,
        "process_scan_truncated": False,
        "d_state_process_count": d_state,
        "d_state_scan_complete": complete,
        "psi": {
            "cpu": {"some": _row(cpu)},
            "io": {"some": _row(io), "full": _row(io_full)},
            "memory": {"some": _row(memory), "full": _row(memory_full)},
        },
    }


def _pair_payload(first, second):
    return {
        "first": first,
        "second": second,
        "first_age_sec": 1.0,
        "second_age_sec": 1.0,
    }


class ResourcePressureTests(unittest.TestCase):
    def test_parse_psi_requires_complete_rows(self):
        text = (
            "some avg10=1.0 avg60=2.0 avg300=3.0 total=40\n"
            "full avg10=0.1 avg60=0.2 avg300=0.3 total=4\n"
        )
        parsed = parse_psi_text(text, require_full=True)
        self.assertEqual(parsed["some"]["avg10"], 1.0)
        self.assertEqual(parsed["full"]["total"], 4)
        with self.assertRaises(ValueError):
            parse_psi_text("some avg10=1 avg60=2 avg300=3 total=4", require_full=True)
        with self.assertRaises(ValueError):
            parse_psi_text("some avg10=nan avg60=2 avg300=3 total=4")
        with self.assertRaises(ValueError):
            parse_psi_text(
                "some avg10=1 avg10=2 avg60=2 avg300=3 total=4"
            )

    def test_cpu_set_parser_rejects_overlapping_ranges(self):
        self.assertEqual(_count_cpu_list("0-3,4,6-7"), 7)
        with self.assertRaises(ValueError):
            _count_cpu_list("0-3,2-5")

    def test_sample_local_resources_parses_proc_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "pressure").mkdir()
            (root / "sys/kernel/random").mkdir(parents=True)
            (root / "101").mkdir()
            (root / "102").mkdir()
            cgroup = Path(tmp) / "cgroup"
            (cgroup / "task").mkdir(parents=True)
            (cgroup / "task/cpuset.cpus.effective").write_text("0-3\n")
            (cgroup / "task/cpu.max").write_text("250000 100000\n")
            (cgroup / "cpu.max").write_text("200000 100000\n")
            (root / "sys/kernel/random/boot_id").write_text("boot-fixture\n")
            (root / "loadavg").write_text("1.0 0.5 0.2 1/10 123\n")
            (root / "stat").write_text(
                "cpu 0 0 0 0\ncpu0 0 0 0 0\ncpu1 0 0 0 0\n"
            )
            (root / "pressure/cpu").write_text(
                "some avg10=1 avg60=1 avg300=1 total=10\n"
            )
            for name in ("io", "memory"):
                (root / f"pressure/{name}").write_text(
                    "some avg10=1 avg60=1 avg300=1 total=10\n"
                    "full avg10=0.1 avg60=0.1 avg300=0.1 total=1\n"
                )
            (root / "101/stat").write_text("101 (blocked task) D 1 0 0\n")
            (root / "102/stat").write_text("102 (running task) S 1 0 0\n")

            with patch("moana.fleet.resource_pressure.os.sched_getaffinity", return_value={0, 1, 2, 3}), \
                    patch("moana.fleet.resource_pressure.time.monotonic_ns", return_value=2_000_000_000):
                result = sample_local_resources(
                    root, cgroup_root=cgroup, cgroup_path="/task", monotonic_ns=2_000_000_000
                )
            self.assertEqual(result["boot_id"], "boot-fixture")
            self.assertEqual(result["effective_cpu_capacity"], 2.0)
            self.assertEqual(result["schema_version"], 3)
            self.assertEqual(result["runnable_tasks"], 1)
            self.assertEqual(result["total_tasks"], 10)
            self.assertEqual(result["process_count"], 2)
            self.assertEqual(result["git_process_count"], 0)
            self.assertEqual(result["d_state_process_count"], 1)
            self.assertTrue(result["d_state_scan_complete"])
            self.assertEqual(result["psi"]["io"]["full"]["avg10"], 0.1)
            with self.assertRaises(ValueError):
                sample_local_resources(
                    root, cgroup_root=cgroup, cgroup_path="/../../outside"
                )

    def test_healthy_snapshot_passes(self):
        report = assess_snapshot(_snapshot(1_000_000_000), age_sec=2.0)
        self.assertTrue(report["passed"], report["reasons"])
        self.assertEqual(report["reasons"], [])

    def test_cpu_io_memory_load_and_d_state_pressure_are_bounded(self):
        report = assess_snapshot(
            _snapshot(
                1_000_000_000,
                cpu=11.0,
                io=34.0,
                io_full=33.0,
                memory=6.0,
                memory_full=2.0,
                d_state=3,
                load=4.1,
                cpu_capacity=4.0,
            ),
            age_sec=2.0,
        )
        self.assertFalse(report["passed"])
        for reason in (
            "cpu_some_psi_exceeded",
            "io_some_psi_exceeded",
            "io_full_psi_exceeded",
            "memory_some_psi_exceeded",
            "memory_full_psi_exceeded",
            "d_state_process_count_exceeded",
            "load_per_cpu_exceeded",
        ):
            self.assertIn(reason, report["reasons"])

    def test_missing_incomplete_and_stale_samples_fail_closed(self):
        snapshot = _snapshot(1_000_000_000, complete=False)
        del snapshot["psi"]["io"]["full"]
        report = assess_snapshot(snapshot, age_sec=31.0)
        self.assertFalse(report["passed"])
        self.assertIn("d_state_scan_incomplete", report["reasons"])
        self.assertIn("io_full_psi_missing_or_invalid", report["reasons"])
        self.assertIn("snapshot_age_unknown_or_stale", report["reasons"])

    def test_policy_cannot_relax_the_conservative_ceiling(self):
        report = assess_snapshot(
            _snapshot(1_000_000_000),
            age_sec=1.0,
            policy={"io_some_pct_max": 99.0},
        )
        self.assertFalse(report["passed"])
        self.assertEqual(report["reasons"], ["pressure_policy_invalid"])

    def test_pair_requires_fresh_same_boot_samples_five_to_fifteen_seconds_apart(self):
        first = _snapshot(1_000_000_000)
        second = _snapshot(7_000_000_000)
        report = assess_snapshot_pair(
            first, second, first_age_sec=1.0, second_age_sec=1.0
        )
        self.assertTrue(report["passed"], report["reasons"])

        too_close = _snapshot(4_000_000_000)
        report = assess_snapshot_pair(
            first, too_close, first_age_sec=1.0, second_age_sec=1.0
        )
        self.assertIn("snapshot_pair_gap_out_of_range", report["reasons"])

        other_boot = _snapshot(7_000_000_000, boot="boot-b")
        report = assess_snapshot_pair(
            first, other_boot, first_age_sec=1.0, second_age_sec=1.0
        )
        self.assertIn("snapshot_pair_boot_id_mismatch", report["reasons"])

    def test_pressure_gate_never_authorizes_dispatch(self):
        base = {
            "preflight_passed": True,
            "minimum_workers": 1,
            "minimum_workers_met": True,
            "preflight_eligible_workers": ["X24-01"],
            "dispatch_blockers": ["trusted_control_plane_authentication_required"],
            "dispatch_permitted": False,
            "admitted_workers": [],
        }
        hub_first = _snapshot(1_000_000_000)
        hub_second = _snapshot(7_000_000_000)
        worker_first = _snapshot(2_000_000_000)
        worker_second = _snapshot(8_000_000_000)
        snapshots = {
            "hub": _pair_payload(hub_first, hub_second),
            "workers": {"X24-01": _pair_payload(worker_first, worker_second)},
        }
        report = gate_preflight_report(base, snapshots)
        self.assertTrue(report["preflight_passed"])
        self.assertTrue(report["pressure_preflight_passed"])
        self.assertFalse(report["dispatch_permitted"])
        self.assertEqual(report["admitted_workers"], [])
        self.assertIn("resource_pressure_preflight_only", report["dispatch_blockers"])

        del snapshots["workers"]["X24-01"]
        report = gate_preflight_report(base, snapshots)
        self.assertFalse(report["preflight_passed"])
        self.assertIn("X24-01", report["pressure_denied_workers"])
        self.assertFalse(report["dispatch_permitted"])


    def test_malformed_base_report_denies_and_never_dispatches(self):
        base = {
            "preflight_passed": True,
            "minimum_workers": True,
            "preflight_eligible_workers": ["X24-01"],
            "dispatch_blockers": [],
        }
        hub_pair = _pair_payload(
            _snapshot(1_000_000_000), _snapshot(7_000_000_000)
        )
        worker_pair = _pair_payload(
            _snapshot(2_000_000_000), _snapshot(8_000_000_000)
        )
        report = gate_preflight_report(
            base, {"hub": hub_pair, "workers": {"X24-01": worker_pair}}
        )
        self.assertFalse(report["preflight_passed"])
        self.assertIn("minimum_workers_invalid", report["pressure_denied_workers"]["<manifest>"])
        self.assertIn("base_preflight_report_invalid", report["dispatch_blockers"])
        self.assertFalse(report["dispatch_permitted"])


if __name__ == "__main__":
    unittest.main()
