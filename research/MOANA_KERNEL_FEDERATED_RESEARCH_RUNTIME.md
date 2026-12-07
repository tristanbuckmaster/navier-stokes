# Moana Kernel: federated research runtime

**Status:** design specification; no worker dispatch is authorized by this document.

## Purpose

Moana Kernel is a domain-neutral, user-space runtime for reproducible research tasks. Navier–Stokes is the initial workload. Future mathematical and physical domains may use the same task, validation, and artifact interfaces.

It is not an operating-system kernel and must not load arbitrary self-modifying machine code into a live process.

## Topology

- X48 is the coordinator, authoritative research hub, task ledger, and integration point.
- Four X24 identities are candidate workers. A reachable host or matching CPU architecture is not proof of worker identity.
- Each worker must have a unique enrolled identity, coordinator-pinned public key, signed heartbeat, revocation path, and compatible runtime ABI.
- A worker may receive a task only after private-path attestation, authenticated application handshake, transfer-cost-path review, resource admission, and explicit operator approval.
- Public routes and unverified cross-VPC or cross-AZ transfers are prohibited by default.

## Task contract

A task manifest is immutable and identifies:
- schema version, task ID, mathematical domain, and exact research question;
- source commit and kernel name, version, ABI, target architecture, and SHA-256 digest;
- each input's private location, digest, and byte length;
- deterministic seed, CPU/memory/time/output budgets;
- explicit proof obligations and expected result schema;
- transport policy, with public egress disabled.

The validator in `moana_contracts.py` rejects malformed manifests, public URLs, secret-like fields, invalid digests, and resource budgets exceeding policy.

The task manifest must also carry an explicit `transport` object. It is accepted only when `public_egress` is exactly false, `path_kind` is exactly `same_vpc`, `transfer_cost_path_verified` is exactly true, and `route_evidence_sha256` is a valid SHA-256 digest. Missing transport metadata is an error, not an implicit declaration of a private route. This task-level check is a consistency gate only: the digest and booleans must still be populated by the trusted control plane after independent route and cost verification. Cross-VPC paths are rejected by this task schema; a future cross-VPC schema would require a separately reviewed, explicit policy and cost attestation.

## Result and evidence contract

A result records task and worker identities, kernel and input digests, output digests and locations, exit status, elapsed and CPU time, peak RSS, tests, and proof status.

Evidence levels are deliberately distinct:
1. exploratory;
2. numerical;
3. interval-validated, with a certificate digest and either finite precision
   or an explicit exact-rational arithmetic declaration;
4. Lean-kernel-checked, with Lean version and theorem/proof digests;
5. independently-proved, with a proof artifact and recorded independent review.

A successful numerical experiment is never promoted automatically to a theorem. A Lean-checked artifact must still correspond to the intended theorem statement and hypotheses.

The result validator also requires a zero process exit code. Proof-grade
statuses (interval-validated, Lean-kernel-checked, independently-proved)
require at least one test and all listed tests to pass; failed or skipped
checks block promotion. Numerical-only results may preserve failed exploratory
tests but cannot be upgraded by classification. The classifier requires the
explicit output of result validation and fails closed when it is omitted.
These gates establish result-record integrity only; they do not independently
verify numerical certificates or paper-to-formalization correspondence.

An omitted `proof_artifacts.interval_arithmetic_kind` keeps the legacy positive
integer `interval_precision_bits` requirement. Explicit `finite-precision`
uses the same rule; `exact-rational` requires the precision field to be absent.
All existing evidence checks remain. The declaration does not verify the
certificate's rational inputs or discharge PDE hypotheses; see the
[exact-arithmetic receipt contract](NS-MOANA_EXACT_ARITHMETIC_RECEIPTS_20261207.md).

## Admission and resource policy

The planner in `moana_admission.py` is a pure function: it does not contact hosts, launch jobs, transfer artifacts, or acquire leases. It fails closed when dispatch is disabled, operator approval is absent, identity attestation or a signed heartbeat is missing, the private route/handshake/transfer-cost path is unverified, telemetry is missing/stale/non-finite/over limits, persistent scratch is unavailable, a worker is busy, worker IDs are duplicated or their signed roles do not match the coordinator's exact canonical roster, or the kernel ABI/digest is unverified. The current requested logical compute roster is `x24-01` through `x24-04`; this is a four-slot requirement, not evidence of four connected workers. The latest read-only identity refresh found only two physical `.24xlarge` ARM64 candidates; the other connected hosts are not X24s. The older roster containing `x24-i8g` and `lanai2` is superseded. A reachable IP or Desktop Commander device label is not an enrolled identity.

The admission function consumes attestation booleans that must be produced by the authenticated control plane after cryptographic verification. It does not itself verify signatures and must never trust booleans copied from an untrusted worker payload. Until the approved Kūkülü wrapper and signed worker configuration are restored, these fields remain unavailable and no worker can be admitted.

