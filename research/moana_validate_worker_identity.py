#!/usr/bin/env python3
"""Offline, fail-closed validator for a Moana X24 worker identity manifest v1.

No AWS calls are made and no files are written. This checks identity/network
evidence; live resource admission remains in moana_admission.py and
moana_resource_governor.py.
"""
from __future__ import annotations

import argparse
import hashlib
import ipaddress
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any


WORKER_IDS = {"x24-1", "x24-2", "x24-3", "x24-4"}
ALLOWED_FIELDS = {
    "schema_version", "worker_id", "coordinator_id", "instance_id",
    "instance_type", "identity_source", "region", "availability_zone", "vpc_id",
    "coordinator_vpc_id", "coordinator_region", "subnet_id", "route_table_id",
    "private_ipv4", "public_ipv4", "network_path_kind",
    "private_route_verified", "public_egress_enabled",
    "direct_cross_vpc_ec2_sync", "cross_region_sync",
    "s3_gateway_endpoint_id", "bucket_region", "iam_policy_verified",
    "encryption_verified", "heartbeat_at", "heartbeat_age_seconds",
    "agent_version", "max_cpu_slots", "max_active_jobs",
    "observation_timestamp", "manifest_sha256",
}
REQUIRED_FIELDS = {
    "schema_version", "worker_id", "coordinator_id", "instance_id",
    "instance_type", "identity_source", "region", "availability_zone", "vpc_id",
    "coordinator_vpc_id", "coordinator_region", "subnet_id", "route_table_id",
    "private_ipv4", "public_ipv4", "network_path_kind",
    "private_route_verified", "public_egress_enabled",
    "direct_cross_vpc_ec2_sync", "cross_region_sync",
    "heartbeat_at", "heartbeat_age_seconds", "agent_version",
    "max_cpu_slots", "max_active_jobs", "observation_timestamp",
    "manifest_sha256",
}
PATTERNS = {
    "instance_id": re.compile(r"^i-[0-9a-f]{8,17}$"),
    "instance_type": re.compile(r"^[a-z0-9]+\.24xlarge$"),
    "region": re.compile(r"^[a-z]{2}(?:-[a-z]+)+-[0-9]+$"),
    "availability_zone": re.compile(r"^[a-z]{2}(?:-[a-z]+)+-[0-9]+[a-z]$"),
    "vpc_id": re.compile(r"^vpc-[0-9a-f]{8,17}$"),
    "coordinator_vpc_id": re.compile(r"^vpc-[0-9a-f]{8,17}$"),
    "coordinator_region": re.compile(r"^[a-z]{2}(?:-[a-z]+)+-[0-9]+$"),
    "subnet_id": re.compile(r"^subnet-[0-9a-f]{8,17}$"),
    "route_table_id": re.compile(r"^rtb-[0-9a-f]{8,17}$"),
    "s3_gateway_endpoint_id": re.compile(r"^vpce-[0-9a-f]{8,17}$"),
    "manifest_sha256": re.compile(r"^[0-9a-f]{64}$"),
}


def _parse_time(value: Any, field: str, errors: list[str]) -> datetime | None:
    if not isinstance(value, str):
        errors.append(f"{field}: expected ISO-8601 string")
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        errors.append(f"{field}: invalid ISO-8601 timestamp")
        return None
    if parsed.tzinfo is None:
        errors.append(f"{field}: timezone is required")
        return None
    return parsed


