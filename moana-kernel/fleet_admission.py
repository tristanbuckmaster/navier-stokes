#!/usr/bin/env python3
"""Fail-closed preflight for an X48 hub and four X24 Moana workers.

This module validates a canonical roster, private-VPC routing declarations,
and fresh worker probes. It never dispatches jobs or opens network connections.
"""
from __future__ import annotations

import argparse
import ipaddress
import json
import math
from decimal import Decimal, InvalidOperation
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROSTER_SCHEMA = "moana-x24-fleet-v1"
PROBE_SCHEMA = "moana-x24-probe-v2"
MIN_SHM_FREE_MIB = 2048


class FleetAdmissionError(ValueError):
    """Malformed roster or probe data."""


def _exact_keys(value: Any, expected: set[str], name: str) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != expected:
        raise FleetAdmissionError(f"{name} must contain exactly {sorted(expected)}")
    return value


def _nonempty_string(value: Any, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise FleetAdmissionError(f"{name} must be a nonempty string")
    return value


def _strict_bool(value: Any, name: str) -> bool:
    if type(value) is not bool:
        raise FleetAdmissionError(f"{name} must be a boolean")
    return value


def _strict_int(value: Any, name: str, minimum: int = 0) -> int:
    if type(value) is not int or value < minimum:
        raise FleetAdmissionError(f"{name} must be an integer >= {minimum}")
    return value


def _finite_number(value: Any, name: str, minimum: float = 0.0) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise FleetAdmissionError(f"{name} must be a finite number")
    try:
        number = float(value)
    except (OverflowError, ValueError) as exc:
        raise FleetAdmissionError(f"{name} must be a finite number") from exc
    if not math.isfinite(number) or number < minimum:
        raise FleetAdmissionError(f"{name} must be finite and >= {minimum}")
    return number


def _private_ipv4(value: Any, name: str) -> str:
    raw = _nonempty_string(value, name)
    try:
        address = ipaddress.ip_address(raw)
    except ValueError as exc:
        raise FleetAdmissionError(f"{name} is not an IP address") from exc
    if not isinstance(address, ipaddress.IPv4Address):
        raise FleetAdmissionError(f"{name} must be IPv4")
    rfc1918 = any(
        address in ipaddress.ip_network(network)
        for network in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16")
    )
    if not rfc1918:
        raise FleetAdmissionError(f"{name} must be an RFC1918 private IPv4 address")
    return str(address)


def _vpc_id(value: Any, name: str) -> str:
    raw = _nonempty_string(value, name)
    if not re.fullmatch(r"vpc-[0-9a-f]{8,17}", raw):
        raise FleetAdmissionError(f"{name} must look like an AWS VPC ID")
    return raw


def _timestamp(value: Any) -> datetime:
    raw = _nonempty_string(value, "probe.timestamp_utc")
    try:
        parsed = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    except ValueError as exc:
        raise FleetAdmissionError("probe.timestamp_utc must be ISO-8601") from exc
    if parsed.tzinfo is None:
        raise FleetAdmissionError("probe.timestamp_utc must include a timezone")
    return parsed.astimezone(timezone.utc)


def _policy(roster: dict[str, Any]) -> dict[str, Any]:
    policy = _exact_keys(
        roster["policy"],
        {
            "max_cpu_psi_avg10",
            "max_memory_psi_avg10",
            "max_io_psi_avg10",
            "max_load_per_vcpu",
            "max_d_state_processes",
            "min_available_memory_mib",
            "min_scratch_free_mib",
            "max_probe_age_seconds",
        },
        "roster.policy",
    )
    return {
        "max_cpu_psi_avg10": _finite_number(policy["max_cpu_psi_avg10"], "policy.max_cpu_psi_avg10"),
        "max_memory_psi_avg10": _finite_number(policy["max_memory_psi_avg10"], "policy.max_memory_psi_avg10"),
        "max_io_psi_avg10": _finite_number(policy["max_io_psi_avg10"], "policy.max_io_psi_avg10"),
        "max_load_per_vcpu": _finite_number(policy["max_load_per_vcpu"], "policy.max_load_per_vcpu"),
        "max_d_state_processes": _strict_int(policy["max_d_state_processes"], "policy.max_d_state_processes"),
        "min_available_memory_mib": _strict_int(policy["min_available_memory_mib"], "policy.min_available_memory_mib"),
        "min_scratch_free_mib": _strict_int(policy["min_scratch_free_mib"], "policy.min_scratch_free_mib"),
        "max_probe_age_seconds": _strict_int(policy["max_probe_age_seconds"], "policy.max_probe_age_seconds", 1),
    }


def _parse_node(raw: Any, name: str, is_worker: bool) -> dict[str, Any]:
    keys = {
        "device_id",
        "role",
        "private_ipv4",
        "vpc_id",
        "availability_zone",
        "architecture",
        "max_cpu_threads",
        "max_concurrency",
    }
    node = _exact_keys(raw, keys, name)
    role = "x24-worker" if is_worker else "x48-hub"
    if node["role"] != role:
        raise FleetAdmissionError(f"{name}.role must be {role}")
    architecture = _nonempty_string(node["architecture"], f"{name}.architecture")
    if architecture not in {"aarch64", "arm64", "x86_64", "amd64"}:
        raise FleetAdmissionError(f"{name}.architecture is unsupported")
    return {
        "device_id": _nonempty_string(node["device_id"], f"{name}.device_id"),
        "role": role,
        "private_ipv4": _private_ipv4(node["private_ipv4"], f"{name}.private_ipv4"),
        "vpc_id": _vpc_id(node["vpc_id"], f"{name}.vpc_id"),
        "availability_zone": _nonempty_string(
            node["availability_zone"], f"{name}.availability_zone"
        ),
        "architecture": architecture,
        "max_cpu_threads": _strict_int(node["max_cpu_threads"], f"{name}.max_cpu_threads", 1),
        "max_concurrency": _strict_int(node["max_concurrency"], f"{name}.max_concurrency", 1),
    }


def _parse_roster(data: Any) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, Any], dict[str, Any], list[str]]:
    roster = _exact_keys(
        data,
        {"schema_version", "canonical_roster_approved", "hub", "workers", "network", "policy"},
        "roster",
    )
    if roster["schema_version"] != ROSTER_SCHEMA:
        raise FleetAdmissionError("unsupported roster schema_version")
    reasons: list[str] = []
    _strict_bool(roster["canonical_roster_approved"], "canonical_roster_approved")
    if not roster["canonical_roster_approved"]:
        reasons.append("canonical_roster_not_approved")

    hub = _parse_node(roster["hub"], "roster.hub", is_worker=False)
    raw_workers = roster["workers"]
    if not isinstance(raw_workers, list):
        raise FleetAdmissionError("roster.workers must be an array")
    workers = [
        _parse_node(raw, f"roster.workers[{i}]", is_worker=True)
        for i, raw in enumerate(raw_workers)
    ]
    if len(workers) != 4:
        reasons.append("worker_count_not_four")

    network_raw = _exact_keys(
        roster["network"],
        {
            "transport",
            "private_route_verified",
            "bulk_sync_public_egress",
            "same_vpc_required",
            "same_az_required",
        },
        "roster.network",
    )
    network = {
        "transport": _nonempty_string(network_raw["transport"], "network.transport"),
        "private_route_verified": _strict_bool(
            network_raw["private_route_verified"], "network.private_route_verified"
        ),
        "bulk_sync_public_egress": _strict_bool(
            network_raw["bulk_sync_public_egress"], "network.bulk_sync_public_egress"
        ),
        "same_vpc_required": _strict_bool(
            network_raw["same_vpc_required"], "network.same_vpc_required"
        ),
        "same_az_required": _strict_bool(
            network_raw["same_az_required"], "network.same_az_required"
        ),
    }
    if network["transport"] != "private-vpc":
        reasons.append("transport_not_private_vpc")
    if not network["private_route_verified"]:
        reasons.append("private_route_not_verified")
    if network["bulk_sync_public_egress"]:
        reasons.append("public_bulk_egress_enabled")
    if not network["same_vpc_required"]:
        reasons.append("same_vpc_requirement_disabled")
    if not network["same_az_required"]:
        reasons.append("same_az_requirement_disabled")

    policy = _policy(roster)
    return hub, workers, network, policy, reasons


