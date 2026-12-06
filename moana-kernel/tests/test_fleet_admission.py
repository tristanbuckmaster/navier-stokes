import importlib.util
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path


MODULE = Path(__file__).resolve().parents[1] / "fleet_admission.py"
SPEC = importlib.util.spec_from_file_location("moana_fleet_admission", MODULE)
ADMISSION = importlib.util.module_from_spec(SPEC)
assert SPEC is not None and SPEC.loader is not None
SPEC.loader.exec_module(ADMISSION)

NOW = datetime(2026, 12, 5, 19, 0, tzinfo=timezone.utc)


def make_roster():
    hub = {
        "device_id": "hub-x48",
        "role": "x48-hub",
        "private_ipv4": "10.42.0.1",
        "vpc_id": "vpc-00000000",
        "availability_zone": "us-east-2a",
        "architecture": "aarch64",
        "max_cpu_threads": 1,
        "max_concurrency": 1,
    }
    workers = [
        {
            "device_id": f"worker-x24-{i}",
            "role": "x24-worker",
            "private_ipv4": f"10.42.0.{i+1}",
            "vpc_id": "vpc-00000000",
            "availability_zone": "us-east-2a",
            "architecture": "aarch64",
            "max_cpu_threads": 1,
            "max_concurrency": 1,
        }
        for i in range(1, 5)
    ]
    return {
        "schema_version": "moana-x24-fleet-v1",
        "canonical_roster_approved": True,
        "hub": hub,
        "workers": workers,
        "network": {
            "transport": "private-vpc",
            "private_route_verified": True,
            "bulk_sync_public_egress": False,
            "same_vpc_required": True,
            "same_az_required": True,
        },
        "policy": {
            "max_cpu_psi_avg10": 5.0,
            "max_memory_psi_avg10": 5.0,
            "max_io_psi_avg10": 5.0,
            "max_load_per_vcpu": 0.75,
            "max_d_state_processes": 0,
            "min_available_memory_mib": 1024,
            "min_scratch_free_mib": 2048,
            "max_probe_age_seconds": 300,
        },
    }


def make_probe(roster=None):
    roster = roster or make_roster()
    nodes = [roster["hub"], *roster["workers"]]
    return {
        "schema_version": "moana-x24-probe-v2",
        "timestamp_utc": "2026-12-05T19:00:00Z",
        "nodes": [
            {
                "device_id": node["device_id"],
                "online": True,
                "vcpus": 1,
                "load_avg1": 0.1,
                "cpu_psi_avg10": 1.0,
                "memory_psi_avg10": 0.5,
                "io_psi_avg10": 0.5,
                "d_state_processes": 0,
                "available_memory_mib": 4096,
                "scratch_free_mib": 8192,
                "shm_free_mib": 8192,
            }
            for node in nodes
        ],
    }


