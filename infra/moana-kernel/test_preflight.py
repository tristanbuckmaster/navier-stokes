#!/usr/bin/env python3
import json
import tempfile
import unittest
from pathlib import Path

from preflight import _count_d_state_processes, validate_manifest


ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "workers.template.json"
GOOD_METRICS = {
    "cpu_psi_avg10": 1.0,
    "io_psi_avg10": 1.0,
    "io_full_psi_avg10": 0.1,
    "d_state_processes": 0,
    "memory_available_gib": 64.0,
}


def ready_manifest():
    manifest = json.loads(TEMPLATE.read_text())
    manifest["coordinator"].update({
        "vpc_id": "vpc-test",
        "private_ip": "10.42.0.1",
        "compute_role": "x48",
        "architecture": "aarch64",
        "region": "us-east-2",
    })
    for i, worker in enumerate(manifest["workers"], start=1):
        worker.update({
            "worker_id": f"test-worker-{i}",
            "status": "ready",
            "private_ip": f"10.42.0.{i+10}",
            "vpc_id": "vpc-test",
            "compute_role": "x24",
            "architecture": "aarch64",
            "instance_type": "m8gd.24xlarge",
            "cpu_cores": 96,
            "region": "us-east-2",
            "auth_ref": f"secrets://moana/test-worker-{i}",
            "heartbeat_age_seconds": 5,
            "free_memory_gib": 32,
            "cpu_psi_avg10": 1.0,
            "io_psi_avg10": 1.0,
            "io_full_psi_avg10": 1.0,
            "d_state_processes": 0,
        })
        worker["network_path"].update({
            "kind": "same_vpc",
            "private_route_verified": True,
            "public_egress": False,
            "source_vpc_id": "vpc-test",
            "destination_vpc_id": "vpc-test",
            "region": "us-east-2",
            "transfer_cost_attestation": {
                "attestation_id": f"synthetic-cost-attestation-{i}",
                "billing_class": "same_vpc_reviewed",
                "estimated_gib": 1.0,
                "estimated_cost_usd": 0.1,
                "approved_budget_usd": 1.0,
                "verified_age_seconds": 5,
            },
        })
    return manifest