def _parse_probe(data: Any) -> tuple[datetime, dict[str, dict[str, Any]]]:
    probe = _exact_keys(data, {"schema_version", "timestamp_utc", "nodes"}, "probe")
    if probe["schema_version"] != PROBE_SCHEMA:
        raise FleetAdmissionError("unsupported probe schema_version")
    timestamp = _timestamp(probe["timestamp_utc"])
    raw_nodes = probe["nodes"]
    if not isinstance(raw_nodes, list):
        raise FleetAdmissionError("probe.nodes must be an array")
    nodes: dict[str, dict[str, Any]] = {}
    expected = {
        "device_id",
        "online",
        "vcpus",
        "load_avg1",
        "cpu_psi_avg10",
        "memory_psi_avg10",
        "io_psi_avg10",
        "d_state_processes",
        "available_memory_mib",
        "scratch_free_mib",
        "shm_free_mib",
    }
    for index, raw in enumerate(raw_nodes):
        item = _exact_keys(raw, expected, f"probe.nodes[{index}]")
        device_id = _nonempty_string(item["device_id"], f"probe.nodes[{index}].device_id")
        if device_id in nodes:
            raise FleetAdmissionError(f"duplicate probe device_id: {device_id}")
        nodes[device_id] = {
            "device_id": device_id,
            "online": _strict_bool(item["online"], f"{device_id}.online"),
            "vcpus": _strict_int(item["vcpus"], f"{device_id}.vcpus", 1),
            "load_avg1": _finite_number(item["load_avg1"], f"{device_id}.load_avg1"),
            "cpu_psi_avg10": _finite_number(item["cpu_psi_avg10"], f"{device_id}.cpu_psi_avg10"),
            "memory_psi_avg10": _finite_number(item["memory_psi_avg10"], f"{device_id}.memory_psi_avg10"),
            "io_psi_avg10": _finite_number(item["io_psi_avg10"], f"{device_id}.io_psi_avg10"),
            "d_state_processes": _strict_int(
                item["d_state_processes"], f"{device_id}.d_state_processes"
            ),
            "available_memory_mib": _strict_int(
                item["available_memory_mib"], f"{device_id}.available_memory_mib"
            ),
            "scratch_free_mib": _strict_int(
                item["scratch_free_mib"], f"{device_id}.scratch_free_mib"
            ),
            "shm_free_mib": _strict_int(
                item["shm_free_mib"], f"{device_id}.shm_free_mib"
            ),
        }
    return timestamp, nodes


