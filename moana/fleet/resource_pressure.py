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
import re
import time
from fractions import Fraction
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
    "runnable_tasks_per_cpu_max": 1.0,
    "git_process_count_max": 8,
    "d_state_process_count_max": 2,
    "snapshot_age_sec_max": 30.0,
}
_STABLE_GAP_MIN_SEC = 5.0
_STABLE_GAP_MAX_SEC = 15.0
_PROCESS_SCAN_LIMIT = 8192
_PROC_STAT_BYTES_LIMIT = 4096
_TASK_COUNT_LIMIT = (1 << 63) - 1
_PROCESS_STATES = frozenset("RSDZTtXxKWPI")
_PSI_TOTAL_LIMIT = (1 << 64) - 1
_PSI_CHECKS = (
    ("cpu", "some", "cpu_some_pct_max"),
    ("io", "some", "io_some_pct_max"),
    ("io", "full", "io_full_pct_max"),
    ("memory", "some", "memory_some_pct_max"),
    ("memory", "full", "memory_full_pct_max"),
)
_CGROUP_RECORD_BYTES_LIMIT = 65536
_MOUNTINFO_BYTES_LIMIT = 1024 * 1024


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
        if key in ("d_state_process_count_max", "git_process_count_max"):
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
                if not 0 <= value <= _PSI_TOTAL_LIMIT:
                    raise ValueError("PSI total must be an unsigned 64-bit integer")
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


def _process_census(proc_root: Path, *, max_processes: int = _PROCESS_SCAN_LIMIT) -> dict[str, Any]:
    """Bounded scan of visible process names/states; never read argv or env.

    Counts are lower bounds if the scan is incomplete. The trusted collector
    must use the host PID namespace with adequate procfs visibility.
    """
    if type(max_processes) is not int or not 1 <= max_processes <= _PROCESS_SCAN_LIMIT:
        raise ValueError("invalid process scan limit")
    d_state_count = git_count = observed_count = visited_count = 0
    complete = True
    truncated = False
    try:
        entries = os.scandir(proc_root)
    except OSError:
        return {"process_count": 0, "git_process_count": 0, "d_state_process_count": 0,
                "process_scan_complete": False, "process_scan_truncated": False}
    with entries:
        for entry in entries:
            if not entry.name.isdecimal():
                continue
            visited_count += 1
            if visited_count > max_processes:
                complete = False
                truncated = True
                break
            try:
                with (Path(entry.path) / "stat").open("rb") as stream:
                    raw = stream.read(_PROC_STAT_BYTES_LIMIT + 1)
                if len(raw) > _PROC_STAT_BYTES_LIMIT:
                    complete = False
                    continue
                # Linux comm is not necessarily UTF-8. Surrogate escape keeps
                # arbitrary names from aborting an otherwise valid census.
                stat = raw.decode("utf-8", errors="surrogateescape")
            except FileNotFoundError:
                # A process can exit between readdir and stat.
                continue
            except OSError:
                complete = False
                continue
            opening = stat.find("(")
            close = stat.rfind(")")
            pid = stat[:opening].strip() if opening > 0 else ""
            if not pid.isdecimal() or int(pid) != int(entry.name) or close <= opening:
                complete = False
                continue
            fields = stat[close + 1 :].split()
            if len(fields) < 2 or fields[0] not in _PROCESS_STATES or not fields[1].isdecimal():
                complete = False
                continue
            observed_count += 1
            comm = stat[opening + 1 : close]
            # Include truncated kernel task names such as git-remote-http.
            # This is a conservative name-based signal, not executable identity.
            if comm == "git" or comm.startswith("git-"):
                git_count += 1
            if fields[0] == "D":
                d_state_count += 1
    return {
        "process_count": observed_count,
        "git_process_count": git_count,
        "d_state_process_count": d_state_count,
        "process_scan_complete": complete,
        "process_scan_truncated": truncated,
    }


def _parse_loadavg(text: str) -> tuple[float, int, int]:
    """Read both averaged load and instantaneous scheduling-entity counts."""
    fields = text.split()
    if len(fields) != 5:
        raise ValueError("incomplete load average record")
    try:
        averages = [float(value) for value in fields[:3]]
    except ValueError as exc:
        raise ValueError("invalid load averages") from exc
    if any(not math.isfinite(value) or value < 0 for value in averages):
        raise ValueError("invalid load averages")
    counts = fields[3].split("/")
    if (len(counts) != 2 or any(not value.isdecimal() for value in counts)
            or not fields[4].isdecimal()):
        raise ValueError("invalid instantaneous task counts")
    runnable, total = map(int, counts)
    if total < 1 or runnable > total or total > _TASK_COUNT_LIMIT:
        raise ValueError("inconsistent instantaneous task counts")
    return averages[0], runnable, total


