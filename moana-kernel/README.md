# Moana Kernel M1: safe user-space lifecycle reference

Moana Kernel is a domain-neutral, user-space scientific-computing runtime. M1
provides a fail-closed pack registry, an exact-rational certificate example,
and an in-memory generation/lease lifecycle manager.

It is not a Linux kernel module, a replacement operating-system kernel,
a dynamic library loader, or a mechanism for patching executable memory.

## M1 safety boundary

- Pack manifests and declared artifacts are read without following symlinks.
- SHA-256 digests are checked before a pack can be staged.
- A host-supplied signature verifier is mandatory before a signed pack can
  enter the trusted generation lifecycle.
- The host initializer is a trusted compatibility/preparation callback; it
  must not execute a pack entrypoint.
- runtime_execution, network, remote_dispatch, and native_build must remain
  false in M1.
- The lifecycle manager issues local accounting leases only. It does not launch
  tasks, import pack code, perform network access, or dispatch to workers.
- A generation can be replaced only after the active generation enters
  DRAINING and all in-flight leases have completed or expired.
- Rollback is permitted only at a task boundary. The previous generation is
  retained until explicitly finalized.

## Lifecycle

STAGED -> INITIALIZING -> READY -> ACTIVE -> DRAINING -> READY -> FINALIZED

An initialization failure moves the candidate to FAILED and leaves the
currently active generation unchanged. A replacement is selected atomically
only after the old generation has drained. The old generation remains a
rollback candidate until it is finalized.

## API sketch

    import sys
    sys.path.insert(0, "moana-kernel")
    from runtime import MoanaKernelRuntime

    runtime = MoanaKernelRuntime(trust_verifier=host_signature_verifier)
    runtime.stage_pack("generation-1", "/path/to/signed-pack")
    runtime.initialize_generation("generation-1", host_compatibility_check)
    runtime.activate_generation("generation-1")

    lease = runtime.issue_lease(
        "verify-certificate",
        cpu_threads=1,
        memory_mib=128,
        runtime_seconds=30,
    )
    runtime.release_lease(lease["lease_id"], checkpoint_id="checkpoint-1")

The signature verifier must validate the signature over the exact manifest
bytes using a pinned trust store. The initializer must perform only trusted
host-side preparation/ABI checks. Neither callback is implemented by this
reference package; tests use fake callbacks and do not establish production
cryptographic trust.

## Read-only worker observation probe

`worker_probe.py` is an M2 preparation utility for Linux worker candidates. It reads local procfs and filesystem metadata only and emits a JSON observation record containing load per vCPU, available memory, CPU/I/O PSI, D-state count, scratch free space, and the observed mountpoint/filesystem. Its additive filesystem-headroom fields are versioned as `moana.raw-worker-observation.v2`. It does not contact the network, read credentials, start subprocesses, create scheduler leases, or transfer artifacts.

The output is explicitly `unattested_local_observation` and sets `admission_decision` to `not_authorized`. It reports root and home
filesystem occupancy separately from the scratch mount, so a full home volume cannot be hidden by a healthy scratch volume. It deliberately omits canonical worker ID, registration, signed heartbeat, private-route/application-handshake, transfer-cost, persistent-mount attestation, active-job count, CPU-slot count, ABI, kernel-digest, and dispatch fields. The authenticated X48 control plane must independently verify and attach those facts; raw worker JSON must never be promoted directly into trusted admission booleans.

Example local invocation:

    python3 moana-kernel/worker_probe.py --scratch-path /srv/x24-3

Output goes to stdout for an operator-controlled, separately authenticated collection path. It is not an authorization token and does not enable dispatch.

## Optional EC2 identity observation (IMDSv2)

`imds_identity_probe.py` is a separate, opt-in identity-observation utility for EC2 candidates. It uses an IMDSv2 token with a 60-second TTL and a per-request timeout capped at 3 seconds. It reads only the fixed non-secret paths for instance ID/type, private IPv4, availability zone, and per-interface VPC/subnet IDs; it also records the local OS architecture as an untrusted observation. Redirects are rejected, and an explicit empty `ProxyHandler` disables environment-configured HTTP proxies so token-bearing requests go directly to the link-local metadata endpoint; the token is never emitted. It never reads IAM role credentials, user-data, public keys, or identity credentials.

The JSON is explicitly `unattested_local_observation`, keeps `admission_decision` at `not_authorized`, and always sets `dispatch_authorized` to false. These values do not prove canonical enrollment, signed heartbeat, private route/peering, no-public-egress, transfer-cost path, persistent scratch mount, ABI, kernel digest, or scheduler lease. It does not authorize dispatch and must not be fed directly into trusted planner fields.