def _canonical_digest(manifest: dict[str, Any]) -> str:
    payload = dict(manifest)
    payload.pop("manifest_sha256", None)
    canonical = json.dumps(
        payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def validate_identity(manifest: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(manifest, dict):
        return ["manifest: expected JSON object"]

    missing = sorted(REQUIRED_FIELDS - set(manifest))
    unknown = sorted(set(manifest) - ALLOWED_FIELDS)
    if missing:
        errors.append("missing required fields: " + ", ".join(missing))
    if unknown:
        errors.append("unknown fields: " + ", ".join(unknown))
    if missing:
        return errors

    if type(manifest["schema_version"]) is not int or manifest["schema_version"] != 1:
        errors.append("schema_version: expected integer 1")
    if not isinstance(manifest["worker_id"], str) or manifest["worker_id"] not in WORKER_IDS:
        errors.append("worker_id: must be one of x24-1 through x24-4")
    if manifest["coordinator_id"] != "x48":
        errors.append("coordinator_id: expected x48")
    if manifest["identity_source"] != "imds-v2+aws-describe-instances":
        errors.append("identity_source: authenticated IMDSv2 and DescribeInstances evidence required")

    for field, pattern in PATTERNS.items():
        if field not in manifest:
            continue
        value = manifest[field]
        if not isinstance(value, str) or not pattern.fullmatch(value):
            errors.append(f"{field}: invalid format")

    if isinstance(manifest["availability_zone"], str) and isinstance(manifest["region"], str):
        if not manifest["availability_zone"].startswith(manifest["region"]):
            errors.append("availability_zone: must belong to region")

    try:
        address = ipaddress.ip_address(manifest["private_ipv4"])
        if address.version != 4 or not address.is_private:
            errors.append("private_ipv4: must be an RFC1918 private IPv4 address")
    except (ValueError, TypeError):
        errors.append("private_ipv4: invalid IPv4 address")

    if manifest["public_ipv4"] is not None:
        errors.append("public_ipv4: must be null")
    if manifest["private_route_verified"] is not True:
        errors.append("private_route_verified: must be true")
    if manifest["public_egress_enabled"] is not False:
        errors.append("public_egress_enabled: must be false")
    if manifest["direct_cross_vpc_ec2_sync"] is not False:
        errors.append("direct_cross_vpc_ec2_sync: must be false")
    if manifest["cross_region_sync"] is not False:
        errors.append("cross_region_sync: must be false")

    path_kind = manifest["network_path_kind"]
    if path_kind == "same_vpc_private":
        if manifest["vpc_id"] != manifest["coordinator_vpc_id"]:
            errors.append("same_vpc_private: worker and coordinator VPC IDs differ")
        if manifest["region"] != manifest["coordinator_region"]:
            errors.append("same_vpc_private: worker and coordinator regions differ")
    elif path_kind == "regional_s3_gateway_mailbox":
        if manifest["region"] != manifest["coordinator_region"]:
            errors.append("regional_s3_gateway_mailbox: cross-region path is forbidden")
        if not PATTERNS["s3_gateway_endpoint_id"].fullmatch(
            str(manifest.get("s3_gateway_endpoint_id", ""))
        ):
            errors.append("regional_s3_gateway_mailbox: missing/invalid gateway endpoint")
        if manifest.get("bucket_region") != manifest["region"]:
            errors.append("regional_s3_gateway_mailbox: bucket must be in worker region")
        if manifest.get("iam_policy_verified") is not True:
            errors.append("regional_s3_gateway_mailbox: IAM policy must be verified")
        if manifest.get("encryption_verified") is not True:
            errors.append("regional_s3_gateway_mailbox: encryption must be verified")
    else:
        errors.append("network_path_kind: unsupported private path")

    age = manifest["heartbeat_age_seconds"]
    if isinstance(age, bool) or not isinstance(age, (int, float)) or not 0 <= age <= 60:
        errors.append("heartbeat_age_seconds: must be a number in [0,60]")

    if not isinstance(manifest["agent_version"], str) or not manifest["agent_version"]:
        errors.append("agent_version: must be nonempty")
    slots = manifest["max_cpu_slots"]
    if type(slots) is not int or not 1 <= slots <= 2:
        errors.append("max_cpu_slots: must be an integer in [1,2]")
    if type(manifest["max_active_jobs"]) is not int or manifest["max_active_jobs"] != 1:
        errors.append("max_active_jobs: must be integer 1")

    heartbeat = _parse_time(manifest["heartbeat_at"], "heartbeat_at", errors)
    observed = _parse_time(manifest["observation_timestamp"], "observation_timestamp", errors)
    if heartbeat is not None and observed is not None:
        delta = (observed - heartbeat).total_seconds()
        if delta < 0 or delta > 60:
            errors.append("heartbeat_at: must be no more than 60 seconds old at observation")
        if isinstance(age, (int, float)) and not isinstance(age, bool):
            if abs(delta - age) > 5:
                errors.append("heartbeat_age_seconds: inconsistent with timestamps")

    declared_digest = manifest["manifest_sha256"]
    if isinstance(declared_digest, str) and PATTERNS["manifest_sha256"].fullmatch(declared_digest):
        if _canonical_digest(manifest) != declared_digest:
            errors.append("manifest_sha256: canonical manifest digest mismatch")
    else:
        errors.append("manifest_sha256: invalid SHA-256 hex digest")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args(argv)
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"valid": False, "errors": [str(exc)]}, indent=2))
        return 2
    errors = validate_identity(manifest)
    print(json.dumps({"valid": not errors, "errors": errors}, indent=2))
    return 0 if not errors else 2


if __name__ == "__main__":
    raise SystemExit(main())
