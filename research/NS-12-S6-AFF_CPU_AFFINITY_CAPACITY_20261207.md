# NS-12-S6-AFF: include thread affinity in Moana CPU capacity

Canonical repository: `MatthewUtzig/navier-stokes`.
Base: `f128d8407a3d1e8c50bce808c36c330136983fb9`.
Task ownership was coordinated with the master chat before editing.

## Failure and correction

The Linux pressure collector previously used `sched_getaffinity(0)` only when
the selected cgroup lacked `cpuset.cpus.effective`. A task pinned to one CPU
inside an eight-CPU cpuset was therefore reported as having eight CPUs when
no tighter quota existed. Dividing load or runnable tasks by that capacity
could let a pressured execution context pass the resource subcheck.

The collector now always reads the calling thread's affinity mask. It counts
the actual intersection with the effective cpuset, then takes the minimum of
that count and all finite ancestor `cpu.max` quota/period ratios. CPU ranges
are retained as ranges, so a large CPU identifier does not allocate a large
intermediate set. An unavailable, empty or malformed affinity mask, or an
empty cpuset/affinity intersection, is an error rather than spare capacity.
The existing no-cpuset fallback still uses affinity and all ancestor quotas.

For example, with cpuset `{0,1,2,3,8,9}` and affinity `{4,5,9}`, the capacity
before quotas is one CPU, not `min(6,3)=3`. Disjoint masks are rejected.

## Scope and remaining operational requirements

This is infrastructure validation, not a mathematical theorem or an R3
computational certificate. It does not prove or supply evidence of
Navier–Stokes blowup, and it does not dispatch workers.

Linux affinity is per thread. The observed mask belongs to the collecting
thread, not an arbitrary future task or every thread of an existing process.
The trusted launcher must collect within the intended task execution context,
select its actual cgroup, bind observations to its identity, and enforce the
final mask and limits. The cgroup-path default remains the mount root; a
nested task must supply its actual path. A capacity upper bound is not idle
capacity or a CPU reservation. Signed identity, private-route/cost evidence,
fenced leases, fresh pressure/storage readings and the existing role policy
remain separate prerequisites. Existing dispatch-false invariants are intact.

## Validation

Run from the repository root:

```sh
python3 -B -m unittest moana.tests.test_resource_cpu_affinity moana.tests.test_resource_pressure moana.tests.test_resource_process_pressure -v
python3 -B -O -m unittest moana.tests.test_resource_cpu_affinity moana.tests.test_resource_pressure moana.tests.test_resource_process_pressure -v
python3 -B -OO -m unittest moana.tests.test_resource_cpu_affinity moana.tests.test_resource_pressure moana.tests.test_resource_process_pressure -v
```

The ten new tests cover restricted masks, identity-based intersection,
disjointness, fractional ancestor quotas, the no-cpuset fallback, unavailable
or malformed affinity, bounded range handling, malformed cpusets, and the
resulting denial of excessive load/runnable tasks. The existing procfs fixture
now supplies a deterministic mocked affinity independent of the test host.
All tests use temporary cgroup fixtures or mocks and make no fleet changes.
The 33 targeted tests pass in normal, `-O` and `-OO` Python modes. The complete
Moana fleet suite passes all 143 tests; `git diff --check` passes.

## Interface references

- [Linux cgroup-v2](https://docs.kernel.org/admin-guide/cgroup-v2.html).
- [Linux thread affinity](https://man7.org/linux/man-pages/man2/sched_setaffinity.2.html).
