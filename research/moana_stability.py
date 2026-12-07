"""Two-sample resource-stability gate for the Moana X48/X24 planner.

This is a pure, fail-closed planner wrapper. It authenticates nothing, acquires
no lease, transfers no bytes, and never dispatches work.
"""
from __future__ import annotations

from datetime import datetime, timezone
import math
from typing import Any, Mapping, Sequence

from moana_admission import evaluate_worker, plan_dispatch


_STABLE_IDENTITY_FIELDS = (
    "worker_id", "role", "instance_id", "instance_type", "architecture",
    "vpc_id", "availability_zone", "region", "worker_roster_revision",
    "worker_roster_sha256", "identity_attestation_sha256",
    "registration_attestation_sha256", "route_evidence_sha256",
    "scratch_volume_id", "scratch_mountpoint", "scratch_filesystem_uuid",
    "scratch_mount_evidence_sha256", "plugin_abi", "plugin_abi_sha256",
    "kernel_digest_sha256", "network_path_kind",
)


def _parse_utc(value: Any, name: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name}_missing")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"{name}_invalid") from exc
    if parsed.tzinfo is None:
        raise ValueError(f"{name}_timezone_missing")
    return parsed.astimezone(timezone.utc)


def plan_dispatch_with_stable_resource_window(
    first_workers: Sequence[Mapping[str, Any]],
    second_workers: Sequence[Mapping[str, Any]],
    tasks: Sequence[Mapping[str, Any]],
    policy: Mapping[str, Any],
    first_sample_at_utc: str,
    second_sample_at_utc: str,
    *,
    now: datetime | None = None,
    min_interval_seconds: float = 5.0,
    max_interval_seconds: float = 15.0,
    current_running_jobs: int = 0,
) -> dict[str, Any]:
    """Require two fresh, independently hashed, admissible samples per X24.

    Identity, route, persistent-scratch, ABI, and kernel bindings must remain
    identical across the window. Resource measurements may vary, but each
    sample must independently pass evaluate_worker. The latest sample is then
    passed to the existing pure plan_dispatch function.
    """
    try:
        first_at = _parse_utc(first_sample_at_utc, "first_sample_time")
        second_at = _parse_utc(second_sample_at_utc, "second_sample_time")
    except ValueError as exc:
        return {"dispatch_allowed": False, "reason": str(exc), "assignments": [], "decisions": [], "stability_window": {"passed": False}}

    current = now or datetime.now(timezone.utc)
    if not isinstance(current, datetime) or current.tzinfo is None:
        return {"dispatch_allowed": False, "reason": "now_timezone_missing", "assignments": [], "decisions": [], "stability_window": {"passed": False}}
    current = current.astimezone(timezone.utc)

    try:
        if isinstance(min_interval_seconds, bool) or isinstance(max_interval_seconds, bool):
            raise ValueError
        minimum = float(min_interval_seconds)
        maximum = float(max_interval_seconds)
        if not (math.isfinite(minimum) and math.isfinite(maximum) and 0 < minimum < maximum):
            raise ValueError
    except (TypeError, ValueError, OverflowError):
        return {"dispatch_allowed": False, "reason": "stability_interval_policy_invalid", "assignments": [], "decisions": [], "stability_window": {"passed": False}}

    gap = (second_at - first_at).total_seconds()
    if gap < minimum or gap > maximum:
        return {"dispatch_allowed": False, "reason": "stability_sample_interval_out_of_range", "assignments": [], "decisions": [], "stability_window": {"passed": False, "sample_gap_seconds": gap}}

    if first_at > current or second_at > current:
        return {"dispatch_allowed": False, "reason": "stability_sample_from_future", "assignments": [], "decisions": [], "stability_window": {"passed": False, "sample_gap_seconds": gap}}

    max_age = policy.get("max_telemetry_age_seconds") if isinstance(policy, Mapping) else None
    if (isinstance(max_age, bool) or not isinstance(max_age, (int, float))
            or not math.isfinite(float(max_age)) or max_age <= 0):
        return {"dispatch_allowed": False, "reason": "stability_telemetry_age_policy_invalid", "assignments": [], "decisions": [], "stability_window": {"passed": False}}
    first_age = (current - first_at).total_seconds()
    second_age = (current - second_at).total_seconds()
    if first_age > max_age or second_age > max_age:
        return {"dispatch_allowed": False, "reason": "stability_sample_stale", "assignments": [], "decisions": [], "stability_window": {"passed": False, "first_age_seconds": first_age, "second_age_seconds": second_age}}

    def index_workers(rows):
        if not isinstance(rows, (list, tuple)):
            return None
        indexed = {}
        for row in rows:
            if not isinstance(row, Mapping):
                return None
            worker_id = row.get("worker_id")
            if not isinstance(worker_id, str) or not worker_id.strip() or worker_id in indexed:
                return None
            indexed[worker_id] = row
        return indexed

    first = index_workers(first_workers)
    second = index_workers(second_workers)
    if first is None or second is None or set(first) != set(second):
        return {"dispatch_allowed": False, "reason": "stability_worker_roster_mismatch", "assignments": [], "decisions": [], "stability_window": {"passed": False}}

    expected_ids = policy.get("required_worker_ids") if isinstance(policy, Mapping) else None
    if not isinstance(expected_ids, (list, tuple)) or len(expected_ids) != 4 or set(expected_ids) != set(first):
        return {"dispatch_allowed": False, "reason": "stability_window_requires_exact_four_worker_roster", "assignments": [], "decisions": [], "stability_window": {"passed": False}}

    failures: list[str] = []
    for worker_id in sorted(first):
        before, after = first[worker_id], second[worker_id]
        for field in _STABLE_IDENTITY_FIELDS:
            if before.get(field) != after.get(field):
                failures.append(f"{worker_id}:stability_identity_changed:{field}")
        first_hash = before.get("telemetry_snapshot_sha256")
        second_hash = after.get("telemetry_snapshot_sha256")
        if not isinstance(first_hash, str) or len(first_hash) != 64 or first_hash == second_hash:
            failures.append(f"{worker_id}:telemetry_snapshot_not_independent")
        for label, sample in (("first", before), ("second", after)):
            decision = evaluate_worker(sample, policy)
            if not decision.admitted:
                failures.extend(f"{worker_id}:{label}:{reason}" for reason in decision.reasons)

    if failures:
        return {"dispatch_allowed": False, "reason": "resource_stability_window_not_admitted", "assignments": [], "decisions": [], "stability_window": {"passed": False, "sample_gap_seconds": gap, "reason_codes": sorted(set(failures))}}

    result = plan_dispatch(list(second.values()), tasks, policy, current_running_jobs=current_running_jobs)
    result["stability_window"] = {
        "passed": True,
        "sample_gap_seconds": gap,
        "first_age_seconds": first_age,
        "second_age_seconds": second_age,
        "worker_count": len(second),
        "independent_snapshot_hashes": True,
        "identity_bindings_stable": True,
        "dispatch_is_planned_only": True,
    }
    return result