def validate_fleet(
    roster_data: Any,
    probe_data: Any,
    now: datetime | None = None,
) -> dict[str, Any]:
    hub, workers, network, policy, reasons = _parse_roster(roster_data)
    probe_time, probes = _parse_probe(probe_data)
    all_nodes = [hub, *workers]
    device_ids = [node["device_id"] for node in all_nodes]
    private_ips = [node["private_ipv4"] for node in all_nodes]

    if len(set(device_ids)) != len(device_ids):
        reasons.append("duplicate_roster_device_id")
    if len(set(private_ips)) != len(private_ips):
        reasons.append("duplicate_private_ipv4")

    vpcs = {node["vpc_id"] for node in all_nodes}
    zones = {node["availability_zone"] for node in all_nodes}
    if len(vpcs) != 1:
        reasons.append("vpc_mismatch")
    if len(zones) != 1:
        reasons.append("availability_zone_mismatch")
    if network["same_vpc_required"] and len(vpcs) != 1:
        reasons.append("same_vpc_route_not_satisfied")
    if network["same_az_required"] and len(zones) != 1:
        reasons.append("same_az_route_not_satisfied")

    expected_ids = set(device_ids)
    observed_ids = set(probes)
    if observed_ids != expected_ids:
        reasons.append("probe_roster_mismatch")

    current = now or datetime.now(timezone.utc)
    if current.tzinfo is None:
        raise FleetAdmissionError("now must be timezone-aware")
    age_seconds = (current.astimezone(timezone.utc) - probe_time).total_seconds()
    if age_seconds < -30:
        reasons.append("probe_timestamp_in_future")
    elif age_seconds > policy["max_probe_age_seconds"]:
        reasons.append("probe_stale")

    # Hard ceilings prevent a permissive roster from silently weakening the
    # fleet safety policy. Operators may choose stricter thresholds.
    hard_limits = {
        "max_cpu_psi_avg10": 5.0,
        "max_memory_psi_avg10": 5.0,
        "max_io_psi_avg10": 5.0,
        "max_load_per_vcpu": 0.75,
        "max_d_state_processes": 0,
        "min_available_memory_mib": 1024,
        "min_scratch_free_mib": 2048,
        "max_probe_age_seconds": 300,
    }
    for key, limit in hard_limits.items():
        value = policy[key]
        if key.startswith("min_"):
            if value < limit:
                reasons.append(f"policy_too_permissive:{key}")
        elif value > limit:
            reasons.append(f"policy_too_permissive:{key}")

    node_reports: list[dict[str, Any]] = []
    eligible_workers: list[str] = []
    for node in all_nodes:
        device_id = node["device_id"]
        probe = probes.get(device_id)
        local_reasons: list[str] = []
        load_per_vcpu: float | None = None
        if probe is None:
            local_reasons.append("probe_missing")
        else:
            if not probe["online"]:
                local_reasons.append("node_offline")
            load_per_vcpu = probe["load_avg1"] / probe["vcpus"]
            if probe["cpu_psi_avg10"] > policy["max_cpu_psi_avg10"]:
                local_reasons.append("cpu_psi_exceeded")
            if probe["memory_psi_avg10"] > policy["max_memory_psi_avg10"]:
                local_reasons.append("memory_psi_exceeded")
            if probe["io_psi_avg10"] > policy["max_io_psi_avg10"]:
                local_reasons.append("io_psi_exceeded")
            if load_per_vcpu > policy["max_load_per_vcpu"]:
                local_reasons.append("load_per_vcpu_exceeded")
            if probe["d_state_processes"] > policy["max_d_state_processes"]:
                local_reasons.append("uninterruptible_process_present")
            if probe["available_memory_mib"] < policy["min_available_memory_mib"]:
                local_reasons.append("available_memory_below_minimum")
            if probe["scratch_free_mib"] < policy["min_scratch_free_mib"]:
                local_reasons.append("scratch_space_below_minimum")
            if probe["shm_free_mib"] < MIN_SHM_FREE_MIB:
                local_reasons.append("shared_memory_below_minimum")
        if node["max_cpu_threads"] != 1:
            local_reasons.append("worker_cpu_threads_must_equal_one")
        if node["max_concurrency"] != 1:
            local_reasons.append("worker_concurrency_must_equal_one")
        if node["role"] == "x24-worker" and not local_reasons:
            eligible_workers.append(device_id)
        for code in local_reasons:
            reasons.append(f"{device_id}:{code}")
        node_reports.append(
            {
                "device_id": device_id,
                "role": node["role"],
                "online": bool(probe and probe["online"]),
                "load_per_vcpu": load_per_vcpu,
                "reasons": local_reasons,
            }
        )

    preflight_passed = not reasons
    return {
        "schema_version": "moana-x24-fleet-preflight-result-v2",
        "status": "preflight-passed" if preflight_passed else "rejected",
        "preflight_passed": preflight_passed,
        # These legacy authorization fields are permanently fail-closed.
        "admitted": False,
        "dispatch_ready": False,
        "dispatch_started": False,
        "eligible_worker_ids": [],
        "roster_authenticated": False,
        "private_route_authenticated": False,
        "fenced_lease_verified": False,
        "worker_count": len(workers),
        # Self-reported candidates, never an authenticated dispatch set.
        "preflight_eligible_worker_ids": eligible_workers if preflight_passed else [],
        "probe_age_seconds": age_seconds,
        "private_vpc_only": (
            network["transport"] == "private-vpc"
            and network["private_route_verified"]
            and not network["bulk_sync_public_egress"]
        ),
        "same_vpc": len(vpcs) == 1,
        "same_availability_zone": len(zones) == 1,
        "node_reports": node_reports,
        "reason_codes": sorted(set(reasons)),
        "policy": policy,
    }