Default example policy:
- dispatch disabled and operator approval false; all four logical X24 slots must be present and attested;
- architecture `aarch64` and instance type suffix `.24xlarge` are independently enforced; the canonical roster pins region as well as VPC/AZ and instance identity;
- direct same-VPC EC2 traffic is permitted only with same-AZ, private application handshake, no-NAT/IGW, public-route-disabled, and transfer-cost evidence;
- direct cross-VPC EC2-to-EC2 synchronization over VPC peering or Transit Gateway is prohibited, even when the route is private; private reachability is not proof of zero data-transfer charges;
- a separate `regional_s3_gateway_mailbox` mode is available only after explicit policy opt-in. It requires the coordinator and worker in the same AWS region, a verified S3 gateway endpoint and route-table association in each VPC, pinned endpoint/bucket/KMS policy digests, a pinned object-key prefix and SHA-256 for every object, an independently verified transfer-cost path, per-object byte caps, and explicit proof that no public route, NAT/IGW path, or direct worker-to-hub sync was used. This mode is disabled in the example policy; an S3 gateway endpoint is not automatically treated as free or approved;
- same-AZ enforcement applies to direct EC2 paths; the mailbox path instead requires region agreement and separately attested local gateway routes;
- fresh signed heartbeat and telemetry no older than 15 seconds;
- load per vCPU at most 0.5; at least 64 GiB available memory; at least 32 GiB persistent scratch;
- CPU PSI some-avg10 and I/O PSI some/full-avg10 each at most 5%, zero D-state processes, root-disk use at most 85%;
- maximum one job and two CPU slots per worker;
- fleet parallel cap two; coordinator limited to one control slot and an 8 GiB job-memory budget;
- no implicit scale-up.

Each worker also needs independent CPU, I/O, memory, scratch, wall-time, and output quotas. Coordinator policy and worker policy must both pass. Invalid booleans, malformed thresholds, NaN/infinite telemetry, negative counters, stale heartbeats, and duplicate worker identities are rejected.

## Execution lifecycle

1. discover candidate;
2. enroll and pin identity;
3. attest private route and transfer-cost path;
4. verify signed heartbeat and runtime ABI;
5. evaluate telemetry and scratch availability;
6. produce a dry-run admission receipt;
7. require operator approval;
8. run one-worker smoke test;
9. validate result manifest and artifact digests;
10. expand only within the approved parallel cap.

No stage silently skips a failed gate. Cancellation, checkpoint/resume, and lease expiry must be explicit and auditable.

## Kernel modules and ARM64 optimization

A kernel module is a signed, versioned user-space research plugin behind a stable ABI. It receives only declared inputs and resource budgets. Runtime switching selects a different verified module; it does not patch executable code into an active process.

Python is the reference implementation for rapid mathematical exploration. Zig/ARM64 implementations may be added only after:
- a reference algorithm exists;
- exact or tolerance-based equivalence tests are specified;
- overflow, rounding, and floating-point behavior are documented;
- reproducible benchmarks show a material improvement;
- the module digest and toolchain are recorded.

Custom assembly is an optional optimization, never a substitute for a validated reference implementation.

## Research priority

The runtime serves the Navier–Stokes blow-up research program. It must not divert capacity to unrelated domains while the primary proof reconstruction, numerical certificate audit, and regularity analysis remain active. Broader mathematics/physics workloads can be added later through the same contracts.

## Current deployment gate

This specification does not enroll workers, establish VPC routes, authorize transfers, or start jobs. Until all four canonical worker identities and their private routes are verified and the operator approves dispatch, the fleet remains observation-only.

## Policy v6 migration and deployment gate

The admission policy example is now schema `moana-admission-policy-v6`. The canonical worker roster digest includes the AWS region, and the coordinator identity record must also attest its region. Existing v5 roster hashes are not reusable: every worker registration and the coordinator receipt must be reissued and re-attested before a v6 dry run.

The v6 planner rejects direct cross-VPC EC2-to-EC2 synchronization over VPC peering or Transit Gateway even if a cost-approval boolean is present. The legacy `allow_cross_vpc_private_sync` flag must remain false. The separate regional S3 gateway mailbox path requires an explicit opt-in plus pinned region, bucket ARN, endpoint/bucket/KMS policy digests, local route-table association, object prefix, per-object SHA-256, byte cap, and independent transfer-cost evidence. Missing or mismatched evidence blocks admission.

The example keeps `dispatch_enabled=false`, `operator_approval=false`, the four-worker roster unattested, and the mailbox opt-in false. This change updates the pure admission planner and its policy contract only. It does not enroll devices, modify AWS routes/endpoints/buckets, write live worker configuration, transfer research artifacts, acquire reservations, or start jobs. The current fleet remains observation-only until a fresh signed Kūkülü worker configuration, four canonical worker identities, coordinator attestation, and explicit operator approval are all available.
