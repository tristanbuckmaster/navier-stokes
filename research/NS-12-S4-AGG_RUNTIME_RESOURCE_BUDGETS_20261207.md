# NS-12-S4-AGG — aggregate Moana Kernel reservation budgets

Date: 2026-12-07. Parent task: NS-12. Initial implementation base:
`eac072c6536f7c567d8b5c12815bd68cc04f792a` in
[MatthewUtzig/navier-stokes](https://github.com/MatthewUtzig/navier-stokes/tree/eac072c6536f7c567d8b5c12815bd68cc04f792a).

Evidence: R1 software invariant with reproducible regression tests. This is
infrastructure work and has no Navier–Stokes mathematical conclusion.

## Defect and concrete reproduction

At the pinned base, `MoanaKernelRuntime.issue_lease` checks each request against
the signed resource profile and separately checks the configurable in-flight
lease count. When `max_inflight_leases=8`, two requests for one CPU thread each
are both admitted under a profile with `max_cpu_threads=1`.
A higher count limit therefore defeats the declared aggregate CPU budget.
The same per-request logic has no aggregate memory check.

The CPU regression was run against the original admission code on X48 and
failed with `AssertionError: AdmissionError not raised`. The host required an
explicit writable temporary directory; the first attempt using its default
temporary directories was an environment error and is not counted as a defect
reproduction. The final tests pin a one-CPU, 256-MiB synthetic signed profile,
independent of the bundled example's 128-MiB tuning.

## Invariant and proof

For one generation let A contain its live local accounting leases after
expiration processing. Let c_i and m_i denote their positive integer CPU-thread
and MiB reservations, and let C and M denote the signed generation limits. Then

```text
sum(i in A) c_i <= C
sum(i in A) m_i <= M.
```

Assume the validated resource profile remains unchanged, the public runtime
methods are the only mutation interface, and the supplied clock is monotonic,
as is the default `time.monotonic`.

Initially A is empty. Admission now rejects unless the old sum plus the request
fits both limits. The check and insertion occur under the same reentrant lock.
Two concurrent callers cannot both consume the same remaining budget.
Release or expiration only removes a nonnegative reservation. Generation
replacement requires the prior generation to have no live leases. Induction
on API transitions proves the invariant.

Equality with a budget is allowed. Expiration occurs at
`now >= expires_at`, consistent with snapshot inclusion
`expires_at > now`. A rejected request never inserts a lease. Both CPU and
memory violations are reported when both budgets would be exceeded.
The runtime duration limit remains per lease; summing overlapping durations
would not measure concurrent resource usage.

## Changes and validation

Admission sums all unexpired active CPU and memory reservations under the
existing lock before inserting a new lease. Generation snapshots add
`active_cpu_threads` and `active_memory_mib`.
Raising the in-flight count cap no longer raises signed resource limits.

From the repository root on X48:

```sh
TMPDIR=/srv/x48/scratch python3 -B -m unittest discover \
  -s moana-kernel/tests -p 'test_runtime*.py' -v
TMPDIR=/srv/x48/scratch python3 -B -O -m unittest discover \
  -s moana-kernel/tests -p 'test_runtime*.py' -v
git diff --check
```

Both normal and optimized X48 runs passed all 21 tests (0.073 s and 0.091 s).
The suite contains the existing 13 lifecycle tests and eight new tests covering
aggregate CPU/memory overflow, atomic concurrent callers, rejected-request
accounting, release, exact-deadline expiry, snapshots and replacement
generations. Eight callers released at a barrier yield exactly one admission
under the one-CPU cap. Test signature verification is a stub, not production
cryptographic verification. The same code was reconstructed from pinned
source plus the reviewed edits and independently rerun in the chat workspace:
21 tests passed. Publication uses the GitHub connector after the X48 Git
process failed and file-read operations timed out; no worker transfer is used.

## Scope and remaining obligations

These are local accounting leases. Expiry releases an accounting reservation;
it does not kill a process or prove that a workload stopped. M1 still launches
no pack code, native libraries, remote jobs, or cross-node transfers.
Production enforcement requires the authenticated scheduler, process
supervision, fenced worker leases and current fleet admission.

This work does not authorize any X24, attest private routes, implement a Zig
backend, or provide the missing Appendix B certificate. No CPU-intensive
numerical hot path was measured in this accounting change; a Python-to-Zig
conversion is not justified here. The Navier–Stokes profile, stability and
finite-energy blow-up obligations remain open.
