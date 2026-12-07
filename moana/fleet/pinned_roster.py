#!/usr/bin/env python3
"""Canonical pinned X24 role/capability contract for Moana.

This is a structural preflight only. It does not authenticate a device, prove
network reachability, acquire a lease, or authorize any local/remote dispatch.
Role labels describe permitted task classes; they never grant admission.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


PINNED_X24_ROLES: dict[str, tuple[str, frozenset[str]]] = {
    "x24-01": ("conditional_compute", frozenset({"observe", "conditional_compute_candidate"})),
    "x24-02": ("observer_only", frozenset({"observe"})),
    "x24-i8g": ("repository_observation", frozenset({"repository_read"})),
    "x24-original": ("control_plane_witness", frozenset({"control_plane_witness"})),
}
AUXILIARY_ID = "lanai2"
AUXILIARY_ROLE = "auxiliary_coordinator_compute"
AUXILIARY_CAPABILITIES = frozenset({"auxiliary_compute_candidate"})


def _strict_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate_json_key:{key}")
        result[key] = value
    return result


def load_manifest(path: str | Path) -> dict[str, Any]:
    """Load a JSON role manifest while rejecting duplicate keys at all depths."""
    raw = Path(path).read_text(encoding="utf-8")
    value = json.loads(raw, object_pairs_hook=_strict_object)
    if not isinstance(value, dict):
        raise ValueError("manifest_root_must_be_object")
    return value


def _has_exact_keys(value: dict[str, Any], expected: set[str]) -> bool:
    return set(value) == expected


def _capabilities_match(value: Any, expected: frozenset[str]) -> bool:
    return (
        isinstance(value, list)
        and all(isinstance(item, str) for item in value)
        and len(value) == len(set(value))
        and frozenset(value) == expected
    )


def validate_manifest(manifest: Any) -> list[str]:
    """Return structural errors; never turn a role into a dispatch permission."""
    errors: list[str] = []
    top_keys = {
        "schema_version", "dispatch_enabled", "subagent_dispatch_enabled",
        "hub", "workers", "auxiliary",
    }
    if not isinstance(manifest, dict):
        return ["manifest_root_must_be_object"]
    if type(manifest.get("schema_version")) is not int or manifest["schema_version"] != 1:
        errors.append("schema_version_must_be_integer_1")
    if not _has_exact_keys(manifest, top_keys):
        errors.append("top_level_keys_invalid")
    if manifest.get("dispatch_enabled") is not False:
        errors.append("dispatch_must_remain_disabled")
    if manifest.get("subagent_dispatch_enabled") is not False:
        errors.append("subagent_dispatch_must_remain_disabled")

    hub = manifest.get("hub")
    if not isinstance(hub, dict) or not _has_exact_keys(
        hub, {"logical_id", "role", "compute_jobs_enabled"}
    ):
        errors.append("hub_record_invalid")
    else:
        if hub.get("logical_id") != "x48":
            errors.append("hub_must_be_x48")
        if hub.get("role") != "control_plane":
            errors.append("hub_role_must_be_control_plane")
        if hub.get("compute_jobs_enabled") is not False:
            errors.append("hub_compute_must_remain_disabled")

    workers = manifest.get("workers")
    seen: set[str] = set()
    if not isinstance(workers, list):
        errors.append("worker_roster_must_be_list")
        workers = []
    for worker in workers:
        if not isinstance(worker, dict) or not _has_exact_keys(
            worker, {"logical_id", "role", "capabilities", "compute_jobs_enabled"}
        ):
            errors.append("worker_record_invalid")
            continue
        logical_id = worker.get("logical_id")
        if not isinstance(logical_id, str) or not logical_id:
            errors.append("worker_id_missing")
            continue
        if logical_id in seen:
            errors.append("worker_id_duplicate")
            continue
        seen.add(logical_id)
        if logical_id == AUXILIARY_ID:
            errors.append("lanai2_must_not_occupy_pinned_x24_slot")
            continue
        expected = PINNED_X24_ROLES.get(logical_id)
        if expected is None:
            errors.append("worker_id_not_in_pinned_roster")
            continue
        expected_role, expected_capabilities = expected
        if worker.get("role") != expected_role:
            errors.append(f"{logical_id}_role_mismatch")
        if not _capabilities_match(worker.get("capabilities"), expected_capabilities):
            errors.append(f"{logical_id}_capabilities_mismatch")
        if worker.get("compute_jobs_enabled") is not False:
            errors.append(f"{logical_id}_role_does_not_grant_compute_admission")
    if seen != set(PINNED_X24_ROLES):
        errors.append("worker_roster_must_match_exact_pinned_x24_ids")

    auxiliary = manifest.get("auxiliary")
    if not isinstance(auxiliary, list):
        errors.append("auxiliary_roster_must_be_list")
        auxiliary = []
    if len(auxiliary) != 1:
        errors.append("auxiliary_roster_must_contain_only_lanai2")
    for node in auxiliary:
        if not isinstance(node, dict) or not _has_exact_keys(
            node, {"logical_id", "role", "capabilities", "pinned_x24_slot", "compute_jobs_enabled"}
        ):
            errors.append("auxiliary_record_invalid")
            continue
        if node.get("logical_id") != AUXILIARY_ID:
            errors.append("auxiliary_id_must_be_lanai2")
        if node.get("role") != AUXILIARY_ROLE:
            errors.append("lanai2_role_mismatch")
        if not _capabilities_match(node.get("capabilities"), AUXILIARY_CAPABILITIES):
            errors.append("lanai2_capabilities_mismatch")
        if node.get("pinned_x24_slot") is not False:
            errors.append("lanai2_must_not_be_pinned_x24_slot")
        if node.get("compute_jobs_enabled") is not False:
            errors.append("lanai2_requires_separate_admission")

    return errors


def evaluate_manifest(manifest: Any) -> dict[str, Any]:
    errors = validate_manifest(manifest)
    return {
        "valid": not errors,
        "errors": errors,
        "dispatch_permitted": False,
        "subagent_dispatch_permitted": False,
        "admitted_workers": [],
        "conditional_compute_candidates": ["x24-01"],
        "observer_only_slots": ["x24-02"],
        "repository_observation_slots": ["x24-i8g"],
        "control_plane_witness_slots": ["x24-original"],
        "auxiliary_compute_candidates": [AUXILIARY_ID],
        "note": "Role/capability validation is not device authentication or admission.",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True)
    args = parser.parse_args(argv)
    try:
        report = evaluate_manifest(load_manifest(args.manifest))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        report = {
            "valid": False, "errors": [str(exc)], "dispatch_permitted": False,
            "subagent_dispatch_permitted": False, "admitted_workers": [],
        }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
