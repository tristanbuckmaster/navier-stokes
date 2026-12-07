"""Fail-closed Linux pressure preflight for Moana.

This module samples Linux PSI/load/D-state telemetry and can add a second,
independent pressure gate to the existing schema preflight. It never
authenticates a worker, verifies a route, acquires a lease, or authorizes
dispatch. A trusted control plane must authenticate and bind every snapshot.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import time
from pathlib import Path
from typing import Any

AVG_KEYS = ("avg10", "avg60", "avg300")
DEFAULT_POLICY: dict[str, float | int] = {
    "cpu_some_pct_max": 10.0,
    "io_some_pct_max": 5.0,
    "io_full_pct_max": 1.0,
    "memory_some_pct_max": 5.0,
    "memory_full_pct_max": 1.0,
    "load_per_cpu_max": 1.0,
    "d_state_process_count_max": 2,
    "snapshot_age_sec_max": 30.0,
}
_STABLE_GAP_MIN_SEC = 5.0
_STABLE_GAP_MAX_SEC = 15.0


def _finite_number(value: Any) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def _strict_int(value: Any, minimum: int = 0) -> bool:
    return type(value) is int and value >= minimum


def _resolved_policy(policy: dict[str, Any] | None) -> dict[str, float | int]:
    result = dict(DEFAULT_POLICY)
    if policy is None:
        return result
    if not isinstance(policy, dict):
        raise ValueError("pressure policy must be an object")
    for key, value in policy.items():
        if key not in DEFAULT_POLICY:
            raise ValueError(f"unknown pressure policy field: {key}")
        ceiling = DEFAULT_POLICY[key]
        if key == "d_state_process_count_max":
            if type(value) is not int or not 0 <= value <= int(ceiling):
                raise ValueError(f"{key} must be an integer in [0, {ceiling}]")
        else:
            if not _finite_number(value) or not 0 <= float(value) <= float(ceiling):
                raise ValueError(f"{key} must be finite and no greater than {ceiling}")
        result[key] = value
    return result


def parse_psi_text(text: str, *, require_full: bool = False) -> dict[str, dict[str, float | int]]:
    """Parse one Linux /proc/pressure file without accepting partial rows."""
    if not isinstance(text, str):
        raise ValueError("PSI input must be text")
    rows: dict[str, dict[str, float | int]] = {}
    for raw in text.splitlines():
        tokens = raw.split()
        if not tokens:
            continue
        kind = tokens[0]
        if kind not in ("some", "full") or kind in rows:
            raise ValueError("unknown or duplicate PSI row")
        row: dict[str, float | int] = {}
        for token in tokens[1:]:
            key, sep, raw_value = token.partition("=")
            if not sep or key in row:
                raise ValueError("malformed or duplicate PSI field")
            if key == "total":
                try:
                    value = int(raw_value)
                except ValueError as exc:
                    raise ValueError("PSI total must be a nonnegative integer") from exc
                if value < 0:
                    raise ValueError("PSI total must be nonnegative")
            else:
                try:
                    value = float(raw_value)
                except ValueError as exc:
                    raise ValueError("PSI averages must be finite percentages") from exc
                if not math.isfinite(value) or not 0 <= value <= 100:
                    raise ValueError("PSI averages must be finite percentages")
            row[key] = value
        if set(row) != {*AVG_KEYS, "total"}:
            raise ValueError("PSI row must contain avg10, avg60, avg300, and total")
        rows[kind] = row
    if "some" not in rows or (require_full and "full" not in rows):
        raise ValueError("required PSI row missing")
    return rows


def _count_d_state(proc_root: Path) -> tuple[int, bool]:
    count = 0
    complete = True
    try:
        entries = os.scandir(proc_root)
    except OSError:
        return 0, False
    with entries:
        for entry in entries:
            if not entry.name.isdecimal():
                continue
            try:
                stat = (Path(entry.path) / "stat").read_text(encoding="utf-8")
            except FileNotFoundError:
                # A process can exit between readdir and stat.
                continue
            except OSError:
                complete = False
                continue
            close = stat.rfind(")")
            if close < 0:
                complete = False
                continue
            fields = stat[close + 1 :].split()
            if not fields:
                complete = False
                continue
            if fields[0] == "D":
                count += 1
    return count, complete


def _count_cpu_list(value: str) -> int:
    ranges: list[tuple[int, int]] = []
    for item in value.strip().split(","):
        if not item:
            raise ValueError("empty cpuset CPU range")
        bounds = item.split("-", 1)
        try:
            first = int(bounds[0])
            last = int(bounds[1]) if len(bounds) == 2 else first
        except ValueError as exc:
            raise ValueError("invalid cpuset CPU range") from exc
        if first < 0 or last < first:
            raise ValueError("invalid cpuset CPU range")
        if any(first <= old_last and old_first <= last for old_first, old_last in ranges):
            raise ValueError("overlapping cpuset CPU ranges")
        ranges.append((first, last))
    count = sum(last - first + 1 for first, last in ranges)
    if count <= 0:
        raise ValueError("empty effective cpuset")
    return count


def _effective_cpu_capacity(cgroup_root: Path, cgroup_path: str = "/") -> float:
    """Intersect a trusted cgroup-v2 cpuset with every ancestor CPU quota."""
    if not isinstance(cgroup_path, str) or not cgroup_path.startswith("/"):
        raise ValueError("cgroup path must be absolute")
    root = cgroup_root.resolve()
    current = (root / cgroup_path.lstrip("/")).resolve()
    if current != root and root not in current.parents:
        raise ValueError("cgroup path escapes the cgroup-v2 mount")
    if not current.is_dir():
        raise ValueError("current cgroup-v2 directory is missing")

    cpuset_file = current / "cpuset.cpus.effective"
    if cpuset_file.exists():
        cpuset_count = _count_cpu_list(cpuset_file.read_text(encoding="utf-8"))
    else:
        try:
            cpuset_count = len(os.sched_getaffinity(0))
        except (AttributeError, OSError) as exc:
            raise ValueError("effective cpuset unavailable") from exc
    if cpuset_count <= 0:
        raise ValueError("effective cpuset unavailable")

    capacity = float(cpuset_count)
    node = current
    while True:
        quota_file = node / "cpu.max"
        if quota_file.exists():
            fields = quota_file.read_text(encoding="utf-8").split()
            if len(fields) != 2:
                raise ValueError("malformed cgroup-v2 cpu.max")
            try:
                period = int(fields[1])
            except ValueError as exc:
                raise ValueError("malformed cgroup-v2 CPU period") from exc
            if period <= 0:
                raise ValueError("nonpositive cgroup-v2 CPU period")
            if fields[0] != "max":
                try:
                    quota = int(fields[0])
                except ValueError as exc:
                    raise ValueError("malformed cgroup-v2 CPU quota") from exc
                if quota <= 0:
                    raise ValueError("nonpositive cgroup-v2 CPU quota")
                capacity = min(capacity, quota / period)
        if node == root:
            break
        node = node.parent
    if not math.isfinite(capacity) or capacity <= 0:
        raise ValueError("effective cgroup CPU capacity unavailable")
    return capacity


def sample_local_resources(
    proc_root: str | Path = "/proc",
    *,
    cgroup_root: str | Path = "/sys/fs/cgroup",
    cgroup_path: str = "/",
    monotonic_ns: int | None = None,
) -> dict[str, Any]:
    """Capture one local snapshot; caller must authenticate it before use."""
    root = Path(proc_root)
    boot_id = (root / "sys/kernel/random/boot_id").read_text(encoding="utf-8").strip()
    load_fields = (root / "loadavg").read_text(encoding="utf-8").split()
    if not boot_id or not load_fields:
        raise ValueError("boot identity or load average unavailable")
    try:
        load_1m = float(load_fields[0])
    except ValueError as exc:
        raise ValueError("invalid one-minute load average") from exc
    if not math.isfinite(load_1m) or load_1m < 0:
        raise ValueError("invalid one-minute load average")
    effective_cpu_capacity = _effective_cpu_capacity(Path(cgroup_root), cgroup_path)
    if not _finite_number(effective_cpu_capacity) or float(effective_cpu_capacity) <= 0:
        raise ValueError("effective CPU capacity must be positive and finite")

    cpu = parse_psi_text((root / "pressure/cpu").read_text(encoding="utf-8"))
    io = parse_psi_text((root / "pressure/io").read_text(encoding="utf-8"), require_full=True)
    memory = parse_psi_text((root / "pressure/memory").read_text(encoding="utf-8"), require_full=True)
    d_state_count, scan_complete = _count_d_state(root)
    captured = time.monotonic_ns() if monotonic_ns is None else monotonic_ns
    if not _strict_int(captured, 1):
        raise ValueError("monotonic_ns must be a positive integer")
    return {
        "schema_version": 1,
        "boot_id": boot_id,
        "sampled_monotonic_ns": captured,
        "effective_cpu_capacity": float(effective_cpu_capacity),
        "load_1m": load_1m,
        "d_state_process_count": d_state_count,
        "d_state_scan_complete": scan_complete,
        "psi": {"cpu": cpu, "io": io, "memory": memory},
    }


def _psi_max_avg(snapshot: dict[str, Any], resource: str, row: str) -> float | None:
    psi = snapshot.get("psi")
    if not isinstance(psi, dict) or not isinstance(psi.get(resource), dict):
        return None
    rows = psi[resource]
    values = rows.get(row)
    if not isinstance(values, dict) or set(values) != {*AVG_KEYS, "total"}:
        return None
    averages = [values.get(key) for key in AVG_KEYS]
    if any(not _finite_number(value) or not 0 <= float(value) <= 100 for value in averages):
        return None
    if not _strict_int(values.get("total"), 0):
        return None
    return max(float(value) for value in averages)


def assess_snapshot(
    snapshot: Any,
    *,
    age_sec: Any,
    policy: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Check one snapshot; age_sec must be measured by the trusted receiver."""
    try:
        limits = _resolved_policy(policy)
    except ValueError:
        return {"passed": False, "reasons": ["pressure_policy_invalid"]}
    reasons: list[str] = []
    if not isinstance(snapshot, dict):
        return {"passed": False, "reasons": ["snapshot_missing_or_invalid"]}
    if type(snapshot.get("schema_version")) is not int or snapshot.get("schema_version") != 1:
        reasons.append("snapshot_schema_invalid")
    if not isinstance(snapshot.get("boot_id"), str) or not snapshot["boot_id"].strip():
        reasons.append("snapshot_boot_id_missing")
    if not _strict_int(snapshot.get("sampled_monotonic_ns"), 1):
        reasons.append("snapshot_monotonic_time_invalid")
    cpu_capacity = snapshot.get("effective_cpu_capacity")
    if not _finite_number(cpu_capacity) or float(cpu_capacity) <= 0:
        reasons.append("snapshot_cpu_capacity_invalid")
    load = snapshot.get("load_1m")
    if not _finite_number(load) or float(load) < 0:
        reasons.append("snapshot_load_invalid")
    elif _finite_number(cpu_capacity) and float(cpu_capacity) > 0:
        if float(load) / float(cpu_capacity) > float(limits["load_per_cpu_max"]):
            reasons.append("load_per_cpu_exceeded")
    if not _strict_int(snapshot.get("d_state_process_count"), 0):
        reasons.append("d_state_count_invalid")
    elif snapshot["d_state_process_count"] > int(limits["d_state_process_count_max"]):
        reasons.append("d_state_process_count_exceeded")
    if snapshot.get("d_state_scan_complete") is not True:
        reasons.append("d_state_scan_incomplete")

    age_ok = _finite_number(age_sec) and 0 <= float(age_sec) <= float(limits["snapshot_age_sec_max"])
    if not age_ok:
        reasons.append("snapshot_age_unknown_or_stale")

    checks = (
        ("cpu", "some", "cpu_some_pct_max"),
        ("io", "some", "io_some_pct_max"),
        ("io", "full", "io_full_pct_max"),
        ("memory", "some", "memory_some_pct_max"),
        ("memory", "full", "memory_full_pct_max"),
    )
    for resource, row, limit_key in checks:
        value = _psi_max_avg(snapshot, resource, row)
        if value is None:
            reasons.append(f"{resource}_{row}_psi_missing_or_invalid")
        elif value > float(limits[limit_key]):
            reasons.append(f"{resource}_{row}_psi_exceeded")
    return {"passed": not reasons, "reasons": sorted(set(reasons))}


