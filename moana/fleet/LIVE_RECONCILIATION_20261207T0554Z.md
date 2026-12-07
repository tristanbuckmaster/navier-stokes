# Moana live fleet reconciliation — 2026-12-07 05:54 UTC

## Scope and safety decision

This is a read-only operational snapshot taken before any research dispatch. No worker leases, AWS identity receipts, VPC route attestations, or per-worker signed resource receipts were available through the connected-device inventory. Hostnames and RFC1918 addresses are observations, not authenticated Moana slot assignments.

**Decision: HOLD all distributed work.** Do not dispatch jobs, copy bulk artifacts, or start builds on the candidate X24 nodes until the four-worker admission contract and trusted identity/route verification are satisfied.

## Connected endpoint observations

| Registered endpoint | Online | Observed host | Architecture | vCPU count | Load average (1m) | Memory available | Root disk | Disposition |
|---|---:|---|---|---:|---:|---:|---:|---|
| `ip-10-75-48-97` | yes | same | ARM64 | 64 | 24.02 | 225 GiB | 87 GiB free / 6% used | Candidate research depot; no authenticated X48 writer lease |
| `ip-10-74-16-72` | yes | same | ARM64 | 96 | 32.59 | 297 GiB | 36 GiB free / 77% used | Candidate X24; no authenticated worker slot/lease |
| `gary-i8g48` | yes | same | ARM64 | 192 | 156.92 | 888 GiB | 23 GiB free / 24% used | X48-labelled hub candidate; identity/writer lease not verified |
| `lanai2` | yes | same | x86-64 | not sampled | not sampled | not sampled | not sampled | Not an X24 worker |

The load figures are one-time snapshots and should not be treated as stable capacity guarantees. In particular, the X48-labelled host was already running with a high load average and 26 logged-in users. The X24 candidate had only 36 GiB free on its root filesystem and substantial unrelated process activity. Do not increase concurrency based on nominal vCPU or memory totals alone.

## Offline registered workers

The following registered X24 candidates were offline at inventory time:

- `ip-10-74-16-152`
- `ip-10-74-16-24`
- `sparking-dev-spare-secondary-x24-01`
- `sparking-dev-spare-secondary-x24-02`
- `sparking-x24-spares`

Consequently, the requested four-X24 worker pool is not currently present in the online inventory. No mapping to X24-A/B/C/D is inferred.

## Repository state and isolation

The Navier–Stokes fork is `https://github.com/MatthewUtzig/navier-stokes`; upstream is `https://github.com/tristanbuckmaster/navier-stokes`.

The original checkout at `/home/ubuntu/navier-stokes` contains extensive pre-existing tracked and untracked changes and is ahead/behind its configured branch remote. It was not modified, staged, reset, rebased, or cleaned.

A clean isolated worktree was created from the locally fetched `origin/main` at `3bc86ab3e82646508193232ded31953a04d51703` on branch `research/moana-resource-pressure-hardening-20261207`. This branch is intended for reviewable incremental changes only.

## Preflight validation

The existing Moana four-X24 admission validator was exercised:

- Four-worker admission suite: 13 tests passed.
- Queue fail-closed and strict resource-manifest tests: 8 tests passed.
- Strict scalar resource-contract suite: 11 tests passed when run from `research/moana` (the module uses a directory-local import and must be invoked from that directory).

One initial combined unittest invocation incorrectly imported `test_resource_contract` from the repository root and failed with `ModuleNotFoundError`; rerunning from its documented package directory passed all 11 tests. This was an invocation-path issue, not a failing assertion.

The validator remains a static fail-closed gate. It does not authenticate AWS identities, verify signed receipts, establish VPC locality, start workers, acquire leases, or dispatch jobs.

## VPC, egress, and compute policy

- Keep bulk profile arrays, meshes, numerical caches, and logs local to each authenticated worker/VPC.
- Cross-VPC messages are metadata-only: task IDs, status, compact summaries, and cryptographic hashes.
- Require independently verified instance identity, VPC/subnet/AZ, route and transfer-cost evidence, security-group policy, worker service health, fresh resource snapshots, and isolated worktree before admission.
- Retain the existing conservative per-job budget and low-priority execution policy. Re-sample pressure immediately before dispatch and between bounded tasks.
- Do not infer zero egress cost from private IP addressing alone.
- Do not use the X48-labelled candidate as an X24 substitute.

## Zig / Moana Kernel decision

No Python-to-Zig conversion, assembly, custom kernel, or runtime hot swap is justified by this snapshot. The observed process samples do not establish that a specific Navier–Stokes Python kernel is CPU-saturated. First profile a bounded kernel, then compare Python and Zig on identical fixtures, verify output equivalence, and admit a Zig module only if it materially improves measured throughput. Module replacement must occur at a drained task boundary under an immutable version/hash.

Moana Kernel remains a user-space modular research runtime, not an operating-system kernel.

## Next gates

1. Authenticate the canonical X48 hub and acquire the single-writer integration lease.
2. Restore/identify four distinct X24 workers through the canonical provisioning path.
3. Verify signed identity and private-route receipts; confirm metadata-only cross-VPC handoff.
4. Re-sample CPU PSI, I/O PSI, memory PSI, D-state count, cgroup quota, and filesystem headroom.
5. Run the admission validator against authenticated receipts; do not synthesize missing fields.
6. Dispatch independent, non-overlapping mathematical/review tasks only after all gates pass.

## Research priority

The highest-value mathematical bottleneck remains independent reproduction of the Alpöge–Buckmaster unforced DSS profile/certificate chain. Numerical profile search, interval verification, Lean theorem-boundary audit, and adversarial PDE analysis should remain separate tasks with immutable inputs and independently checked outputs. No current numerical result should be promoted to a continuum blow-up theorem without the missing analytic and certificate obligations.