class MoanaPreflightTests(unittest.TestCase):
    def test_unconfigured_template_fails_closed(self):
        manifest = json.loads(TEMPLATE.read_text())
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(errors)
        self.assertTrue(any("worker_id" in error for error in errors))
        self.assertTrue(any("private_ip" in error for error in errors))

    def test_four_ready_private_workers_pass(self):
        self.assertEqual(validate_manifest(ready_manifest(), GOOD_METRICS), [])

    def test_only_pinned_96_vcpu_x24_instance_types_are_admitted(self):
        manifest = ready_manifest()
        manifest["workers"][0]["instance_type"] = "r8gd.24xlarge"
        self.assertEqual(validate_manifest(manifest, GOOD_METRICS), [])

        for instance_type, cpu_cores in (("r8gd.16xlarge", 64), ("i4g.16xlarge", 64)):
            with self.subTest(instance_type=instance_type):
                manifest = ready_manifest()
                manifest["workers"][0]["instance_type"] = instance_type
                manifest["workers"][0]["cpu_cores"] = cpu_cores
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(any("instance_type must be" in error for error in errors), errors)
                self.assertTrue(any("exactly 96 integer CPU cores" in error for error in errors), errors)

        manifest = ready_manifest()
        manifest["workers"][0]["instance_type"] = []
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("instance_type must be" in error for error in errors), errors)

    def test_worker_type_and_cpu_policy_cannot_be_weakened(self):
        manifest = ready_manifest()
        manifest["resource_policy"]["worker_exact_cpu_cores"] = 64
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("worker_exact_cpu_cores must equal integer 96" in error for error in errors))

        manifest = ready_manifest()
        manifest["resource_policy"]["allowed_worker_instance_types"] = [
            "m8gd.24xlarge", "r8gd.16xlarge"
        ]
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("allowed_worker_instance_types must list exactly" in error for error in errors))

    def test_vpc_mismatch_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["vpc_id"] = "vpc-other"
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("VPC differs" in error for error in errors))

    def test_public_egress_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["network_path"]["public_egress"] = True
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("public egress" in error for error in errors))

    def test_artifact_sync_requires_github_branch_and_zero_cross_vpc_payload(self):
        manifest = ready_manifest()
        manifest["network_policy"]["artifact_sync_mode"] = "private-vpc-copy"
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("artifact_sync_mode must be github-branch" in error for error in errors))

        manifest = ready_manifest()
        manifest["network_policy"]["cross_vpc_payload_bytes"] = 1
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("cross_vpc_payload_bytes must be integer 0" in error for error in errors))

        manifest = ready_manifest()
        manifest["network_policy"]["allow_direct_cross_vpc_payload"] = True
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("allow_direct_cross_vpc_payload must be false" in error for error in errors))

    def test_missing_route_verification_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["network_path"]["private_route_verified"] = False
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("route has not been verified" in error for error in errors))

    def test_stale_heartbeat_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["heartbeat_age_seconds"] = 600
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("stale" in error for error in errors))

    def test_missing_secret_reference_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["auth_ref"] = "ghp_not-a-secret-reference"
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("auth_ref" in error for error in errors))

    def test_high_io_pressure_is_rejected(self):
        metrics = dict(GOOD_METRICS, io_psi_avg10=50.0)
        errors = validate_manifest(ready_manifest(), metrics)
        self.assertTrue(any("I/O PSI" in error for error in errors))

    def test_psi_metrics_and_policy_limits_are_bounded_by_100_percent(self):
        for field in ("cpu_psi_avg10", "io_psi_avg10", "io_full_psi_avg10"):
            with self.subTest(metric=field):
                metrics = dict(GOOD_METRICS)
                metrics[field] = 100.01
                errors = validate_manifest(ready_manifest(), metrics)
                self.assertTrue(any(f"coordinator metric {field} exceeds 100 percent" in e for e in errors))
        for field in ("cpu_psi_avg10_max", "io_psi_avg10_max", "io_full_psi_avg10_max"):
            with self.subTest(policy=field):
                manifest = ready_manifest()
                manifest["resource_policy"][field] = 100.01
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(any(f"resource_policy.{field} must not exceed 100 percent" in e for e in errors))

    def test_procfs_d_state_counter_handles_parentheses_in_comm(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            proc = Path(temp_dir)
            (proc / "123").mkdir()
            (proc / "123" / "stat").write_text("123 (name with ) paren) D 1 2 3\\n")
            (proc / "124").mkdir()
            (proc / "124" / "stat").write_text("124 (running) S 1 2 3\\n")
            self.assertEqual(_count_d_state_processes(proc), 1)

    def test_worker_psi_above_100_percent_is_rejected(self):
        for field in ("cpu_psi_avg10", "io_psi_avg10", "io_full_psi_avg10"):
            with self.subTest(metric=field):
                manifest = ready_manifest()
                manifest["workers"][0][field] = 100.01
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(any("out of range" in error for error in errors))

    def test_worker_d_state_requires_exact_nonnegative_integer(self):
        for value in (True, 1.0, "1", -1):
            with self.subTest(value=value):
                manifest = ready_manifest()
                manifest["workers"][0]["d_state_processes"] = value
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(any("D-state process count is missing or invalid" in error for error in errors))

    def test_procfs_d_state_counter_skips_a_process_that_exited(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            proc = Path(temp_dir)
            (proc / "123").mkdir()
            self.assertEqual(_count_d_state_processes(proc), 0)

    def test_procfs_d_state_counter_fails_closed_on_unreadable_stat(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            proc = Path(temp_dir)
            (proc / "123").mkdir()
            (proc / "123" / "stat").mkdir()
            self.assertIsNone(_count_d_state_processes(proc))

    def test_worker_full_io_boundary_and_d_state_boundary_are_admitted(self):
        manifest = ready_manifest()
        manifest["workers"][0]["io_full_psi_avg10"] = 5.0
        manifest["workers"][0]["d_state_processes"] = 2
        self.assertEqual(validate_manifest(manifest, GOOD_METRICS), [])

    def test_worker_full_io_above_threshold_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["io_full_psi_avg10"] = 5.01
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("full I/O PSI" in error for error in errors))

    def test_missing_or_null_worker_full_io_fails_closed(self):
        for value in ("missing", None):
            with self.subTest(value=value):
                manifest = ready_manifest()
                if value == "missing":
                    del manifest["workers"][0]["io_full_psi_avg10"]
                else:
                    manifest["workers"][0]["io_full_psi_avg10"] = None
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(any("full I/O PSI" in error for error in errors))

    def test_worker_d_state_above_threshold_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["d_state_processes"] = 3
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("D-state process count exceeds" in error for error in errors))

    def test_missing_or_null_worker_d_state_fails_closed(self):
        for value in ("missing", None):
            with self.subTest(value=value):
                manifest = ready_manifest()
                if value == "missing":
                    del manifest["workers"][0]["d_state_processes"]
                else:
                    manifest["workers"][0]["d_state_processes"] = None
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(any("D-state process count is missing" in error for error in errors))

    def test_coordinator_d_state_above_threshold_is_rejected(self):
        metrics = dict(GOOD_METRICS, d_state_processes=3)
        errors = validate_manifest(ready_manifest(), metrics)
        self.assertTrue(any("coordinator D-state process count" in error for error in errors))

    def test_missing_or_invalid_coordinator_d_state_fails_closed(self):
        for value in ("missing", None, True, -1, 0.5):
            with self.subTest(value=value):
                metrics = dict(GOOD_METRICS)
                if value == "missing":
                    del metrics["d_state_processes"]
                else:
                    metrics["d_state_processes"] = value
                errors = validate_manifest(ready_manifest(), metrics)
                self.assertTrue(any("coordinator metric d_state_processes" in error for error in errors))

    def test_invalid_d_state_policy_fails_closed(self):
        for value in (None, True, -1, 2.5):
            with self.subTest(value=value):
                manifest = ready_manifest()
                manifest["resource_policy"]["d_state_processes_max"] = value
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(any("d_state_processes_max" in error for error in errors))

    def test_four_way_parallelism_is_rejected(self):
        manifest = ready_manifest()
        manifest["resource_policy"]["max_parallel_workers"] = 4
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("max_parallel_workers must equal integer 2" in error for error in errors))

    def test_non_private_worker_ip_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["private_ip"] = "8.8.8.8"
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("private_ip" in error for error in errors))

    def test_verified_private_vpc_peering_is_allowed(self):
        manifest = ready_manifest()
        worker = manifest["workers"][0]
        worker["vpc_id"] = "vpc-peer"
        worker["network_path"].update({
            "kind": "vpc_peering",
            "route_id": "pcx-test",
            "private_route_verified": True,
            "public_egress": False,
            "source_vpc_id": "vpc-test",
            "destination_vpc_id": "vpc-peer",
            "region": "us-east-2",
            "transfer_cost_attestation": {
                "attestation_id": "synthetic-peering-cost-attestation",
                "billing_class": "vpc_peering_metered",
                "estimated_gib": 2.0,
                "estimated_cost_usd": 0.25,
                "approved_budget_usd": 1.0,
                "verified_age_seconds": 5,
            },
        })
        self.assertEqual(validate_manifest(manifest, GOOD_METRICS), [])

    def test_cross_vpc_route_endpoints_and_region_must_match(self):
        manifest = ready_manifest()
        worker = manifest["workers"][0]
        worker["vpc_id"] = "vpc-peer"
        worker["network_path"].update({
            "kind": "vpc_peering",
            "route_id": "pcx-test",
            "private_route_verified": True,
            "public_egress": False,
            "source_vpc_id": "vpc-wrong",
            "destination_vpc_id": "vpc-peer",
            "region": "us-east-1",
            "transfer_cost_attestation": {
                "attestation_id": "synthetic-peering-cost-attestation",
                "billing_class": "vpc_peering_metered",
                "estimated_gib": 2.0,
                "estimated_cost_usd": 0.25,
                "approved_budget_usd": 1.0,
                "verified_age_seconds": 5,
            },
        })
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("source_vpc_id" in error for error in errors))
        self.assertTrue(any("route region" in error for error in errors))

    def test_transfer_cost_attestation_is_required_fresh_and_within_budget(self):
        for mutate, expected in (
            (lambda transfer: transfer.update({"attestation_id": None}), "attestation_id"),
            (lambda transfer: transfer.update({"verified_age_seconds": 61}), "stale"),
            (lambda transfer: transfer.update({"estimated_cost_usd": 2.0}), "exceeds the approved budget"),
            (lambda transfer: transfer.update({"billing_class": "unmetered"}), "billing_class"),
        ):
            with self.subTest(expected=expected):
                manifest = ready_manifest()
                worker = manifest["workers"][0]
                worker["vpc_id"] = "vpc-peer"
                path = worker["network_path"]
                path.update({
                    "kind": "vpc_peering",
                    "route_id": "pcx-test",
                    "private_route_verified": True,
                    "public_egress": False,
                    "source_vpc_id": "vpc-test",
                    "destination_vpc_id": "vpc-peer",
                    "region": "us-east-2",
                })
                transfer = path["transfer_cost_attestation"]
                transfer.update({
                    "billing_class": "vpc_peering_metered",
                    "estimated_gib": 2.0,
                    "estimated_cost_usd": 0.25,
                    "approved_budget_usd": 1.0,
                    "verified_age_seconds": 5,
                })
                mutate(transfer)
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(any(expected in error for error in errors), errors)

    def test_same_vpc_path_requires_cost_review(self):
        manifest = ready_manifest()
        manifest["workers"][0]["network_path"]["transfer_cost_attestation"] = None
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("transfer_cost_attestation" in error for error in errors))

    def test_verified_private_transit_gateway_is_allowed(self):
        manifest = ready_manifest()
        worker = manifest["workers"][0]
        worker["vpc_id"] = "vpc-transit"
        worker["network_path"].update({
            "kind": "transit_gateway",
            "route_id": "tgw-attach-test",
            "private_route_verified": True,
            "public_egress": False,
            "source_vpc_id": "vpc-test",
            "destination_vpc_id": "vpc-transit",
            "region": "us-east-2",
            "transfer_cost_attestation": {
                "attestation_id": "synthetic-tgw-cost-attestation",
                "billing_class": "transit_gateway_metered",
                "estimated_gib": 2.0,
                "estimated_cost_usd": 0.5,
                "approved_budget_usd": 1.0,
                "verified_age_seconds": 5,
            },
        })
        self.assertEqual(validate_manifest(manifest, GOOD_METRICS), [])

    def test_worker_and_coordinator_roles_and_architecture_are_enforced(self):
        cases = (
            ("worker-role", lambda manifest: manifest["workers"][0].update({"compute_role": "x64"}), "compute_role"),
            ("worker-arch", lambda manifest: manifest["workers"][0].update({"architecture": "x86_64"}), "architecture"),
            ("hub-role", lambda manifest: manifest["coordinator"].update({"compute_role": "x64"}), "coordinator.compute_role"),
            ("hub-arch", lambda manifest: manifest["coordinator"].update({"architecture": "x86_64"}), "coordinator.architecture"),
        )
        for name, mutate, expected in cases:
            with self.subTest(case=name):
                manifest = ready_manifest()
                mutate(manifest)
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(any(expected in error for error in errors), errors)

    def test_malformed_policy_fails_closed_without_crashing(self):
        manifest = ready_manifest()
        manifest["resource_policy"]["per_job_memory_gib"] = "eight"
        manifest["resource_policy"]["worker_exact_cpu_cores"] = None
        manifest["network_policy"]["allowed_path_kinds"] = None
        manifest["workers"][0]["network_path"]["kind"] = []
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(errors)


    def test_nonfinite_and_negative_coordinator_metrics_fail_closed(self):
        for field, value in (
            ("cpu_psi_avg10", float("nan")),
            ("io_psi_avg10", float("inf")),
            ("io_full_psi_avg10", -1.0),
            ("memory_available_gib", float("inf")),
        ):
            with self.subTest(field=field):
                metrics = dict(GOOD_METRICS)
                metrics[field] = value
                errors = validate_manifest(ready_manifest(), metrics)
                self.assertTrue(
                    any(f"coordinator metric {field} is missing or invalid" in e for e in errors),
                    errors,
                )

    def test_nonfinite_and_negative_worker_telemetry_fail_closed(self):
        for field, value in (
            ("heartbeat_age_seconds", float("nan")),
            ("cpu_psi_avg10", float("nan")),
            ("io_psi_avg10", float("inf")),
            ("free_memory_gib", -1.0),
        ):
            with self.subTest(field=field):
                manifest = ready_manifest()
                manifest["workers"][0][field] = value
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(errors, field)

    def test_nonfinite_policy_thresholds_fail_closed(self):
        for field, value in (
            ("heartbeat_ttl_seconds", float("nan")),
            ("cpu_psi_avg10_max", float("nan")),
            ("io_psi_avg10_max", float("inf")),
            ("io_full_psi_avg10_max", -1.0),
            ("coordinator_memory_reserve_gib", float("inf")),
        ):
            with self.subTest(field=field):
                manifest = ready_manifest()
                manifest["resource_policy"][field] = value
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(errors, field)

    def test_boolean_schema_and_coordinator_limits_are_not_integers(self):
        for path in ("schema_version", "coordinator.max_jobs", "coordinator.cpu_slots"):
            with self.subTest(path=path):
                manifest = ready_manifest()
                if path == "schema_version":
                    manifest["schema_version"] = True
                else:
                    key = path.split(".")[1]
                    manifest["coordinator"][key] = True
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(errors, path)

    def test_unlisted_public_path_kind_is_rejected(self):
        manifest = ready_manifest()
        manifest["network_policy"]["allowed_path_kinds"].append("public")
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("exactly the supported private path kinds" in e for e in errors))

    def test_non_object_manifest_or_metrics_fail_closed(self):
        self.assertIn("manifest must be an object", validate_manifest(None, GOOD_METRICS))
        self.assertIn("coordinator metrics must be an object", validate_manifest(ready_manifest(), None))

    def test_unrepresentably_large_numeric_telemetry_fails_closed(self):
        manifest = ready_manifest()
        manifest["workers"][0]["heartbeat_age_seconds"] = 10 ** 10000
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("heartbeat is missing, invalid, or stale" in e for e in errors))


    def test_non_rfc1918_private_special_addresses_are_rejected(self):
        for address in (
            "127.0.0.1", "169.254.1.1", "0.0.0.0", "224.0.0.1",
            "255.255.255.255", "192.0.2.1", "198.18.0.1",
            "198.51.100.1", "203.0.113.1", "100.64.0.1",
            "::1", "::", "fe80::1", "ff02::1", "fc00::1",
        ):
            with self.subTest(address=address):
                manifest = ready_manifest()
                manifest["coordinator"]["private_ip"] = address
                manifest["workers"][0]["private_ip"] = address
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(any("coordinator.private_ip" in error for error in errors))
                self.assertTrue(any(": private_ip must be a private address" in error for error in errors))

    def test_rfc1918_ranges_are_accepted(self):
        for address in ("10.42.0.1", "172.16.0.1", "192.168.1.1"):
            with self.subTest(address=address):
                manifest = ready_manifest()
                manifest["coordinator"]["private_ip"] = address
                self.assertFalse(any("coordinator.private_ip" in error
                                     for error in validate_manifest(manifest, GOOD_METRICS)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
