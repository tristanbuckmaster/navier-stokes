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
By default the collector discovers the calling thread's unified membership
from `/proc/thread-self/cgroup` and verifies the configured cgroup root against
that thread's `mountinfo`. It never assumes the thread belongs to the mount
root. Missing or ambiguous v2 membership, noncanonical paths, inaccessible
records, the wrong filesystem, stacked mounts at that path, and subtree
mounts with hidden ancestor quotas fail closed. Discovery reads at most 64 KiB
of membership and 1 MiB of mount information. It repeats discovery after the
census and rejects a membership change during collection.

Effective capacity is computed by intersecting the discovered cgroup's effective
cpuset with the collecting thread's `sched_getaffinity(0)` mask, then capping
the resulting count by every ancestor `cpu.max` quota. The CPU identities are
intersected, not just the two counts. Missing affinity or an empty intersection
fails closed. If the cpuset controller file is absent, affinity supplies the
CPU set and ancestor quotas still apply. A trusted launcher or test fixture may
still supply an explicit absolute `cgroup_path` relative to `cgroup_root`;
that override bypasses discovery and must name the intended execution cgroup
with its complete ancestor hierarchy visible. It must never come from
worker-controlled JSON. Explicit `/` is appropriate only when the intended
task actually runs in that root cgroup.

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
The collector must run in the host PID and cgroup namespaces with sufficient
procfs/cgroupfs visibility. A namespace-relative `/` does not prove that
quotas outside that namespace are visible. Host context is a trusted
deployment prerequisite, not something this parser authenticates. A passing
name-based census cannot authenticate processes or detect hidden/renamed
processes. A trusted launcher must stabilize and enforce cgroup configuration
through collection and launch; separate procfs reads are not an atomic kernel
snapshot.

Snapshot schema **3** retains the instantaneous counts and process census
and additionally requires `sample_completed_monotonic_ns` and
`psi_read_windows_ns`. The latter maps each of `cpu`, `io`, and `memory` to
integer `started` and `finished` monotonic nanoseconds bracketing the read of
that pressure file. Every bracket must lie inside the initial/completed
acquisition interval. Acquisition must have completed by the receiver's
trusted observation age. Cumulative PSI totals must be unsigned 64-bit
integers; booleans, floats and strings are not accepted as counters.

Schema 1 and 2 snapshots are denied, even when their older fields pass.
Upgrade by deploying the collector and validator together and recollecting
both snapshots. Merely changing the version number or filling in synthetic
missing times is not a valid upgrade. Public function names and parameters
remain unchanged; `monotonic_ns`, when supplied, overrides only the initial
acquisition timestamp, never the actual per-read clocks. This source change
does not deploy the collector or authorize live fleet work.

## Stable sampling

assess_snapshot_pair requires two independently serialized snapshots:
- both pass all resource limits;
- both have the same boot ID and effective CPU count;
- the second monotonic timestamp is 5–15 seconds after the first;
- their canonical SHA-256 digests differ;
- the trusted receiver supplies a fresh age for each snapshot;
- all five required cumulative PSI counters are nondecreasing;
- each pressure-file read bracket strictly precedes its next bracket;
- each counter's conservative interval pressure is within its policy limit.

Monotonic timestamps are comparable only within the same host boot. The
collector records its monotonic timestamp before the first acquisition.
A slow census therefore ages the early load/PSI readings conservatively;
the collector must never refresh the timestamp after finishing the scan.
The
age_sec arguments must be computed by the trusted receiver/collector path;
they must not be copied from worker-controlled JSON. The digest detects
identical payload replay but does not authenticate the sender.

## Short-window pressure from cumulative counters

The kernel's `total` fields count cumulative stall microseconds. They catch
short pressure bursts that can be concealed by the lagging `avg10`, `avg60`
and `avg300` values. All existing average checks remain in force.

For one resource, suppose the first pressure read took place within
`[a1, b1]` and the second within `[a2, b2]`, using the same host's monotonic
clock. Let `d` be the reported stall-counter increment in microseconds.
Admission requires `d >= 0` and `a2 > b1`. The actual elapsed time is at least
`a2 - b1`. The kernel floors cumulative nanoseconds to microseconds before
reporting `total`; subtracting those floors can underestimate the kernel
accumulated stall-counter increment by up to 999 nanoseconds. An upper bound on the interval
pressure percentage, including that quantization, is

    100 * (1000 * d + 999) / (a2 - b1)

where the denominator is in nanoseconds. The validator compares this bound
to the same CPU/I/O/memory limits by exact integer/rational cross
multiplication. It must use the *minimum* separation for admission; using the
maximum separation or the gap between snapshot start timestamps could hide
a high stall rate during a slow acquisition. Equality of this upper bound
with the limit passes. Equality of the uncorrected reported-counter rate
with the limit denies, because the submicrosecond remainder is unknown.
For the same reason, a literal zero-percent policy denies even a zero
reported delta. Large cumulative counters are subtracted as integers
without binary64 conversion.

A counter decrease cannot establish low pressure: it denies the pair and
requires a fresh, scope-consistent capture. Overlapping/touching read
brackets also deny, even when the observed counter increment is zero. The
trusted collector must bind the host boot and pressure-file scope to the
same authenticated node. This arithmetic cannot authenticate those facts,
prove zero instantaneous pressure between samples, or promise that a host
will stay healthy after sampling. It adds a conservative observation gate;
leases, quotas and runtime monitoring remain separate obligations.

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

The cumulative-counter/read-window regressions run with:

    python3 -B -m unittest moana.tests.test_resource_psi_windows -v

They cover lagging-average bursts, every threshold boundary, large counters,
rollback, per-resource minimum separation, missing/overlapping windows,
old-schema rejection, actual collector clocks, and dispatch remaining disabled.

The CPU-affinity regressions run with:

    python3 -B -m unittest moana.tests.test_resource_cpu_affinity -v

The default-cgroup discovery regressions run with:

    python3 -B -m unittest moana.tests.test_resource_cgroup_discovery -v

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
- [Linux thread-self manual](https://man7.org/linux/man-pages/man5/proc_thread-self.5.html)
  identifies the accessing thread, which matters when threaded cgroups differ
  from the thread-group leader's membership.
- [Linux mountinfo manual](https://man7.org/linux/man-pages/man5/proc_pid_mountinfo.5.html)
  defines the filesystem root, mountpoint and mount stacking fields.

The microsecond quantization follows `psi_show` in the pinned upstream
[Linux PSI implementation](https://code.googlesource.com/linux/torvalds/linux/+/69555549cfa42e10f2fdd2699ed4e34d9d4f392b/kernel/sched/psi.c),
which reports `div_u64(total[...], NSEC_PER_USEC)`.
