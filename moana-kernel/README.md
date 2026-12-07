# Moana Kernel M1: safe user-space lifecycle reference

Moana Kernel is a domain-neutral, user-space scientific-computing runtime. M1
provides a fail-closed pack registry, an exact-rational certificate example,
and an in-memory generation/lease lifecycle manager.

It is not a Linux kernel module, a replacement operating-system kernel,
a dynamic library loader, or a mechanism for patching executable memory.

## M1 safety boundary

- Pack manifests and declared artifacts are read without following symlinks.
- SHA-256 digests are checked before a pack can be staged.
- Staging reads `manifest.json` once and binds schema validation, artifact
  hash checks, signature input and generation metadata to those same bytes.
  The host signature callback receives a defensive copy of parsed metadata;
  mutating that copy cannot change the staged resource contract.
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

The signed resource profile bounds the total CPU-thread and memory reservations
of all live local leases in the active generation. Increasing
`max_inflight_leases` cannot exceed those budgets. Admission sums existing
reservations and inserts the new lease under the same lock. Released or expired
leases release their accounting reservation; lease expiry does not terminate a
process. Generation snapshots expose `active_cpu_threads` and
`active_memory_mib` alongside the active lease count. Runtime duration remains a
per-lease limit, since overlapping durations are not additive resource usage.
See [NS-12-S4-AGG](../research/NS-12-S4-AGG_RUNTIME_RESOURCE_BUDGETS_20261207.md).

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

The registry's `validate_pack_bytes(pack_root, raw)` validates an immutable
manifest snapshot supplied by a trusted caller and returns its
`manifest_sha256`. The existing `validate_pack(pack_root)` API performs the
safe file read and then calls the same validator. Neither API authenticates
the snapshot. Artifact hashes are checked against the snapshot's declared
paths/hashes. A concurrent change to the manifest path cannot substitute a
different resource contract between validation and staging.

This byte binding does not make a mutable directory immutable. Artifact
contents can still change after their hashes were read. M1 never executes
those artifacts; any future loader must pin or revalidate the exact loaded
bytes against the staged digest and artifact identifiers in an immutable
deployment. The runtime must not infer safe native execution from a staging
receipt. See [manifest snapshot correction](../research/NS-MOANA-MANIFEST_BINDING_20261207.md).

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

The pure fleet planner in `research/moana_admission.py` remains a physical-device admission preflight. It compares a supplied worker identity, instance type, architecture, VPC and AZ with a separately pinned roster and requires trusted-control-plane attestation, signed-heartbeat freshness, private-route/application-handshake evidence, no-NAT/IGW and transfer-cost evidence, telemetry, scratch identity, CPU slots, active jobs, plugin ABI and kernel digest. It does not itself verify the signatures, contact hosts, acquire real worker leases, transfer artifacts or dispatch jobs. Never copy identity or attestation fields from untrusted worker JSON.

The logical role contract is separate and lives in `moana/fleet/pinned_roster.py`: x24-01 is conditional compute; x24-02 is observer-only; x24-i8g is repository observation; x24-original / sparking-x24-spares is a control-plane witness. lanai2 is auxiliary coordinator-compute outside the four-X24 roster. Only x24-01 is a compute candidate, and its role does not authorize a task. The checked-in role example contains no device IDs or network claims and always leaves dispatch disabled.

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

The user-pinned logical role contract is x24-01 (conditional compute), x24-02 (observer-only), x24-i8g (repository observation), and x24-original / sparking-x24-spares (control-plane witness). lanai2 is an auxiliary coordinator-compute node outside that four-X24 roster and is never a fourth-X24 substitute. `moana/fleet/pinned_roster.py` validates this role/capability map and keeps dispatch disabled. It does not authenticate a physical device or authorize work.

The dated `MOANA_CANONICAL_X24_ALLOWLIST_20261205.md` four-compute-candidate list and the generic `brokered_admission.py` four-compute schema are not interchangeable with this pinned role contract. The canonical physical identity board remains unavailable in this tool surface; no live Desktop Commander endpoint has been cryptographically bound to a pinned role, and no signed worker configuration, authenticated subagent endpoint, or verified X48-to-X24 private route has been established. Therefore dispatch and operator approval remain false, and the fleet remains observation-only. Do not infer a role from an IP, hostname, architecture or instance-family guess.

## Future stages

- M2: bind the user-pinned logical roles to the authoritative physical-device
  board, then connect the pure admission planner to signed enrollment/lease
  service, verify private-VPC routes and transfer-cost paths, and add bounded
  dispatch only after explicit operator approval.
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

`fleet_admission.py` is a fail-closed physical-device preflight inherited from the earlier four-compute topology. It validates declarations and fresh probes only; `preflight_passed` is diagnostic and all dispatch authorization fields remain false/empty. The current logical roles are defined separately by `moana/fleet/pinned_roster.py`; only x24-01 is a conditional compute candidate, and authenticated control-plane admission plus a fenced lease remain mandatory. See `FLEET_ADMISSION.md`.


## D19 order-19 pressure-resonance aggregation pack

packs/navier_stokes/d19_order19_resonance computes an exact Gaussian-rational
sum of supplied, already-symmetrized mode-pair couplings for the D19 target
(radial_order, ell, m, n) = (19, 39, 38, 0). It checks radial-order,
azimuthal, log-frequency and D19 screw-selection rules, then compares the
finite sum with a supplied absolute tail-error bound. A conditional nonzero
result requires a declared complete mode list and a strict modulus/tail gap.

The pack does not derive angular couplings, validate profile coefficients,
verify completeness or tail-bound evidence, or establish blow-up. Its bundled
model-pair fixture is synthetic. The manifest is unsigned-development,
one-thread/low-priority, with network, native build, runtime execution and
remote dispatch disabled; the Zig backend is disabled pending profiling and
differential parity. Run the focused tests with
python3 -B -m unittest moana-kernel/tests/test_d19_order19_resonance.py -v.
