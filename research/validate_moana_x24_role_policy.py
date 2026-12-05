#!/usr/bin/env python3
"""Read-only Moana X24 role/admission preflight. Never dispatches work."""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path
from typing import Any

EXPECTED = {
    "x24-01": ("conditional-compute", "conditional", 1),
    "x24-02": ("observer-only", "never", 0),
    "x24-i8g": ("repository-observation", "never", 0),
    "x24-original": ("control-plane-witness", "never", 0),
}
AUXILIARY = {"lanai2"}
NONCANONICAL_ALIASES = {"x24-123", "x24-152", "x24-24", "x24-75"}
RESOURCE_MAP = {
    "cpu_slots": "cpu_slots_per_job",
    "memory_gib": "max_memory_gib",
    "cpu_seconds": "max_cpu_seconds",
    "wall_seconds": "max_wall_seconds",
}
HASH_REF = re.compile(r"^sha256:[0-9a-f]{64}$")


def is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def is_hash_ref(value: Any) -> bool:
    return isinstance(value, str) and HASH_REF.fullmatch(value) is not None


def validate_policy(policy: Any) -> tuple[dict[str, dict[str, Any]], list[str]]:
    errors: list[str] = []
    if not isinstance(policy, dict):
        return {}, ["policy must be a JSON object"]
    if policy.get("schema") != "moana.x24-role-policy" or policy.get("schema_version") != 1:
        errors.append("unsupported policy schema/version")
    if policy.get("coordinator") != "x48":
        errors.append("x48 must remain the coordinator")
            if worker_id in NONCANONICAL_ALIASES:
                blockers.append(f"{worker_id} is a host alias, not a logical worker ID; signed roster binding required")
                continue
            if worker_id in AUXILIARY:
                blockers.append("lanai2 is auxiliary and cannot substitute for a pinned X24")
                continue
            worker = workers.get(worker_id)
            if worker is None:
                blockers.append(f"unknown logical worker ID: {worker_id}")
                continue
            if worker.get("compute_mode") == "never":
                blockers.append(f"{worker_id} is pinned to {worker.get('role')} and cannot receive compute/build work")
                continue
            if worker_id == "x24-01":
                recognized_compute = True
                evidence = task.get("admission_evidence", {})
                evidence = evidence if isinstance(evidence, dict) else {}
                required = worker.get("required_evidence", [])
                missing = [name for name in required if not is_hash_ref(evidence.get(name))]
                if missing:
                    blockers.append("x24-01 missing valid SHA-256 receipt references: " + ", ".join(missing))
                else:
                    evidence_complete = True
                    blockers.append("receipt references still require external signature, freshness, route, and lease verification")

        resources = task.get("resources", {})
        if not isinstance(resources, dict):
            resources = {}
            blockers.append("task resources must be an object")
        for task_key, ceiling_key in RESOURCE_MAP.items():
            if task_key not in resources:
                continue
            value, ceiling = resources[task_key], ceilings.get(ceiling_key)
            if not is_number(value) or not is_number(ceiling) or value <= 0 or value > ceiling:
                blockers.append(f"resource {task_key} is invalid or exceeds policy ceiling")
        if task.get("artifact_policy") not in (None, "summary-and-sha256-only"):
            blockers.append("task artifact policy exceeds metadata/hash-only transport")
        if task.get("requires_build") is True:
    roster = policy.get("pinned_roster")
    if not isinstance(roster, list):
        return {}, errors + ["pinned_roster must be a list"]
    workers: dict[str, dict[str, Any]] = {}
    for entry in roster:
        if not isinstance(entry, dict) or not isinstance(entry.get("id"), str):
            errors.append("each roster entry must have a string id")
            continue
        worker_id = entry["id"]
        if worker_id in workers:
            errors.append(f"duplicate roster id: {worker_id}")
        workers[worker_id] = entry

    if set(workers) != set(EXPECTED):
        errors.append("pinned roster IDs do not match the four canonical logical IDs")
    for worker_id, (role, mode, concurrency) in EXPECTED.items():
        entry = workers.get(worker_id)
        if entry is None:
            continue
        if entry.get("role") != role:
            errors.append(f"{worker_id}: role must be {role}")
        if entry.get("compute_mode") != mode:
            errors.append(f"{worker_id}: compute_mode must be {mode}")
        if entry.get("max_concurrent_jobs") != concurrency:
            errors.append(f"{worker_id}: max_concurrent_jobs must be {concurrency}")

    auxiliary = policy.get("auxiliary")
    if not isinstance(auxiliary, list) or not any(
        isinstance(x, dict) and x.get("id") == "lanai2"
        and x.get("in_pinned_roster") is False
        and x.get("substitute_for_x24") is False for x in auxiliary
    ):
        errors.append("lanai2 must remain auxiliary and outside the pinned roster")

    identity = policy.get("identity_policy")
    admission = policy.get("admission_policy")
    data_plane = policy.get("data_plane_policy")
    subagents = policy.get("subagent_policy")
    ceilings = policy.get("resource_ceilings")
    for name, value in (("identity_policy", identity), ("admission_policy", admission),
                        ("data_plane_policy", data_plane), ("subagent_policy", subagents),
                        ("resource_ceilings", ceilings)):
        if not isinstance(value, dict):
            errors.append(f"{name} must be a JSON object")
            refs = task.get("build_admission_evidence", {})
            refs = refs if isinstance(refs, dict) else {}
            if not all(is_hash_ref(refs.get(k)) for k in
                       ("kukulu_admission_receipt", "mauimake_lease_receipt")):
                blockers.append("build requires Kūkülü admission and MauiMake lease receipt references")

        non_verifier_blockers = [
            item for item in blockers
            if not item.startswith("receipt references still require external signature")
        ]
        candidate_ok = (
            candidates == ["x24-01"] and recognized_compute and evidence_complete
            and not non_verifier_blockers and not global_errors
        )
        results.append({
            "task_id": task_id,
            "worker_candidates": candidates,
            "candidate_for_external_verification": candidate_ok,
            "external_verification_required": recognized_compute and evidence_complete,
            "dispatch_allowed": False,
            "blockers": blockers + global_errors
        })

    return {
        "schema": "moana.x24-preflight-report",
        "schema_version": 1,
        "preflight_only": True,
        "dispatch_allowed": False,
        "global_blockers": global_errors,
        "task_count": len(results),
        "tasks": results,
        "note": "This tool never dispatches. External identity, signature, health, route, Kūkülü, and MauiMake verification is mandatory."
    }


def main(argv: list[str]) -> int:
    if len(argv) not in (2, 3):
        print("usage: validate_moana_x24_role_policy.py QUEUE.json [POLICY.json]", file=sys.stderr)
        return 2
    queue_path = Path(argv[1])
    policy_path = Path(argv[2]) if len(argv) == 3 else Path(__file__).with_name("moana_x24_role_policy.json")
    try:
        queue = json.loads(queue_path.read_text())
        policy = json.loads(policy_path.read_text())
    except Exception as exc:
        print(json.dumps({
            "preflight_only": True, "dispatch_allowed": False,
            "global_blockers": [f"cannot read/parse input: {type(exc).__name__}"],
            "tasks": []
        }, indent=2))
        return 2
    report = preflight(queue, policy)
    print(json.dumps(report, indent=2, sort_keys=True))
    blocked = bool(report.get("global_blockers")) or any(
        bool(task.get("blockers")) or not task.get("candidate_for_external_verification")
        for task in report.get("tasks", [])
    )
    return 2 if blocked else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
