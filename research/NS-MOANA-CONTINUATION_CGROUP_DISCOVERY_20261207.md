# Moana: collect pressure against the actual calling-thread cgroup

- Task: `NS-MOANA-CONTINUATION-20261207-0557`, coordinated with the master chat.
- Base: `49d364a3d03ff65257a266aa91ae5e022dc8b983`.
- Evidence: infrastructure correction with executable regression evidence;
  no mathematical or blowup evidence-level promotion.
- Scope: the local, read-only `moana.fleet.resource_pressure` collector.

## Concrete failure and correction

Before this change, `sample_local_resources()` silently selected `/` as its
cgroup path. A service in a nested cgroup could retain a four-CPU affinity
mask while `cpu.max` capped it at half a CPU. With an unlimited mount root,
the collector then reported capacity 4.0 and admitted load 1.0, even though
the service's capacity was 0.5 and the same normalized load should fail.
Checking affinity alone does not discover a nested CPU quota.

The default now reads the collecting thread's membership from
`/proc/thread-self/cgroup`, verifies the configured cgroup2 mount against
`/proc/thread-self/mountinfo`, and feeds that actual path into the existing
affinity/cpuset/all-ancestor-quota intersection. It checks membership again
after the process census. Missing, malformed, ambiguous, changing or
inaccessible context fails closed. A non-root subtree mount is rejected
because CPU quotas above it are not visible. Reads have explicit byte bounds.

An explicit `cgroup_path` remains a trusted launcher or fixture override.
It does not accept worker-controlled context or authorize use of a wider
cgroup. The launcher must supply the actual task context and ensure all
ancestors are visible. The default no longer selects the root implicitly.

## Validation and limiting cases

The regression fixture has an unlimited four-CPU root and a half-CPU child:
the former implicit root calculation passes while the corrected default
denies both normalized load and runnable-task pressure. Other cases cover:

- an unlimited child constrained by a quarter-CPU ancestor;
- calling-thread membership distinct from its thread-group leader;
- a legitimately observed root membership and escaped mountpoint spaces;
- malformed, duplicated, absent, oversized and non-UTF-8 discovery records;
- namespace escape paths and absent cgroup directories;
- wrong-type, ambiguous or subtree mounts;
- membership migration during collection;
- continued explicit trusted-path support.

Validation command:

```sh
python3 -B -m unittest moana.tests.test_resource_cgroup_discovery moana.tests.test_resource_pressure moana.tests.test_resource_cpu_affinity moana.tests.test_resource_process_pressure -v
```

Result: 46 tests passed in each of normal, `-O` and `-OO` modes (0.045,
0.050 and 0.055 seconds respectively in this local validation run).
The check combines 13 new discovery regressions with the existing pressure,
affinity and process-burst suites. `git diff --check` also passed. Exact
results for the reviewed publication head belong in the PR or master
integration receipt.

Integration replay on base `556a739` preserves the newer schema-3 PSI
read-bracket/cumulative-counter checks. The completion timestamp is taken
after the final cgroup discovery check. All 63 resource tests pass in normal,
`-O` and `-OO` modes after updating synthetic collectors to use their explicit
fixture cgroup and a common synthetic clock. No PSI guard was removed.

## Live observations motivating conservative admission

Read-only Remote Desktop Commander observations on 2026-12-07 established
that the connected hub service used
`/system.slice/gary-i8g48-commander.service` and the two inspected candidate
endpoints used `/system.slice/niihau-x24-remote-commander.service`. These are
nested memberships, not proof of worker identity or signed fleet admission.
No quotas, services, routes, leases or access settings were changed.

At 06:03:41 UTC, endpoint `ip-10-74-16-72` reported 96 CPUs, load 26.03 and
I/O PSI full averages 3.36%, 1.51%, 1.25% (10/60/300 seconds). Each exceeds
the existing 1% full-I/O ceiling. At 06:03:39 UTC, endpoint
`ip-10-75-48-97` reported 64 CPUs, load 35.35 and full-I/O averages 15.57%,
11.07%, 8.88%. These readings are point-in-time operational observations,
not signed resource receipts, and cannot admit either endpoint.

The account's connected-device inventory reported `ip-10-74-16-152` and
`ip-10-74-16-24` offline. Four authenticated X24 compute workers were not
established. Presence checks found no `/etc/moana`, `/etc/kukulu`,
`/run/moana`, `/run/kukulu`, `/srv/moana` or `/var/lib/moana` on the hub or
the two inspected candidates. These specific missing locations do not prove
that no scheduler or configuration exists elsewhere. A successful
`systemctl list-units --type=service --all` read on both candidates returned
no unit names containing `moana`, `kukulu` or `worker`; differently named
or non-systemd services were not ruled out. No signed roster,
private-route attestation or fenced worker lease was obtained in this pass;
no distributed jobs or inter-node artifact transfers were attempted.

## Remaining trust boundary

This is a preflight library, not a scheduler deployment. Existing checks
still return `dispatch_permitted=false` and no admitted workers. Host PID
and cgroup namespace visibility is a trusted deployment prerequisite:
namespace-relative `/` cannot prove the absence of hidden host limits.
Discovery does not authenticate a mount or physical device against a
malicious administrator. The launcher must stabilize cgroups and enforce
quotas/affinity through launch; separate procfs reads are not an atomic
snapshot. Signed identity, pinned role, private routing, fenced task leases,
fresh resource evidence and the existing admission gates remain required.

No CPU bottleneck in a specific research kernel was measured here, so this
correction does not introduce Zig, assembly, native compilation or hot swap.
The primary mathematical obligations remain unchanged.

## Primary interface references

- [Linux cgroup-v2 documentation](https://docs.kernel.org/admin-guide/cgroup-v2.html):
  hierarchical controller restrictions, CPU limits, threaded membership and
  cgroup namespace visibility.
- [Linux thread-self manual](https://man7.org/linux/man-pages/man5/proc_thread-self.5.html):
  accessing-thread procfs context.
- [Linux mountinfo manual](https://man7.org/linux/man-pages/man5/proc_pid_mountinfo.5.html):
  mount root, mountpoint, filesystem and stacked mount semantics.