Example opt-in invocation:

    python3 -B moana-kernel/imds_identity_probe.py --timeout-seconds 1

The output contains instance IDs and private network topology. Keep it in an operator-controlled private channel; do not commit live output or paste it into public research files. The existing `worker_probe.py` remains network-free by default.

## Certificate example

The Navier-Stokes finite-window enstrophy pack demonstrates exact Fraction
arithmetic for the scalar consequence of a finite-window enstrophy bound. Its
inputs are assumed outward bounds. It does not recompute the PDE residual,
validate a numerical certificate, or establish a Navier-Stokes profile or
blow-up theorem. The bundled example is synthetic only.

## Tests

Run from the repository root:

    python3 -m unittest discover -s moana-kernel/tests -p 'test_*.py' -v
    python3 moana-kernel/registry.py moana-kernel/packs/navier_stokes/finite_window_enstrophy
    python3 moana-kernel/packs/navier_stokes/finite_window_enstrophy/verify.py --self-test

## Fleet admission and deployment status

The repository's current pure fleet planner is research/moana_admission.py,
with its example policy in research/moana-kernel-policy.example.json. It
checks the worker ID against a four-entry, revision-pinned canonical roster;
compares each worker's role, instance ID/type, architecture, VPC, and
availability zone with that roster; verifies the roster content digest and
requires a separate trusted-control-plane attestation digest. Worker receipts
must echo the roster revision and digest. The roster digest is SHA-256 of
canonical JSON over exactly `role`, `instance_id`, `instance_type`,
`architecture`, `vpc_id`, and `availability_zone` for each sorted worker ID;
extra or missing identity fields are rejected. The planner also checks identity and registration attestation, signed-heartbeat
verification and freshness, private-route and private-application-handshake
flags, no-NAT/IGW and transfer-cost-path evidence, telemetry freshness, CPU/I/O
PSI, D-state count, memory/scratch capacity, persistent scratch mount identity
and evidence digest, root-disk utilization, CPU slots, active jobs, exact plugin
ABI, and exact Moana kernel digest. These are trusted-control-plane evidence
fields and digest comparisons: the planner does not itself verify the
cryptographic signatures behind them. It does not contact hosts, acquire real
worker leases, transfer artifacts, or dispatch jobs. Roster, registration,
heartbeat, scratch, ABI, and kernel attestation fields must be populated only
after trusted verification; never copy them or other attestation booleans from
untrusted worker JSON.

The example policy caps full I/O PSI avg10 at 5%, D-state processes at zero, and both root and home filesystem occupancy at 85%. Its roster is intentionally empty and unattested until the canonical
x24-coordinator board supplies the authoritative revision and worker identity
mapping. The example keeps dispatch and operator approval false.

M1 runtime leases are local accounting records, not Moana worker leases.
They must not be used to bypass the fleet planner or the installed
Kūkülü/Moana scheduler.

## Result evidence promotion gate

The pure validator in `research/moana_contracts.py` must run before a result
is classified. A result tied to an invalid task manifest is rejected, and
every result requires an integer zero exit code. Interval-validated,
Lean-kernel-checked, and independently-proved claims require at least one
test and every listed test must pass; failed or skipped tests cannot support
a proof-grade classification. Numerical results may retain failed exploratory
tests, but remain numerical-only. `classify_claim` requires the explicit
validation-error list rather than assuming that an omitted validation means
success. These are structural evidence gates, not a substitute for checking
the certificate, Lean proof, theorem correspondence, or independent review.

The 2026-12-05 repository snapshots contain a roster conflict that must
be resolved by the canonical x24-coordinator board before any dispatch:
MOANA_CANONICAL_X24_ALLOWLIST_20261205.md records a four-compute-candidate
roster (x24-01, x24-02, x24-i8g, lanai2), while the example policy and older
role-aware documentation assign observer/control-plane roles to x24-02,
x24-i8g, and x24-original. The two rosters are not interchangeable, and
lanai2 is an x86_64 auxiliary endpoint rather than evidence of a fourth
ARM64 X24 spare. The canonical board was not accessible during this review.
Until it resolves the conflict, no logical role is inferred from an IP or
hostname and no dispatch is permitted. The reachable Desktop Commander
endpoints were not cryptographically matched to any canonical identity;
signed worker configurations, an authenticated subagent endpoint, and a
verified X48-to-X24 private route were unavailable. The example policy keeps
dispatch and operator approval false. Therefore the fleet remains
observation-only; no worker dispatch or bulk artifact transfer is authorized
by M1.

## Future stages

