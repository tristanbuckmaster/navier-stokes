"""Tests for the offline Moana worker identity validator."""
import copy
import hashlib
import json
from pathlib import Path
import unittest

from moana_validate_worker_identity import validate_identity


ROOT = Path(__file__).parent


def seal(manifest):
    payload = dict(manifest)
    payload.pop("manifest_sha256", None)
    canonical = json.dumps(
        payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    manifest["manifest_sha256"] = hashlib.sha256(canonical).hexdigest()
    return manifest


def valid_manifest():
    return seal({
        "schema_version": 1,
        "worker_id": "x24-1",
        "coordinator_id": "x48",
        "instance_id": "i-0123456789abcdef0",
        "instance_type": "c8g.24xlarge",
        "identity_source": "imds-v2+aws-describe-instances",
        "region": "us-east-1",
        "availability_zone": "us-east-1a",
        "vpc_id": "vpc-0123456789abcdef0",
        "coordinator_vpc_id": "vpc-0123456789abcdef0",
        "coordinator_region": "us-east-1",
        "subnet_id": "subnet-0123456789abcdef0",
        "route_table_id": "rtb-0123456789abcdef0",
        "private_ipv4": "10.0.0.11",
        "public_ipv4": None,
        "network_path_kind": "same_vpc_private",
        "private_route_verified": True,
        "public_egress_enabled": False,
        "direct_cross_vpc_ec2_sync": False,
        "cross_region_sync": False,
        "heartbeat_at": "2026-12-06T20:00:00Z",
        "heartbeat_age_seconds": 5,
        "agent_version": "1.0.0",
        "max_cpu_slots": 2,
        "max_active_jobs": 1,
        "observation_timestamp": "2026-12-06T20:00:05Z",
        "manifest_sha256": ""
    })


class MoanaWorkerIdentityTests(unittest.TestCase):
    def test_schema_is_valid_json_and_fail_closed(self):
        schema = json.loads((ROOT / "moana_worker_identity_v1.schema.json").read_text())
        self.assertEqual(schema["properties"]["schema_version"]["const"], 1)
        self.assertFalse(schema["additionalProperties"])
        self.assertIn("worker_id", schema["required"])
        self.assertIn("vpc_id", schema["required"])

    def test_valid_same_vpc_manifest(self):
        self.assertEqual(validate_identity(valid_manifest()), [])

    def test_valid_regional_s3_mailbox_manifest(self):
        manifest = valid_manifest()
        manifest.update({
            "vpc_id": "vpc-11111111111111111",
            "network_path_kind": "regional_s3_gateway_mailbox",
            "s3_gateway_endpoint_id": "vpce-0123456789abcdef0",
            "bucket_region": "us-east-1",
            "iam_policy_verified": True,
            "encryption_verified": True,
        })
        seal(manifest)
        self.assertEqual(validate_identity(manifest), [])

    def test_missing_identity_is_rejected(self):
        manifest = valid_manifest()
        manifest.pop("instance_id")
        self.assertTrue(any("missing required fields" in e for e in validate_identity(manifest)))

    def test_unknown_worker_is_rejected(self):
        manifest = valid_manifest()
        manifest["worker_id"] = "x24-5"
        seal(manifest)
        self.assertTrue(any("worker_id" in e for e in validate_identity(manifest)))

    def test_wrong_instance_size_is_rejected(self):
        manifest = valid_manifest()
        manifest["instance_type"] = "c8g.16xlarge"
        seal(manifest)
        self.assertTrue(any("instance_type" in e for e in validate_identity(manifest)))

    def test_same_vpc_path_requires_matching_vpc(self):
        manifest = valid_manifest()
        manifest["vpc_id"] = "vpc-11111111111111111"
        seal(manifest)
        self.assertTrue(any("VPC IDs differ" in e for e in validate_identity(manifest)))

    def test_public_egress_and_public_ip_are_rejected(self):
        manifest = valid_manifest()
        manifest["public_egress_enabled"] = True
        manifest["public_ipv4"] = "203.0.113.10"
        seal(manifest)
        errors = validate_identity(manifest)
        self.assertTrue(any("public_egress_enabled" in e for e in errors))
        self.assertTrue(any("public_ipv4" in e for e in errors))

    def test_direct_cross_vpc_ec2_sync_is_rejected(self):
        manifest = valid_manifest()
        manifest["direct_cross_vpc_ec2_sync"] = True
        seal(manifest)
        self.assertTrue(any("direct_cross_vpc_ec2_sync" in e for e in validate_identity(manifest)))

    def test_s3_mailbox_requires_endpoint_iam_encryption_and_same_region(self):
        manifest = valid_manifest()
        manifest.update({
            "vpc_id": "vpc-11111111111111111",
            "network_path_kind": "regional_s3_gateway_mailbox",
            "s3_gateway_endpoint_id": "vpce-0123456789abcdef0",
            "bucket_region": "us-west-2",
            "iam_policy_verified": False,
            "encryption_verified": False,
        })
        seal(manifest)
        errors = validate_identity(manifest)
        self.assertTrue(any("bucket must be in worker region" in e for e in errors))
        self.assertTrue(any("IAM policy" in e for e in errors))
        self.assertTrue(any("encryption" in e for e in errors))

    def test_stale_heartbeat_is_rejected(self):
        manifest = valid_manifest()
        manifest["heartbeat_age_seconds"] = 90
        seal(manifest)
        self.assertTrue(any("heartbeat" in e for e in validate_identity(manifest)))

    def test_worker_concurrency_is_bounded(self):
        manifest = valid_manifest()
        manifest["max_cpu_slots"] = 3
        manifest["max_active_jobs"] = 2
        seal(manifest)
        errors = validate_identity(manifest)
        self.assertTrue(any("max_cpu_slots" in e for e in errors))
        self.assertTrue(any("max_active_jobs" in e for e in errors))

    def test_private_address_and_manifest_digest_are_checked(self):
        manifest = valid_manifest()
        manifest["private_ipv4"] = "8.8.8.8"
        seal(manifest)
        self.assertTrue(any("private_ipv4" in e for e in validate_identity(manifest)))
        manifest = valid_manifest()
        manifest["manifest_sha256"] = "0" * 64
        self.assertTrue(any("digest mismatch" in e for e in validate_identity(manifest)))

    def test_non_mapping_input_is_rejected(self):
        self.assertTrue(validate_identity(["not", "an", "object"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
