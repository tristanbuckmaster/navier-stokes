# Moana Linux resource-pressure preflight

## Purpose

This module adds a conservative, fail-closed pressure check alongside the
existing pinned-roster, storage, route-receipt and lease requirements. It is
intended to prevent a nominally available machine from receiving work while
Linux reports sustained CPU, I/O or memory stalls, excessive runnable load, or
a large number of tasks blocked in uninterruptible I/O.

The module is a preflight library only. It does not authenticate a worker,
verify a VPC route, acquire a lease, obtain operator approval, launch a task or
authorize dispatch. A passing report must never be treated as a dispatch token.

## Signals and default limits

The collector samples Linux /proc/pressure/{cpu,io,memory}, /proc/loadavg,
the effective CPU capacity, the boot ID and process states under /proc.
Effective capacity is computed for a caller-selected absolute cgroup path
(default /, the cgroup mount root) as the intersection of that cgroup's
effective cpuset and every ancestor cpu.max quota. The path must come from
trusted control-plane configuration, never worker-controlled JSON.

| Signal | Conservative limit |
| --- | ---: |
| CPU PSI some | at most 10% |
| I/O PSI some | at most 5% |
| I/O PSI full | at most 1% |
| Memory PSI some | at most 5% |
| Memory PSI full | at most 1% |
| One-minute load / effective CPU | at most 1.0 |
| D-state process count | at most 2 |
| Snapshot age at trusted receiver | at most 30 seconds |

For each PSI row, the check uses the maximum of avg10, avg60 and avg300, not
just the shortest window. The CPU pressure file is required to contain some;
I/O and memory pressure files must contain both some and full. Missing,
malformed, non-finite, out-of-range or incomplete readings deny the snapshot.

A D-state scan that cannot inspect every process is incomplete and therefore
denied. Processes that exit between /proc enumeration and reading their stat
file are ignored as normal races.

## Stable sampling

assess_snapshot_pair requires two independently serialized snapshots:
- both pass all resource limits;
- both have the same boot ID and effective CPU count;
- the second monotonic timestamp is 5–15 seconds after the first;
- their canonical SHA-256 digests differ;
- the trusted receiver supplies a fresh age for each snapshot.

Monotonic timestamps are comparable only within the same host boot. The
age_sec arguments must be computed by the trusted receiver/collector path;
they must not be copied from worker-controlled JSON. The digest detects
identical payload replay but does not authenticate the sender.

## Integration boundary

A trusted X48 controller may collect local snapshots with
sample_local_resources() and obtain worker snapshots only through the
already authenticated worker channel. It can then pass the existing
moana.fleet.admission.evaluate_manifest() report and a per-node pair map to
gate_preflight_report().

The returned preflight_passed flag is true only when the original schema
preflight passes, the hub pressure pair passes, and enough already-eligible
workers pass the pressure pair. The result always preserves:
- dispatch_permitted = false;
- dispatch_authority = none;
- admitted_workers = [].

The trusted control plane must still authenticate the physical device and
pinned role, verify same-VPC or explicitly approved private cross-VPC routing,
bind the task manifest and code/input digests, verify signed/fenced leases,
enforce cgroup limits, and obtain operator approval before any scheduler
dispatch. No public Git transfer or artifact copy is enabled by this module.

## Validation

Run:

    python3 -B -m unittest moana.tests.test_resource_pressure -v
    python3 -B -O -m unittest moana.tests.test_resource_pressure -v
    python3 -B -OO -m unittest moana.tests.test_resource_pressure -v

Tests cover strict PSI parsing, synthetic /proc collection, resource
thresholds, stale/incomplete telemetry, policy non-relaxation, stable sample
pairs, and the invariant that preflight never authorizes dispatch.
