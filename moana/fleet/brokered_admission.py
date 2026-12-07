#!/usr/bin/env python3
"""Experimental fail-closed preflight for a hypothetical four-compute broker.

This schema is not the current pinned X24 role roster; see pinned_roster.py.
It validates self-reported receipts only. It never authenticates identities,
checks AWS APIs, acquires leases, or authorizes/launches jobs.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

MAX_WORKERS = 4
EXPECTED_WORKER_ROLES = {
    "X24-01": "profile",
    "X24-02": "interval",
    "X24-03": "proof_audit",
    "X24-04": "reproducibility",
}
RESEARCH_ROLES = set(EXPECTED_WORKER_ROLES.values())
MAX_CPU_SLOTS_PER_WORKER = 4
MAX_TOTAL_CPU_SLOTS = 12
REQUIRED_SERVICES = ("s3", "sqs")


def _digest(value: Any) -> bool:
    return isinstance(value, str) and len(value) == 64 and all(
        c in "0123456789abcdef" for c in value
    )


def _git_sha1(value: Any) -> bool:
    return isinstance(value, str) and len(value) == 40 and all(c in "0123456789abcdef" for c in value) and value != "0" * 40


def _finite_number(value: Any) -> bool:
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def _endpoint_reasons(endpoint: Any, service: str, region: str) -> list[str]:
    prefix = f"{service}_endpoint"
    if not isinstance(endpoint, dict):
        return [f"{prefix}_receipt_missing"]
    reasons: list[str] = []
    for field in ("receipt_sha256", "policy_sha256"):
        if not _digest(endpoint.get(field)):
            reasons.append(f"{prefix}_{field}_invalid")
    if endpoint.get("service") != service:
        reasons.append(f"{prefix}_service_mismatch")
    if endpoint.get("region") != region:
        reasons.append(f"{prefix}_region_mismatch")
    if endpoint.get("private_endpoint") is not True:
        reasons.append(f"{prefix}_private_endpoint_not_verified")
    if endpoint.get("same_region") is not True:
        reasons.append(f"{prefix}_same_region_not_verified")
    kind = endpoint.get("endpoint_kind")
    if service == "s3" and kind not in {"gateway", "interface"}:
        reasons.append(f"{prefix}_endpoint_kind_invalid")
    elif service == "sqs" and kind != "interface":
        reasons.append(f"{prefix}_endpoint_kind_invalid")
    if kind == "interface" and endpoint.get("private_dns") is not True:
        reasons.append(f"{prefix}_private_dns_not_verified")
    if kind == "gateway" and endpoint.get("route_table_attested") is not True:
        reasons.append(f"{prefix}_route_table_not_attested")
    for field in ("nat_gateway", "internet_gateway", "public_fallback"):
        if endpoint.get(field) is not False:
            reasons.append(f"{prefix}_{field}_forbidden")
    cost = endpoint.get("egress_usd_per_gb")
    if not _finite_number(cost) or float(cost) != 0.0:
        reasons.append(f"{prefix}_egress_cost_nonzero_or_unknown")
    return reasons


def validate_manifest(manifest: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if not isinstance(manifest, dict) or type(manifest.get("schema_version")) is not int or manifest.get("schema_version") != 1:
        return ["schema_version_must_be_integer_1"]
    if manifest.get("transport_mode") != "regional-private-endpoint-broker":
        errors.append("unsupported_transport_mode")
    if manifest.get("dispatch_enabled") is not False:
        errors.append("dispatch_must_remain_disabled")
    if manifest.get("subagent_dispatch_enabled") is not False:
        errors.append("subagent_dispatch_must_remain_disabled")
    if manifest.get("max_active_jobs") != 0 or type(manifest.get("max_active_jobs")) is not int:
        errors.append("max_active_jobs_must_be_zero")

    hub = manifest.get("hub")
    broker = manifest.get("broker")
    policy = manifest.get("policy")
    workers = manifest.get("workers")
    if not isinstance(hub, dict) or not isinstance(broker, dict) or not isinstance(policy, dict) or not isinstance(workers, list):
        return errors + ["hub_broker_policy_workers_required"]

    region = hub.get("region")
    if hub.get("logical_id") != "X48":
        errors.append("hub_must_be_X48")
    if hub.get("status") != "online":
        errors.append("hub_not_online")
    if hub.get("compute_jobs_enabled") is not False:
        errors.append("hub_compute_must_remain_disabled")
    if not isinstance(hub.get("device_id"), str) or not hub["device_id"]:
        errors.append("hub_device_identity_missing")
    if not _digest(hub.get("identity_receipt_sha256")):
        errors.append("hub_identity_receipt_invalid")
    if not isinstance(region, str) or not region:
        errors.append("hub_region_missing")
    if broker.get("region") != region:
        errors.append("broker_region_must_match_hub")
    if broker.get("service") != "regional-private-object-broker":
        errors.append("broker_service_invalid")
    if broker.get("direct_host_to_host") is not False:
        errors.append("direct_host_to_host_must_be_disabled")
    if not isinstance(hub.get("vpc_group"), str) or not hub["vpc_group"]:
        errors.append("hub_vpc_group_missing")
    hub_endpoints = hub.get("endpoints")
    if not isinstance(hub_endpoints, dict):
        hub_endpoints = {}
    for service in REQUIRED_SERVICES:
        errors.extend(f"hub_{reason}" for reason in _endpoint_reasons(hub_endpoints.get(service), service, str(region)))

    bounds = {
        "max_workers": (1, MAX_WORKERS),
        "heartbeat_ttl_sec": (1, 60),
        "worker_cpu_busy_pct_max": (0, 70),
        "hub_cpu_busy_pct_max": (0, 75),
        "memory_available_pct_min": (35, 100),
        "disk_free_pct_min": (20, 100),
        "shm_free_pct_min": (10, 100),
        "cpu_quota_pct": (1, 25),
        "memory_limit_pct": (1, 35),
    }
    for key, (lo, hi) in bounds.items():
        value = policy.get(key)
        if not _finite_number(value) or not lo <= float(value) <= hi:
            errors.append(f"policy_{key}_outside_safe_bounds")
    max_workers = policy.get("max_workers")
    if type(max_workers) is not int:
        errors.append("policy_max_workers_must_be_integer")
    if type(policy.get("heartbeat_ttl_sec")) is not int:
        errors.append("policy_heartbeat_ttl_must_be_integer")

    hub_telemetry = (
        ("heartbeat_age_sec", 0, policy.get("heartbeat_ttl_sec"), "heartbeat_stale_or_unknown"),
        ("cpu_busy_pct", 0, policy.get("hub_cpu_busy_pct_max"), "cpu_pressure_or_unknown"),
        ("memory_available_pct", policy.get("memory_available_pct_min"), 100, "memory_reserve_insufficient_or_unknown"),
        ("disk_free_pct", policy.get("disk_free_pct_min"), 100, "disk_reserve_insufficient_or_unknown"),
        ("shm_free_pct", policy.get("shm_free_pct_min"), 100, "shared_memory_reserve_insufficient_or_unknown"),
    )
    for field, lower, upper, reason in hub_telemetry:
        value = hub.get(field)
        if not _finite_number(value) or lower is None or upper is None or not float(lower) <= float(value) <= float(upper):
            errors.append(f"hub_{reason}")
    if hub.get("workspace_clean") is not True:
        errors.append("hub_workspace_not_clean")

    if not isinstance(workers, list) or len(workers) > MAX_WORKERS:
        return errors + ["worker_roster_exceeds_four"]
    if type(max_workers) is int and len(workers) > max_workers:
        errors.append("worker_roster_exceeds_policy")
    if len(workers) != MAX_WORKERS:
        errors.append("worker_roster_must_match_exact_four")

    ids: list[str] = []
    total_cpu_slots = 0
    roles: list[str] = []
    devices: list[str] = [hub["device_id"]] if isinstance(hub.get("device_id"), str) and hub.get("device_id") else []
    identity_receipts: list[str] = [hub["identity_receipt_sha256"]] if _digest(hub.get("identity_receipt_sha256")) else []
    for worker in workers:
        if not isinstance(worker, dict):
            errors.append("worker_record_invalid")
            continue
        logical_id = worker.get("logical_id")
        if not isinstance(logical_id, str) or not logical_id:
            errors.append("worker_logical_id_missing")
        elif logical_id in ids:
            errors.append("worker_logical_id_duplicate")
        else:
            ids.append(logical_id)
        if not isinstance(logical_id, str) or logical_id not in EXPECTED_WORKER_ROLES:
            errors.append("worker_logical_id_not_in_pinned_x24_roster")
        device = worker.get("device_id")
        if not isinstance(device, str) or not device:
            errors.append(f"{logical_id}_device_identity_missing")
        elif device in devices:
            errors.append("worker_device_identity_duplicate")
        else:
            devices.append(device)
        receipt = worker.get("identity_receipt_sha256")
        if not _digest(receipt):
            errors.append(f"{logical_id}_identity_receipt_invalid")
        elif receipt in identity_receipts:
            errors.append("worker_identity_receipt_duplicate")
        else:
            identity_receipts.append(receipt)
        if not isinstance(worker.get("vpc_group"), str) or not worker["vpc_group"]:
            errors.append(f"{logical_id}_vpc_group_missing")
        role = worker.get("research_role")
        if not isinstance(role, str) or role not in RESEARCH_ROLES:
            errors.append(f"{logical_id}_research_role_invalid")
        elif role in roles:
            errors.append("worker_research_role_duplicate")
        else:
            roles.append(role)
        if isinstance(logical_id, str) and logical_id in EXPECTED_WORKER_ROLES and role != EXPECTED_WORKER_ROLES[logical_id]:
            errors.append(f"{logical_id}_research_role_mismatch")
        if worker.get("instance_family") != "x24":
            errors.append(f"{logical_id}_instance_family_must_be_x24")
        if worker.get("architecture") != "arm64":
            errors.append(f"{logical_id}_architecture_must_be_arm64")
        if worker.get("compute_jobs_enabled") is not True:
            errors.append(f"{logical_id}_compute_not_explicitly_enabled")
        slots = worker.get("cpu_slots")
        if type(slots) is not int or not 1 <= slots <= MAX_CPU_SLOTS_PER_WORKER:
            errors.append(f"{logical_id}_cpu_slots_outside_safe_bounds")
        else:
            total_cpu_slots += slots
        if worker.get("status") != "online":
            errors.append(f"{logical_id}_not_online")
        if worker.get("region") != region:
            errors.append(f"{logical_id}_region_mismatch")
        if worker.get("direct_route_to_hub") is not False:
            errors.append(f"{logical_id}_direct_host_route_must_be_disabled")
        if worker.get("public_fallback") is not False:
            errors.append(f"{logical_id}_public_fallback_forbidden")
        if worker.get("workspace_clean") is not True:
            errors.append(f"{logical_id}_workspace_not_clean")
        if worker.get("scratch_ready") is not True:
            errors.append(f"{logical_id}_scratch_not_ready")
        if not _digest(worker.get("worker_config_sha256")):
            errors.append(f"{logical_id}_worker_config_digest_invalid")
        if worker.get("git_base_sha") != hub.get("git_main_sha"):
            errors.append(f"{logical_id}_git_base_mismatch")
        if not _git_sha1(hub.get("git_main_sha")):
            errors.append("hub_git_main_sha_invalid")

        telemetry = (
            ("heartbeat_age_sec", 0, policy.get("heartbeat_ttl_sec"), "heartbeat_stale_or_unknown"),
            ("cpu_busy_pct", 0, policy.get("worker_cpu_busy_pct_max"), "cpu_pressure_or_unknown"),
            ("memory_available_pct", policy.get("memory_available_pct_min"), 100, "memory_reserve_insufficient_or_unknown"),
            ("disk_free_pct", policy.get("disk_free_pct_min"), 100, "disk_reserve_insufficient_or_unknown"),
        )
        for field, lower, upper, reason in telemetry:
            value = worker.get(field)
            if not _finite_number(value) or lower is None or upper is None or not float(lower) <= float(value) <= float(upper):
                errors.append(f"{logical_id}_{reason}")

        worker_endpoints = worker.get("endpoints")
        if not isinstance(worker_endpoints, dict):
            worker_endpoints = {}
        for service in REQUIRED_SERVICES:
            errors.extend(
                f"{logical_id}_{reason}"
                for reason in _endpoint_reasons(worker_endpoints.get(service), service, str(region))
            )

    if total_cpu_slots > MAX_TOTAL_CPU_SLOTS:
        errors.append("worker_cpu_slot_budget_exceeds_global_cap")
    if set(ids) != set(EXPECTED_WORKER_ROLES):
        errors.append("worker_roster_does_not_match_pinned_x24_ids")

    # Preflight only: even a fully self-consistent manifest cannot grant
    # control-plane authority or prove its own receipts authentic.
    return sorted(set(errors))


def evaluate_manifest(manifest: dict[str, Any]) -> dict[str, Any]:
    errors = validate_manifest(manifest)
    return {
        "valid": not errors,
        "errors": errors,
        "preflight_only": True,
        "dispatch_permitted": False,
        "admitted_workers": [],
        "admitted_count": 0,
        "dispatch_blockers": [
            "authenticated_control_plane_not_implemented",
            "signed_worker_lease_not_verified",
            "operator_approval_not_present",
            "live_aws_endpoint_readback_not_performed",
            "scheduler_dispatch_not_implemented",
        ],
    }


def load_manifest(path: str | Path) -> dict[str, Any]:
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate_json_key")
            result[key] = value
        return result
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", default=str(Path(__file__).with_name("brokered_fleet.example.json")))
    args = parser.parse_args()
    report = evaluate_manifest(load_manifest(args.manifest))
    print(json.dumps(report, indent=2, sort_keys=True))
    raise SystemExit(0 if report["valid"] else 2)
