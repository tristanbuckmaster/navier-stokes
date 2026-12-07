# NS-12-S6-PSI: short-window pressure admission

Base: `966f670d4a07e538b20a5cc96c2cd62b5f8c0d33` in
`MatthewUtzig/navier-stokes`. Task ownership was coordinated with the master
chat before edits. This is an infrastructure correction, not a mathematical
blow-up result or a live deployment.

## Defect and correction

The schema-2 two-snapshot gate checked PSI averages, process pressure and
freshness, but ignored the cumulative PSI totals. Two low-average snapshots
could therefore pass despite a short severe pressure burst. Counter rollback
also went unchecked. The [Linux PSI documentation](https://docs.kernel.org/accounting/psi.html)
identifies cumulative stall time as the interface for observing such spikes.

Schema 3 adds actual monotonic start/finish brackets for each pressure-file
read and a complete acquisition end time. Both snapshots must be recollected;
schema-1/2 records cannot be upgraded by changing their version labels.
Each of the five required CPU/I/O/memory counters must be a nondecreasing
unsigned integer, and its conservative interval pressure must meet the
existing policy. A read-window overlap, missing timing, rollback or impossible
acquisition interval denies preflight. Public function signatures remain
unchanged. No scheduler, worker role, route, policy ceiling or lease is changed.

## Arithmetic justification and independent review

Let the two read instants be contained in `[a1,b1]` and `[a2,b2]`, respectively,
in one authenticated host's monotonic clock. For `a2>b1`, their elapsed time is
at least `a2-b1`. Let `d` be the reported cumulative microsecond increment.

The kernel's `psi_show` divides accumulated nanoseconds by `NSEC_PER_USEC`
using integer division. See the pinned
[upstream implementation](https://code.googlesource.com/linux/torvalds/linux/+/69555549cfa42e10f2fdd2699ed4e34d9d4f392b/kernel/sched/psi.c).
If `N_i=1000*c_i+r_i` with `0<=r_i<=999`, then

    N_2 - N_1 = 1000*d + r_2 - r_1 <= 1000*d + 999.

Consequently the conservative rate bound in percent is

    100 * (1000*d + 999) / (a2-b1).

The comparison uses exact integer/rational arithmetic. It never converts
large cumulative counters to floating point. The maximum rather than minimum
possible elapsed time would understate pressure and is unsuitable for
admission. The 999-nanosecond quantization correction was identified during
an independent subagent review and added before integration. A reported rate
equal to the policy ceiling therefore denies unless the corrected upper
bound is within the ceiling. A literal zero-percent limit denies even a zero
reported delta because a submicrosecond increment remains possible.

## Validation

Commands executed in the isolated task checkout:

```sh
python3 -B -m unittest moana.tests.test_resource_psi_windows -v
python3 -B -O -m unittest moana.tests.test_resource_psi_windows -q
python3 -B -OO -m unittest moana.tests.test_resource_psi_windows -q
python3 -B -m unittest discover -s moana/tests -q
git diff --check
```

Results: 17 focused cases pass in every mode; the complete Moana test
directory reports 160 passing tests. The tests cover burst pressure hidden
by low averages, each policy threshold, submicrosecond rounding, counters
above binary64 integer precision, rollback, resource-specific read windows,
overlap, malformed/old records, real collector timestamps, extreme timestamp
gaps, and the invariant that dispatch remains disabled.

## Operational limits and remaining work

The change bounds an interval estimate derived from the kernel's accumulated
pressure counters. It cannot establish zero instantaneous pressure between
samples or promise future headroom. The trusted collector still must bind
host boot, pressure-file scope, node identity and timestamps. Signed roster,
private-route evidence, fenced task lease, resource quotas and runtime
monitoring remain separate requirements.

The live X48 inspection on 2026-12-07 found CPU PSI near zero and nonzero I/O
pressure. It did not establish a CPU-bound Python hot loop, so this task adds
no Zig or assembly rewrite. The shared tracker loader and enrolled worker
configuration were absent from their documented paths in the current X48
account, and the user service bus was unavailable. No authenticated fleet
admission or worker-role crosswalk was recovered. No workload was dispatched,
no peer job was stopped, and no cross-host research artifact was transferred.

Next operation: review the exact PR head, integrate the tested source change,
then qualify the schema-3 collector/validator together through the normal
versioned runtime process. Source integration alone is not fleet rollout.