def _cpu_list_ranges(value: str) -> list[tuple[int, int]]:
    """Parse disjoint ranges without expanding potentially large CPU IDs."""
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
    return ranges


def _count_cpu_list(value: str) -> int:
    return sum(last - first + 1 for first, last in _cpu_list_ranges(value))


def _bounded_proc_text(path: Path, maximum: int) -> str:
    try:
        with path.open("rb") as stream:
            raw = stream.read(maximum + 1)
        if len(raw) > maximum:
            raise ValueError("cgroup discovery record exceeds its read budget")
        return raw.decode("utf-8")
    except (OSError, UnicodeError) as exc:
        raise ValueError("calling-thread cgroup discovery unavailable") from exc


def _mountinfo_path(value: str) -> str:
    # These are the kernel's mountinfo field escapes. Decode once: a literal
    # backslash followed by 040 must not become a space on a second pass.
    if re.search(r"\\(?!040|011|012|134)", value):
        raise ValueError("invalid mountinfo path escape")
    for source, replacement in ((r"\040", " "), (r"\011", "\t"),
                                (r"\012", "\n"), (r"\134", "\\")):
        value = value.replace(source, replacement)
    return value


def _discover_cgroup_path(proc_root: Path, cgroup_root: Path) -> str:
    """Find the collecting thread's v2 cgroup under a complete visible mount.

    The trusted collector must run in the host PID/cgroup namespaces. A
    namespace-relative '/' cannot establish visibility of host ancestors.
    Subtree mounts are rejected because ancestor quotas would be hidden.
    """
    membership = _bounded_proc_text(
        proc_root / "thread-self/cgroup", _CGROUP_RECORD_BYTES_LIMIT
    )
    unified: list[str] = []
    for line in membership.splitlines():
        fields = line.split(":", 2)
        if (len(fields) != 3 or not fields[0].isascii()
                or not fields[0].isdecimal() or not fields[2].startswith("/")):
            raise ValueError("malformed calling-thread cgroup membership")
        if fields[0] == "0":
            if fields[1]:
                raise ValueError("malformed unified cgroup membership")
            unified.append(fields[2])
    if len(unified) != 1:
        raise ValueError("exactly one calling-thread cgroup-v2 membership is required")
    current = unified[0]
    if ("\x00" in current or (current != "/" and any(
            part in ("", ".", "..") for part in current.split("/")[1:]))):
        raise ValueError("calling-thread cgroup path is not canonical")

    mountinfo = _bounded_proc_text(
        proc_root / "thread-self/mountinfo", _MOUNTINFO_BYTES_LIMIT
    )
    target = str(cgroup_root.resolve())
    matches: list[tuple[str, str]] = []
    for line in mountinfo.splitlines():
        left, separator, right = line.partition(" - ")
        before, after = left.split(), right.split()
        if not separator or len(before) < 6 or len(after) < 3:
            raise ValueError("malformed calling-thread mountinfo")
        if _mountinfo_path(before[4]) == target:
            matches.append((_mountinfo_path(before[3]), after[0]))
    if len(matches) != 1 or matches[0][1] != "cgroup2":
        raise ValueError("cgroup-v2 mount is missing, ambiguous, or hidden")
    if matches[0][0] != "/":
        raise ValueError("cgroup subtree mount hides ancestor CPU quotas")
    return current


