import copy
import hashlib
import unittest

from moana.fleet.brokered_admission import evaluate_manifest, validate_manifest


D = "a" * 64

def endpoint(service):
    return {
        "service": service, "region": "us-east-2",
        "endpoint_kind": "gateway" if service == "s3" else "interface",
        "private_endpoint": True, "private_dns": service == "sqs",
        "route_table_attested": service == "s3", "same_region": True,
        "nat_gateway": False, "internet_gateway": False, "public_fallback": False,
        "egress_usd_per_gb": 0.0,
        "receipt_sha256": D, "policy_sha256": D,
    }

def worker(logical_id, vpc):
    return {
        "logical_id": logical_id, "device_id": f"device-{logical_id}",
        "research_role": {"X24-01": "profile", "X24-02": "interval", "X24-03": "proof_audit", "X24-04": "reproducibility"}[logical_id],
        "instance_family": "x24", "architecture": "arm64",
        "compute_jobs_enabled": True, "cpu_slots": 3,
        "identity_receipt_sha256": hashlib.sha256(logical_id.encode()).hexdigest(), "status": "online",
        "region": "us-east-2", "vpc_group": vpc,
        "direct_route_to_hub": False, "public_fallback": False,
        "workspace_clean": True, "scratch_ready": True,
        "worker_config_sha256": D, "git_base_sha": "b" * 40,
        "heartbeat_age_sec": 5, "cpu_busy_pct": 10,
        "memory_available_pct": 60, "disk_free_pct": 40,
        "endpoints": {"s3": endpoint("s3"), "sqs": endpoint("sqs")},
    }

def valid_manifest():
    return {
        "schema_version": 1,
        "transport_mode": "regional-private-endpoint-broker",
        "dispatch_enabled": False, "subagent_dispatch_enabled": False, "max_active_jobs": 0,
        "hub": {
            "logical_id": "X48", "device_id": "hub-device",
            "identity_receipt_sha256": "c" * 64, "status": "online",
            "region": "us-east-2", "vpc_group": "vpc-b", "compute_jobs_enabled": False,
            "git_main_sha": "b" * 40,
            "heartbeat_age_sec": 5, "cpu_busy_pct": 10,
            "memory_available_pct": 60, "disk_free_pct": 40, "shm_free_pct": 40,
            "workspace_clean": True,
            "endpoints": {"s3": endpoint("s3"), "sqs": endpoint("sqs")},
        },
        "broker": {
            "service": "regional-private-object-broker",
            "region": "us-east-2", "direct_host_to_host": False,
        },
        "policy": {
            "max_workers": 4, "heartbeat_ttl_sec": 60,
            "worker_cpu_busy_pct_max": 70, "hub_cpu_busy_pct_max": 75,
            "memory_available_pct_min": 35, "disk_free_pct_min": 20,
            "shm_free_pct_min": 10, "cpu_quota_pct": 25, "memory_limit_pct": 35,
        },
        "workers": [worker("X24-01", "vpc-a"), worker("X24-02", "vpc-a"), worker("X24-03", "vpc-a"), worker("X24-04", "vpc-a")],
    }