def _strict_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    """Reject ambiguous JSON objects, including nested and escaped duplicate keys."""
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise FleetAdmissionError("duplicate JSON object key")
        result[key] = value
    return result


def _strict_constant(token: str) -> Any:
    raise FleetAdmissionError("non-finite JSON numeric constant")


def _strict_float(token: str) -> float:
    """Do not let distinct decimal claims alias through float rounding."""
    try:
        value = float(token)
        if math.isfinite(value) and Decimal(token) == Decimal(str(value)):
            return value
    except (ValueError, OverflowError, InvalidOperation):
        pass
    raise FleetAdmissionError("JSON decimal must round-trip through a finite float")


def _load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as stream:
        return json.load(stream, object_pairs_hook=_strict_object,
                         parse_constant=_strict_constant, parse_float=_strict_float)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roster", type=Path)
    parser.add_argument("probe", type=Path)
    args = parser.parse_args(argv)
    try:
        roster = _load_json(args.roster)
        probe = _load_json(args.probe)
        report = validate_fleet(roster, probe)
    except (OSError, ValueError, OverflowError, RecursionError) as exc:
        print(json.dumps({"schema_version": "moana-x24-fleet-preflight-result-v2",
                          "status": "rejected", "preflight_passed": False,
                          "admitted": False, "dispatch_ready": False,
                          "dispatch_started": False, "eligible_worker_ids": [],
                          "preflight_eligible_worker_ids": [],
                          "roster_authenticated": False,
                          "private_route_authenticated": False,
                          "fenced_lease_verified": False, "error": str(exc)}, indent=2))
        return 2
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["preflight_passed"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