class FleetAdmissionTests(unittest.TestCase):
    def validate(self, roster=None, probe=None):
        roster = roster or make_roster()
        probe = probe or make_probe(roster)
        return ADMISSION.validate_fleet(roster, probe, now=NOW)

    def test_valid_five_node_fleet_passes_preflight_only(self):
        report = self.validate()
        self.assertTrue(report["preflight_passed"])
        self.assertEqual(report["status"], "preflight-passed")
        self.assertEqual(report["schema_version"], "moana-x24-fleet-preflight-result-v2")
        self.assertFalse(report["admitted"])
        self.assertFalse(report["dispatch_ready"])
        self.assertFalse(report["dispatch_started"])
        self.assertFalse(report["roster_authenticated"])
        self.assertFalse(report["private_route_authenticated"])
        self.assertFalse(report["fenced_lease_verified"])
        self.assertEqual(report["worker_count"], 4)
        self.assertEqual(report["eligible_worker_ids"], [])
        self.assertEqual(len(report["preflight_eligible_worker_ids"]), 4)
        self.assertTrue(report["private_vpc_only"])
        self.assertTrue(report["same_vpc"])
        self.assertTrue(report["same_availability_zone"])

    def test_cli_preflight_success_never_authorizes_dispatch(self):
        from contextlib import redirect_stdout
        from tempfile import TemporaryDirectory
        from io import StringIO
        roster=make_roster()
        probe=make_probe(roster)
        probe["timestamp_utc"]=datetime.now(timezone.utc).isoformat()
        with TemporaryDirectory() as directory:
            r,p=Path(directory)/"roster.json",Path(directory)/"probe.json"
            r.write_text(json.dumps(roster))
            p.write_text(json.dumps(probe))
            out=StringIO()
            with redirect_stdout(out):
                code=ADMISSION.main([str(r),str(p)])
        self.assertEqual(code,0)
        report=json.loads(out.getvalue())
        self.assertTrue(report["preflight_passed"])
        self.assertFalse(report["admitted"])
        self.assertFalse(report["dispatch_ready"])
        self.assertEqual(report["eligible_worker_ids"],[])
        self.assertEqual(len(report["preflight_eligible_worker_ids"]),4)

    def test_unapproved_canonical_roster_is_rejected(self):
        roster = make_roster()
        roster["canonical_roster_approved"] = False
        report = self.validate(roster)
        self.assertIn("canonical_roster_not_approved", report["reason_codes"])

    def test_worker_count_must_be_exactly_four(self):
        roster = make_roster()
        roster["workers"].pop()
        report = self.validate(roster)
        self.assertIn("worker_count_not_four", report["reason_codes"])

    def test_duplicate_device_ids_are_rejected(self):
        roster = make_roster()
        roster["workers"][1]["device_id"] = roster["workers"][0]["device_id"]
        report = self.validate(roster, make_probe())
        self.assertIn("duplicate_roster_device_id", report["reason_codes"])

    def test_public_ipv4_is_rejected(self):
        roster = make_roster()
        roster["workers"][0]["private_ipv4"] = "8.8.8.8"
        with self.assertRaisesRegex(ADMISSION.FleetAdmissionError, "RFC1918"):
            self.validate(roster)

    def test_vpc_mismatch_is_rejected(self):
        roster = make_roster()
        roster["workers"][0]["vpc_id"] = "vpc-11111111"
        report = self.validate(roster)
        self.assertIn("vpc_mismatch", report["reason_codes"])

    def test_availability_zone_mismatch_is_rejected(self):
        roster = make_roster()
        roster["workers"][0]["availability_zone"] = "us-east-2b"
        report = self.validate(roster)
        self.assertIn("availability_zone_mismatch", report["reason_codes"])

    def test_private_route_must_be_verified(self):
        roster = make_roster()
        roster["network"]["private_route_verified"] = False
        report = self.validate(roster)
        self.assertIn("private_route_not_verified", report["reason_codes"])

    def test_public_bulk_egress_is_rejected(self):
        roster = make_roster()
        roster["network"]["bulk_sync_public_egress"] = True
        report = self.validate(roster)
        self.assertIn("public_bulk_egress_enabled", report["reason_codes"])

    def test_cpu_pressure_over_five_percent_blocks_fleet(self):
        probe = make_probe()
        probe["nodes"][1]["cpu_psi_avg10"] = 5.1
        report = self.validate(probe=probe)
        self.assertTrue(any("cpu_psi_exceeded" in code for code in report["reason_codes"]))

    def test_memory_and_io_pressure_block_fleet(self):
        probe = make_probe()
        probe["nodes"][2]["memory_psi_avg10"] = 5.1
        probe["nodes"][3]["io_psi_avg10"] = 5.1
        report = self.validate(probe=probe)
        self.assertTrue(any("memory_psi_exceeded" in code for code in report["reason_codes"]))
        self.assertTrue(any("io_psi_exceeded" in code for code in report["reason_codes"]))

    def test_load_per_vcpu_over_limit_blocks_fleet(self):
        probe = make_probe()
        probe["nodes"][1]["load_avg1"] = 0.76
        report = self.validate(probe=probe)
        self.assertTrue(any("load_per_vcpu_exceeded" in code for code in report["reason_codes"]))

    def test_d_state_process_blocks_fleet(self):
        probe = make_probe()
        probe["nodes"][2]["d_state_processes"] = 1
        report = self.validate(probe=probe)
        self.assertTrue(any("uninterruptible_process_present" in code for code in report["reason_codes"]))

    def test_memory_and_scratch_minima_are_enforced(self):
        probe = make_probe()
        probe["nodes"][1]["available_memory_mib"] = 1000
        probe["nodes"][2]["scratch_free_mib"] = 2047
        report = self.validate(probe=probe)
        self.assertTrue(any("available_memory_below_minimum" in code for code in report["reason_codes"]))
        self.assertTrue(any("scratch_space_below_minimum" in code for code in report["reason_codes"]))

    def test_stale_probe_blocks_fleet(self):
        probe = make_probe()
        probe["timestamp_utc"] = "2026-12-05T18:54:59Z"
        report = self.validate(probe=probe)
        self.assertIn("probe_stale", report["reason_codes"])

    def test_probe_roster_mismatch_blocks_fleet(self):
        probe = make_probe()
        probe["nodes"].pop()
        report = self.validate(probe=probe)
        self.assertIn("probe_roster_mismatch", report["reason_codes"])

    def test_worker_must_be_single_thread_and_single_concurrency(self):
        roster = make_roster()
        roster["workers"][0]["max_cpu_threads"] = 2
        roster["workers"][1]["max_concurrency"] = 2
        report = self.validate(roster)
        self.assertTrue(any("worker_cpu_threads_must_equal_one" in code for code in report["reason_codes"]))
        self.assertTrue(any("worker_concurrency_must_equal_one" in code for code in report["reason_codes"]))

    def test_permissive_policy_is_rejected(self):
        roster = make_roster()
        roster["policy"]["max_cpu_psi_avg10"] = 6.0
        report = self.validate(roster)
        self.assertIn("policy_too_permissive:max_cpu_psi_avg10", report["reason_codes"])

    def assert_global_rejection(self, report):
        self.assertFalse(report["preflight_passed"])
        self.assertFalse(report["admitted"])
        self.assertFalse(report["dispatch_ready"])
        self.assertFalse(report["dispatch_started"])
        self.assertEqual(report["eligible_worker_ids"], [])
        self.assertEqual(report["preflight_eligible_worker_ids"], [])

    def test_no_eligible_workers_when_roster_unapproved(self):
        roster = make_roster()
        roster["canonical_roster_approved"] = False
        report = self.validate(roster)
        self.assert_global_rejection(report)
        self.assertEqual(len(report["node_reports"]), 5)
        self.assertTrue(all(not n["reasons"] for n in report["node_reports"]))

    def test_non_boolean_approval_is_malformed(self):
        for invalid in (0, 1, "false", None):
            roster = make_roster()
            roster["canonical_roster_approved"] = invalid
            with self.assertRaises(ADMISSION.FleetAdmissionError):
                self.validate(roster)

    def test_no_eligible_workers_when_hub_unhealthy(self):
        probe = make_probe()
        probe["nodes"][0]["cpu_psi_avg10"] = 6
        report = self.validate(probe=probe)
        self.assert_global_rejection(report)
        self.assertIn("cpu_psi_exceeded", report["node_reports"][0]["reasons"])

    def test_no_partial_dispatch_when_one_worker_unhealthy(self):
        probe = make_probe()
        probe["nodes"][1]["io_psi_avg10"] = 6
        self.assert_global_rejection(self.validate(probe=probe))

    def test_no_eligible_workers_when_probe_stale(self):
        probe = make_probe()
        probe["timestamp_utc"] = "2026-12-05T18:54:59Z"
        self.assert_global_rejection(self.validate(probe=probe))

    def test_no_eligible_workers_when_worker_missing(self):
        probe = make_probe()
        probe["nodes"].pop()
        self.assert_global_rejection(self.validate(probe=probe))

    def test_no_eligible_workers_on_cross_az_route(self):
        roster = make_roster()
        roster["workers"][0]["availability_zone"] = "us-east-2b"
        self.assert_global_rejection(self.validate(roster=roster))

    def test_non_timezone_aware_now_is_rejected(self):
        with self.assertRaisesRegex(ADMISSION.FleetAdmissionError, "timezone-aware"):
            ADMISSION.validate_fleet(make_roster(), make_probe(), now=datetime(2026, 12, 5, 19, 0))

    def test_shared_memory_below_hard_floor_rejects_node(self):
        probe = make_probe()
        probe["nodes"][1]["shm_free_mib"] = 2047
        report = self.validate(probe=probe)
        self.assertFalse(report["preflight_passed"])
        self.assertIn(
            "shared_memory_below_minimum",
            report["node_reports"][1]["reasons"],
        )

    def test_shared_memory_at_hard_floor_is_accepted(self):
        probe = make_probe()
        for node in probe["nodes"]:
            node["shm_free_mib"] = 2048
        self.assertTrue(self.validate(probe=probe)["preflight_passed"])

    def test_missing_shared_memory_probe_field_is_malformed(self):
        probe = make_probe()
        del probe["nodes"][0]["shm_free_mib"]
        with self.assertRaises(ADMISSION.FleetAdmissionError):
            self.validate(probe=probe)

    def test_example_roster_is_deliberately_not_admitted(self):
        root = Path(__file__).resolve().parents[1]
        roster = json.loads((root / "fleet.example.json").read_text())
        probe = json.loads((root / "probe.example.json").read_text())
        report = ADMISSION.validate_fleet(roster, probe, now=NOW)
        self.assertFalse(report["admitted"])
        self.assertIn("canonical_roster_not_approved", report["reason_codes"])
        self.assertIn("private_route_not_verified", report["reason_codes"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