class BrokeredAdmissionTests(unittest.TestCase):
    def test_different_vpcs_are_supported_without_direct_host_route(self):
        m = valid_manifest()
        self.assertEqual([], validate_manifest(m))
        report = evaluate_manifest(m)
        self.assertTrue(report["valid"])
        self.assertFalse(report["dispatch_permitted"])
        self.assertEqual([], report["admitted_workers"])

    def test_missing_private_s3_or_sqs_endpoint_denied(self):
        for service in ("s3", "sqs"):
            m = valid_manifest()
            del m["workers"][0]["endpoints"][service]
            self.assertTrue(any(f"X24-01_{service}_endpoint" in e for e in validate_manifest(m)))
        m = valid_manifest()
        del m["hub"]["endpoints"]["s3"]
        self.assertTrue(any("hub_s3_endpoint" in e for e in validate_manifest(m)))

    def test_nat_internet_or_public_fallback_denied(self):
        for field in ("nat_gateway", "internet_gateway", "public_fallback"):
            m = valid_manifest()
            m["workers"][0]["endpoints"]["s3"][field] = True
            self.assertTrue(any(field in e for e in validate_manifest(m)))

    def test_cross_region_broker_or_worker_denied(self):
        m = valid_manifest()
        m["broker"]["region"] = "us-west-2"
        self.assertIn("broker_region_must_match_hub", validate_manifest(m))
        m = valid_manifest()
        m["workers"][0]["region"] = "us-west-2"
        self.assertIn("X24-01_region_mismatch", validate_manifest(m))

    def test_endpoint_kind_and_private_dns_or_route_table_evidence_required(self):
        m = valid_manifest()
        m["workers"][0]["endpoints"]["s3"]["route_table_attested"] = False
        self.assertTrue(any("route_table_not_attested" in e for e in validate_manifest(m)))
        m = valid_manifest()
        m["workers"][0]["endpoints"]["sqs"]["private_dns"] = False
        self.assertTrue(any("private_dns_not_verified" in e for e in validate_manifest(m)))
        m = valid_manifest()
        m["workers"][0]["endpoints"]["sqs"]["endpoint_kind"] = "gateway"
        self.assertTrue(any("endpoint_kind_invalid" in e for e in validate_manifest(m)))

    def test_nonzero_or_unknown_egress_cost_denied(self):
        for value in (0.01, None, True, float("nan")):
            m = valid_manifest()
            m["workers"][0]["endpoints"]["s3"]["egress_usd_per_gb"] = value
            self.assertTrue(any("egress_cost" in e for e in validate_manifest(m)))

    def test_direct_cross_vpc_route_and_public_fallback_denied(self):
        m = valid_manifest()
        m["workers"][0]["direct_route_to_hub"] = True
        self.assertIn("X24-01_direct_host_route_must_be_disabled", validate_manifest(m))
        m = valid_manifest()
        m["workers"][0]["public_fallback"] = True
        self.assertIn("X24-01_public_fallback_forbidden", validate_manifest(m))

    def test_stale_identity_and_unverified_scratch_denied(self):
        m = valid_manifest()
        m["workers"][0]["identity_receipt_sha256"] = "bad"
        m["workers"][1]["scratch_ready"] = False
        errors = validate_manifest(m)
        self.assertIn("X24-01_identity_receipt_invalid", errors)
        self.assertIn("X24-02_scratch_not_ready", errors)

    def test_disk_cpu_and_memory_pressure_denied(self):
        m = valid_manifest()
        m["workers"][0]["disk_free_pct"] = 5
        m["workers"][1]["cpu_busy_pct"] = 95
        m["workers"][2]["memory_available_pct"] = 10
        errors = validate_manifest(m)
        self.assertIn("X24-01_disk_reserve_insufficient_or_unknown", errors)
        self.assertIn("X24-02_cpu_pressure_or_unknown", errors)
        self.assertIn("X24-03_memory_reserve_insufficient_or_unknown", errors)

    def test_hub_shared_memory_and_pressure_gate(self):
        m = valid_manifest()
        m["hub"]["shm_free_pct"] = 0
        self.assertIn("hub_shared_memory_reserve_insufficient_or_unknown", validate_manifest(m))
        m = valid_manifest()
        m["hub"]["cpu_busy_pct"] = 95
        self.assertIn("hub_cpu_pressure_or_unknown", validate_manifest(m))

    def test_duplicate_identity_denied(self):
        m = valid_manifest()
        m["workers"][1]["device_id"] = m["workers"][0]["device_id"]
        self.assertIn("worker_device_identity_duplicate", validate_manifest(m))
        m = valid_manifest()
        m["workers"][1]["identity_receipt_sha256"] = m["workers"][0]["identity_receipt_sha256"]
        self.assertIn("worker_identity_receipt_duplicate", validate_manifest(m))

    def test_dispatch_cannot_be_enabled_even_when_preflight_is_valid(self):
        m = valid_manifest()
        m["dispatch_enabled"] = True
        report = evaluate_manifest(m)
        self.assertFalse(report["valid"])
        self.assertFalse(report["dispatch_permitted"])

    def test_subagent_dispatch_and_role_collisions_are_denied(self):
        m = valid_manifest()
        m["subagent_dispatch_enabled"] = True
        self.assertIn("subagent_dispatch_must_remain_disabled", validate_manifest(m))
        m = valid_manifest()
        m["workers"][1]["research_role"] = m["workers"][0]["research_role"]
        self.assertIn("worker_research_role_duplicate", validate_manifest(m))

    def test_exact_four_pinned_x24_ids_and_role_map_are_required(self):
        m = valid_manifest()
        self.assertEqual([], validate_manifest(m))
        m = valid_manifest()
        m["workers"].pop()
        self.assertIn("worker_roster_must_match_exact_four", validate_manifest(m))
        m = valid_manifest()
        m["workers"][0]["logical_id"] = "X24-05"
        self.assertIn("worker_logical_id_not_in_pinned_x24_roster", validate_manifest(m))
        self.assertIn("worker_roster_does_not_match_pinned_x24_ids", validate_manifest(m))
        m = valid_manifest()
        m["workers"][0]["research_role"] = "interval"
        self.assertIn("X24-01_research_role_mismatch", validate_manifest(m))
        m = valid_manifest()
        m["workers"][0]["logical_id"] = []
        self.assertIn("worker_logical_id_not_in_pinned_x24_roster", validate_manifest(m))
        m = valid_manifest()
        m["workers"][0]["research_role"] = []
        self.assertIn("X24-01_research_role_invalid", validate_manifest(m))

    def test_x24_architecture_and_compute_budget_are_explicit_and_bounded(self):
        for field, value, reason in (
            ("instance_family", "x48", "X24-01_instance_family_must_be_x24"),
            ("architecture", "x86_64", "X24-01_architecture_must_be_arm64"),
            ("compute_jobs_enabled", False, "X24-01_compute_not_explicitly_enabled"),
            ("cpu_slots", 5, "X24-01_cpu_slots_outside_safe_bounds"),
        ):
            m = valid_manifest()
            m["workers"][0][field] = value
            self.assertIn(reason, validate_manifest(m))
        m = valid_manifest()
        m["workers"] = [worker("X24-01", "vpc-a"), worker("X24-02", "vpc-a"), worker("X24-03", "vpc-a"), worker("X24-04", "vpc-a")]
        for w in m["workers"]: w["cpu_slots"] = 4
        self.assertIn("worker_cpu_slot_budget_exceeds_global_cap", validate_manifest(m))

    def test_max_jobs_must_remain_zero(self):
        m = valid_manifest()
        m["max_active_jobs"] = 1
        self.assertIn("max_active_jobs_must_be_zero", validate_manifest(m))

    def test_duplicate_json_keys_rejected(self):
        from moana.fleet.brokered_admission import load_manifest
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.json"
            p.write_text('{"x":1,"x":2}')
            with self.assertRaisesRegex(ValueError, "duplicate_json_key"):
                load_manifest(p)

if __name__ == "__main__":
    unittest.main()
