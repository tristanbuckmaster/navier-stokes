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
(default /, the cgroup mount root) by intersecting that cgroup's effective
cpuset with the collecting thread's `sched_getaffinity(0)` mask, then capping
the resulting count by every ancestor `cpu.max` quota. The CPU identities are
intersected, not just the two counts. Missing affinity or an empty intersection
fails closed. If the cpuset controller file is absent, affinity supplies the
CPU set and ancestor quotas still apply. The path must come from trusted
control-plane configuration, never worker-controlled JSON.

This is the collecting thread's execution capacity. The trusted launcher must
sample in the intended task execution context, use the task's actual cgroup,
and enforce its final affinity and resource limits. A broad collector mask
does not establish the capacity of a separately pinned child, and a thread's
mask does not describe every thread in an existing multithreaded process.
This snapshot neither reserves CPUs nor proves that their capacity is idle;
the independent host pressure checks and lease requirements remain necessary.

| Signal | Conservative limit |
| --- | ---: |
| CPU PSI some | at most 10% |
| I/O PSI some | at most 5% |
| I/O PSI full | at most 1% |
| Memory PSI some | at most 5% |
| Memory PSI full | at most 1% |
| One-minute load / effective CPU | at most 1.0 |
| Instantaneous runnable tasks / effective CPU | at most 1.0 |
| Visible Git-family processes | at most 8 |
| D-state process count | at most 2 |
| Snapshot age at trusted receiver | at most 30 seconds |

For each PSI row, the check uses the maximum of avg10, avg60 and avg300, not
just the shortest window. The CPU pressure file is required to contain some;
I/O and memory pressure files must contain both some and full. Missing,
malformed, non-finite, out-of-range or incomplete readings deny the snapshot.

The `/proc/loadavg` runnable/total field counts kernel scheduling entities,
including threads. The instantaneous runnable count catches short process
bursts that have not yet materially affected one-minute load or PSI averages.
It is checked against effective CPU capacity independently of averaged load.

One bounded `/proc/<pid>/stat` census collects process and D-state counts and
the number of visible process names equal to `git` or beginning with `git-`.
The Git ceiling of eight is a conservative admission policy, not a Linux or
Git limit and not proof that a recursion bug exists. It covers common helpers
and conservatively denies new work during Git fanout, including sleeping
helpers that are not contributing to instantaneous runnable load.

The census inspects at most 8192 numeric process entries and reads at most
4096 bytes from each `stat` file. It never reads command lines or environments.
Permission failures, malformed records and a scan exceeding its budget mark
the census incomplete and deny admission. Processes that exit between `/proc`
enumeration and reading their `stat` file are ignored as normal races. Counts
from incomplete scans are lower bounds, never evidence that a host is idle.
The collector must run in the host PID namespace with sufficient procfs
visibility; a passing name-based census cannot authenticate processes or
detect hidden/renamed processes.

Snapshot schema **2** requires the instantaneous counts and process census.
Schema 1 snapshots are denied, even if their older PSI/load fields pass.
Upgrade by recollecting both snapshots with the current trusted collector;
changing the version number or supplying synthetic missing fields is not a
valid upgrade. Existing public function names are unchanged. This is an
intentional fail-closed telemetry-schema transition, not live fleet rollout.

## Stable sampling

assess_snapshot_pair requires two independently serialized snapshots:
- both pass all resource limits;
- both have the same boot ID and effective CPU count;
- the second monotonic timestamp is 5–15 seconds after the first;
- their canonical SHA-256 digests differ;
- the trusted receiver supplies a fresh age for each snapshot.

Monotonic timestamps are comparable only within the same host boot. The
collector records its monotonic timestamp before the first acquisition.
A slow census therefore ages the early load/PSI readings conservatively;
the collector must never refresh the timestamp after finishing the scan.
The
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
The additional process-burst regressions run with:

    python3 -B -m unittest moana.tests.test_resource_process_pressure -v

The CPU-affinity regressions run with:

    python3 -B -m unittest moana.tests.test_resource_cpu_affinity -v

## Linux interface references

- [Linux procfs documentation](https://docs.kernel.org/filesystems/proc.html)
  specifies the load averages, runnable/total counts and per-process `stat`
  interface.
- [Linux pressure stall documentation](https://docs.kernel.org/accounting/psi.html)
  distinguishes averaged stall percentages from accumulated stall time and
  notes that short spikes may not significantly affect the averages.
- [Linux cgroup-v2 documentation](https://docs.kernel.org/admin-guide/cgroup-v2.html)
  specifies `cpuset.cpus.effective` and ancestor CPU quota constraints.
- [Linux sched_setaffinity/sched_getaffinity manual](https://man7.org/linux/man-pages/man2/sched_setaffinity.2.html)
  describes per-thread affinity and its interaction with cpuset restrictions.