def _snapshot_digest(snapshot: Any) -> str | None:
    try:
        encoded = json.dumps(snapshot, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    except (TypeError, ValueError):
        return None
    return hashlib.sha256(encoded).hexdigest()


def assess_snapshot_pair(
    first: Any,
    second: Any,
    *,
    first_age_sec: Any,
    second_age_sec: Any,
    policy: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Require two passing, distinct samples from the same boot 5–15s apart."""
    first_report = assess_snapshot(first, age_sec=first_age_sec, policy=policy)
    second_report = assess_snapshot(second, age_sec=second_age_sec, policy=policy)
    reasons = [f"first:{item}" for item in first_report["reasons"]]
    reasons.extend(f"second:{item}" for item in second_report["reasons"])
    if isinstance(first, dict) and isinstance(second, dict):
        if first.get("boot_id") != second.get("boot_id"):
            reasons.append("snapshot_pair_boot_id_mismatch")
        if first.get("effective_cpu_capacity") != second.get("effective_cpu_capacity"):
            reasons.append("snapshot_pair_cpu_capacity_mismatch")
        t1, t2 = first.get("sampled_monotonic_ns"), second.get("sampled_monotonic_ns")
        if _strict_int(t1, 1) and _strict_int(t2, 1):
            gap = (t2 - t1) / 1_000_000_000
            if not _STABLE_GAP_MIN_SEC <= gap <= _STABLE_GAP_MAX_SEC:
                reasons.append("snapshot_pair_gap_out_of_range")
        else:
            reasons.append("snapshot_pair_monotonic_time_invalid")
        if _snapshot_digest(first) == _snapshot_digest(second):
            reasons.append("snapshot_pair_not_independent")
    else:
        reasons.append("snapshot_pair_missing_or_invalid")
    return {
        "passed": not reasons,
        "reasons": sorted(set(reasons)),
        "first": first_report,
        "second": second_report,
    }


def gate_preflight_report(
    base_report: Any,
    snapshots: Any,
    *,
    policy: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Add a pressure gate to a schema preflight; dispatch remains impossible."""
    if not isinstance(base_report, dict):
        base_report = {}
    if not isinstance(snapshots, dict):
        snapshots = {}
    hub_payload = snapshots.get("hub")
    if isinstance(hub_payload, dict):
        hub_result = assess_snapshot_pair(
            hub_payload.get("first"), hub_payload.get("second"),
            first_age_sec=hub_payload.get("first_age_sec"),
            second_age_sec=hub_payload.get("second_age_sec"),
            policy=policy,
        )
    else:
        hub_result = {"passed": False, "reasons": ["hub_pressure_snapshots_missing"]}

    eligible_raw = base_report.get("preflight_eligible_workers")
    eligible_valid = (
        isinstance(eligible_raw, list)
        and all(type(slot) is str and bool(slot.strip()) for slot in eligible_raw)
        and len(set(eligible_raw)) == len(eligible_raw)
    )
    eligible = eligible_raw if eligible_valid else []
    minimum_raw = base_report.get("minimum_workers")
    minimum_valid = _strict_int(minimum_raw, 1)
    minimum = minimum_raw if minimum_valid else 1
    blockers_raw = base_report.get("dispatch_blockers", [])
    blockers_valid = isinstance(blockers_raw, list) and all(type(item) is str for item in blockers_raw)

    worker_payloads = snapshots.get("workers")
    if not isinstance(worker_payloads, dict):
        worker_payloads = {}
    pressure_eligible: list[str] = []
    pressure_denied: dict[str, list[str]] = {}
    for slot in eligible:
        payload = worker_payloads.get(slot)
        if not isinstance(payload, dict):
            pressure_denied[slot] = ["worker_pressure_snapshots_missing"]
            continue
        result = assess_snapshot_pair(
            payload.get("first"), payload.get("second"),
            first_age_sec=payload.get("first_age_sec"),
            second_age_sec=payload.get("second_age_sec"),
            policy=policy,
        )
        if result["passed"]:
            pressure_eligible.append(slot)
        else:
            pressure_denied[slot] = result["reasons"]

    if not eligible_valid:
        pressure_denied["<manifest>"] = ["preflight_eligible_workers_invalid"]
    if not minimum_valid:
        pressure_denied.setdefault("<manifest>", []).append("minimum_workers_invalid")
    pressure_passed = (
        hub_result["passed"]
        and eligible_valid
        and minimum_valid
        and len(pressure_eligible) >= minimum
    )
    base_valid = (
        base_report.get("preflight_passed") is True
        and eligible_valid
        and minimum_valid
        and blockers_valid
    )
    passed = base_valid and pressure_passed
    blockers = list(blockers_raw) if blockers_valid else ["base_dispatch_blockers_invalid"]
    if not base_valid:
        blockers.append("base_preflight_report_invalid")
    blockers.append("resource_pressure_preflight_only")
    if not passed:
        blockers.append("resource_pressure_gate_failed")
    result = dict(base_report)
    result.update({
        "pressure_preflight_passed": pressure_passed,
        "hub_pressure_reasons": hub_result["reasons"],
        "pressure_eligible_workers": pressure_eligible,
        "pressure_denied_workers": pressure_denied,
        "preflight_passed": passed,
        "minimum_workers_met": passed,
        "admitted_workers": [],
        "admitted_count": 0,
        "dispatch_permitted": False,
        "dispatch_authority": "none",
        "dispatch_blockers": sorted(set(blockers)),
        "status": "preflight_ready_dispatch_blocked" if passed else "preflight_blocked_dispatch_blocked",
    })
    return result