def _effective_cpu_capacity(cgroup_root: Path, cgroup_path: str = "/") -> float:
    """Intersect caller affinity, trusted cpuset, and ancestor CPU quotas.

    Affinity describes this collecting thread, not an arbitrary future task.
    The trusted launcher must collect in the task's intended execution context
    and separately enforce its affinity and cgroup limits at launch.
    """
    if not isinstance(cgroup_path, str) or not cgroup_path.startswith("/"):
        raise ValueError("cgroup path must be absolute")
    root = cgroup_root.resolve()
    current = (root / cgroup_path.lstrip("/")).resolve()
    if current != root and root not in current.parents:
        raise ValueError("cgroup path escapes the cgroup-v2 mount")
    if not current.is_dir():
        raise ValueError("current cgroup-v2 directory is missing")

    try:
        affinity = os.sched_getaffinity(0)
    except (AttributeError, OSError) as exc:
        raise ValueError("calling-thread CPU affinity unavailable") from exc
    if (not isinstance(affinity, (set, frozenset)) or not affinity
            or any(type(cpu) is not int or cpu < 0 for cpu in affinity)):
        raise ValueError("calling-thread CPU affinity invalid")

    cpuset_file = current / "cpuset.cpus.effective"
    if cpuset_file.exists():
        ranges = _cpu_list_ranges(cpuset_file.read_text(encoding="utf-8"))
        cpuset_count = sum(
            any(first <= cpu <= last for first, last in ranges)
            for cpu in affinity
        )
    else:
        cpuset_count = len(affinity)
    if cpuset_count <= 0:
        raise ValueError("calling-thread affinity and effective cpuset are disjoint")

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
    cgroup_path: str | None = None,
    monotonic_ns: int | None = None,
) -> dict[str, Any]:
    """Capture local pressure using the calling thread's cgroup by default.

    An explicit cgroup_path is a trusted launcher/fixture override relative
    to cgroup_root, not a field to accept from worker-controlled JSON.
    """
    # Date the snapshot from its earliest acquisition, not completion. A
    # slow /proc census must not make already-stale load/PSI appear fresh.
    captured = time.monotonic_ns() if monotonic_ns is None else monotonic_ns
    if not _strict_int(captured, 1):
        raise ValueError("monotonic_ns must be a positive integer")
    root = Path(proc_root)
    boot_id = (root / "sys/kernel/random/boot_id").read_text(encoding="utf-8").strip()
    if not boot_id:
        raise ValueError("boot identity unavailable")
    load_1m, runnable, total_tasks = _parse_loadavg((root / "loadavg").read_text(encoding="utf-8"))
    discovered = cgroup_path is None
    if discovered:
        cgroup_path = _discover_cgroup_path(root, Path(cgroup_root))
    effective_cpu_capacity = _effective_cpu_capacity(Path(cgroup_root), cgroup_path)
    if not _finite_number(effective_cpu_capacity) or float(effective_cpu_capacity) <= 0:
        raise ValueError("effective CPU capacity must be positive and finite")

    # A caller-supplied initial timestamp never replaces the actual clocks
    # around reads. Tests may patch the clock itself, not fabricate brackets.
    clock = time.monotonic_ns
    psi: dict[str, Any] = {}
    windows: dict[str, Any] = {}
    for resource in ("cpu", "io", "memory"):
        started = clock()
        raw = (root / f"pressure/{resource}").read_text(encoding="utf-8")
        finished = clock()
        windows[resource] = {"started": started, "finished": finished}
        psi[resource] = parse_psi_text(raw, require_full=resource != "cpu")
    census = _process_census(root)
    if discovered and _discover_cgroup_path(root, Path(cgroup_root)) != cgroup_path:
        raise ValueError("calling-thread cgroup changed during resource collection")
    completed = clock()
    return {
        "schema_version": 3,
        "boot_id": boot_id,
        "sampled_monotonic_ns": captured,
        "sample_completed_monotonic_ns": completed,
        "psi_read_windows_ns": windows,
        "effective_cpu_capacity": float(effective_cpu_capacity),
        "load_1m": load_1m,
        "runnable_tasks": runnable,
        "total_tasks": total_tasks,
        **census,
        "d_state_scan_complete": census["process_scan_complete"],
        "psi": psi,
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
    if (not _strict_int(values.get("total"), 0)
            or values["total"] > _PSI_TOTAL_LIMIT):
        return None
    return max(float(value) for value in averages)


def _psi_read_window(snapshot: dict[str, Any], resource: str) -> tuple[int, int] | None:
    """Validate one read bracket against the complete acquisition interval."""
    captured = snapshot.get("sampled_monotonic_ns")
    completed = snapshot.get("sample_completed_monotonic_ns")
    windows = snapshot.get("psi_read_windows_ns")
    if (not _strict_int(captured, 1) or not _strict_int(completed, 1)
            or completed < captured or not isinstance(windows, dict)):
        return None
    window = windows.get(resource)
    if not isinstance(window, dict) or set(window) != {"started", "finished"}:
        return None
    start, finish = window["started"], window["finished"]
    if (not _strict_int(start, 1) or not _strict_int(finish, 1)
            or not captured <= start <= finish <= completed):
        return None
    return start, finish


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
    if type(snapshot.get("schema_version")) is not int or snapshot.get("schema_version") != 3:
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
    runnable, total_tasks = snapshot.get("runnable_tasks"), snapshot.get("total_tasks")
    if (not _strict_int(runnable, 0) or not _strict_int(total_tasks, 1)
            or runnable > total_tasks or total_tasks > _TASK_COUNT_LIMIT):
        reasons.append("instantaneous_task_counts_invalid")
    elif _finite_number(cpu_capacity) and float(cpu_capacity) > 0:
        if runnable / float(cpu_capacity) > float(limits["runnable_tasks_per_cpu_max"]):
            reasons.append("runnable_tasks_per_cpu_exceeded")
    process_count, git_count = snapshot.get("process_count"), snapshot.get("git_process_count")
    if (not _strict_int(process_count, 1) or process_count > _PROCESS_SCAN_LIMIT
            or not _strict_int(git_count, 0) or git_count > process_count):
        reasons.append("process_census_counts_invalid")
    elif git_count > int(limits["git_process_count_max"]):
        reasons.append("git_process_count_exceeded")
    if snapshot.get("process_scan_complete") is not True:
        reasons.append("process_scan_incomplete")
    if snapshot.get("process_scan_truncated") is not False:
        reasons.append("process_scan_truncated_or_unknown")
    if not _strict_int(snapshot.get("d_state_process_count"), 0):
        reasons.append("d_state_count_invalid")
    elif _strict_int(process_count, 0) and snapshot["d_state_process_count"] > process_count:
        reasons.append("d_state_count_exceeds_census")
    elif snapshot["d_state_process_count"] > int(limits["d_state_process_count_max"]):
        reasons.append("d_state_process_count_exceeded")
    if snapshot.get("d_state_scan_complete") is not True:
        reasons.append("d_state_scan_incomplete")

    age_ok = _finite_number(age_sec) and 0 <= float(age_sec) <= float(limits["snapshot_age_sec_max"])
    if not age_ok:
        reasons.append("snapshot_age_unknown_or_stale")
    captured = snapshot.get("sampled_monotonic_ns")
    completed = snapshot.get("sample_completed_monotonic_ns")
    if (not _strict_int(captured, 1) or not _strict_int(completed, 1)
            or completed < captured):
        reasons.append("snapshot_acquisition_interval_invalid")
    elif age_ok and Fraction(completed - captured, 1_000_000_000) > Fraction(age_sec):
        reasons.append("snapshot_acquisition_exceeds_age")
    for resource in ("cpu", "io", "memory"):
        if _psi_read_window(snapshot, resource) is None:
            reasons.append(f"{resource}_psi_read_window_invalid")

    for resource, row, limit_key in _PSI_CHECKS:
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
            gap_ns = t2 - t1
            if not (_STABLE_GAP_MIN_SEC * 1_000_000_000
                    <= gap_ns <= _STABLE_GAP_MAX_SEC * 1_000_000_000):
                reasons.append("snapshot_pair_gap_out_of_range")
        else:
            reasons.append("snapshot_pair_monotonic_time_invalid")
        # Kernel PSI totals are cumulative microseconds. Lagging averages
        # alone can hide a recent burst. Bound the actual rate from above:
        # the elapsed read time is at least second.start - first.finish.
        # Exact cross multiplication avoids binary64 loss for large totals.
        try:
            limits = _resolved_policy(policy)
        except ValueError:
            limits = None
        for resource, row, limit_key in _PSI_CHECKS:
            first_window = _psi_read_window(first, resource)
            second_window = _psi_read_window(second, resource)
            if first_window is None or second_window is None or limits is None:
                continue  # The single-snapshot reports already deny these.
            separation_ns = second_window[0] - first_window[1]
            if separation_ns <= 0:
                reasons.append(f"{resource}_psi_read_windows_overlap")
                continue
            if (_psi_max_avg(first, resource, row) is None
                    or _psi_max_avg(second, resource, row) is None):
                continue
            delta_us = (second["psi"][resource][row]["total"]
                        - first["psi"][resource][row]["total"])
            if delta_us < 0:
                reasons.append(f"{resource}_{row}_psi_counter_decreased")
                continue
            # psi_show floors cumulative nanoseconds to microseconds.
            # Differencing two floors can lose up to 999 ns of stall time.
            # Keep that uncertainty on the upper side, including d == 0.
            stall_upper_ns = delta_us * 1000 + 999
            if stall_upper_ns * 100 > Fraction(limits[limit_key]) * separation_ns:
                reasons.append(f"{resource}_{row}_psi_interval_exceeded")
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