- M2: reconcile the conflicting worker rosters against the canonical
  x24-coordinator board, then connect the pure admission planner to the
  signed enrollment/lease service, verify private-VPC routes and transfer-cost
  paths, and add bounded dispatch only after operator approval.
- M3: sandboxed plugin ABI and native module loading.
- M4: Python-to-Zig differential kernels, ARM64 feature detection, and
  task-boundary plugin replacement.

No stage is enabled merely by adding its interface. Production trust,
provider-identity verification, private routing, sandboxing, and integration
tests must exist before dispatch or native execution is permitted.

## Interval-matrix Neumann certificate

The `packs/navier_stokes/interval_matrix_neumann/` pack implements an exact-rational, fail-closed Neumann-series test for invertibility of a square matrix enclosed by rational intervals. It computes `I - V B`, the induced infinity-norm upper bound, and the resulting inverse-norm bound itself. A bound `q >= 1` is reported as inconclusive, never as singularity. The result is conditional on the supplied interval enclosure; the pack does not validate its source or claim to verify the missing Appendix B certificate. Run its unit tests with `python3 -B -W error -m unittest moana-kernel/tests/test_interval_matrix_neumann.py -v`.

## Exact interval semantics

The Navier–Stokes Neumann pack uses separate predicates for zero containment, strict zero exclusion, exact singleton equality, definite interval disjointness, and definite interval ordering. It avoids float-based equality and treats overlapping/touching intervals as inconclusive where strict separation is required. The tests include a binary64 collision witness for the distinct rationals 1 and 1 + 2^-60.

## Two-sided Neumann certificates

The interval-matrix pack checks both I - V B and I - B V. Either strict contraction is sufficient; the pack selects the tighter certified inverse bound and reports both residuals for audit. This avoids false inconclusiveness caused solely by the asymmetry of the induced infinity norm.

## Weighted Neumann certificate support

The Navier–Stokes interval-matrix pack accepts an optional positive rational diagonal weight vector. It verifies weighted induced-infinity contractions exactly, converts the result back to the ordinary infinity norm, and compares it with both unweighted and left/right certificates. Weight selection is a supplied witness, not a trusted optimizer.


## Conditional DSS C2 pressure-tail pack

`packs/navier_stokes/c2_pressure_tail/` computes the exact-rational scalar consequence of supplied one-period weighted derivative bounds K0..K2 and M0..M2. It checks canonical rational syntax, delta>0, and radius_lower>=1, then returns C1=2K1M1+K2M0+K0M2+M1^2+M0M2 and the rational coefficient upper bound (21/4)C1, using 3*sqrt(3)<21/4. It is conditional: input seminorms, profile regularity, orthogonal relative-DSS recurrence and PDE residual are not validated; blowup_claim is always false. The manifest is unsigned-development, preflight-only, one-thread/low-priority, with no network, native build or remote dispatch. Run tests with `python3 -B -m unittest moana-kernel/tests/test_c2_pressure_tail.py -v`, and validate the pack with `python3 -B moana-kernel/registry.py moana-kernel/packs/navier_stokes/c2_pressure_tail`.

## Appendix B.41 global conditions pack

`packs/navier_stokes/b41_global_conditions` is an experimental, exact-rational
reference verifier for the global pivot coverage, positive pivot slack,
root-front PSD Gram witness, real/complex column bijection and global
column-count bound used by Appendix B.41. It is deliberately marked
reference-only: no upstream certificate field mapping or numerical data is
included, and a passing synthetic fixture is not a blowup verification.


## Piecewise C2 plane-join pack

`packs/navier_stokes/c2_plane_join` is an experimental exact-rational
reference checker for matching one-sided jets through second order at
`eta=0`. It explicitly handles the reflected coordinate (s=-\eta), where
the first derivative changes sign and the second derivative does not. It is
not mapped to the upstream certificate.


The B.41 pack is now version 0.2.0. In addition to reporting the paper's
raw column-count condition, it computes the exact rational rank of the global
column matrix and checks the weaker sufficient dimension condition
`rank(Y) <= |B|`. This rank generalization is not yet connected to a Lean
theorem; the current `PassesPivotCount` development still uses the raw count.


## X48/X24 worker-fleet admission

`fleet_admission.py` adds a fail-closed preflight for one X48 hub and exactly
four X24 workers. It requires a manually approved canonical roster, verified
private-VPC routing, same-VPC/same-AZ placement, no public bulk egress, fresh
health probes, CPU/memory/I/O PSI limits, zero D-state processes, adequate
memory/scratch, and one thread/job per worker. It validates declarations only;
`preflight_passed` is diagnostic and all dispatch authorization fields remain
false/empty. Authenticated control-plane admission and a fenced lease are
separate requirements. See `FLEET_ADMISSION.md`.
