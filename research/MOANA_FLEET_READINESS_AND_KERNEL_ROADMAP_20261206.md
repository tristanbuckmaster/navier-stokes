# Moana four-x24 fleet readiness and Moana Kernel roadmap

Date: 2026-12-06 UTC  
Role: operational companion to the Navier--Stokes research programme.  
Priority: unforced 3D Navier--Stokes blow-up remains the primary research objective; Moana is the resource-control and reproducibility platform.

## 1. Target topology

The intended topology is one X48 coordinator and four X24 workers:

| Role | Logical identity | Responsibility |
|---|---|---|
| Coordinator | X48 | Queue construction, admission, task assignment, result validation, Git integration |
| Worker 1 | X24-1 | Independent certificate/profile research |
| Worker 2 | X24-2 | Independent analysis and interval verification |
| Worker 3 | X24-3 | Independent numerical and spectral work |
| Worker 4 | X24-4 | Independent proof audit and regression work |

The worker identities must be bound to verified cloud instance metadata, not inferred from hostnames or CPU counts. Each worker must prove its instance type, instance ID, region, availability zone, VPC ID, subnet, private address, storage state, and heartbeat.

The admission module is intentionally all-or-nothing for the four-worker research wave. Do not dispatch a partial wave merely because one or two workers are reachable.

## 2. Network contract: no public egress for worker synchronization

The data plane must use private connectivity only:

1. Same-VPC private paths are preferred.
2. If workers occupy different VPCs, direct EC2-to-EC2 synchronization is prohibited. Use only the approved same-region S3 gateway-mailbox path, after verifying the gateway endpoint, bucket region, route table, IAM policy, encryption and object lifecycle.
3. Do not use NAT gateways, internet gateways, public IPs, public S3 endpoints, or cross-region object copies for worker synchronization.
4. Every artifact is content-addressed, hashed, compressed, chunked and immutable once published.
5. Workers receive task manifests and required inputs; they return result artifacts and signed/hash-bound receipts. They do not synchronize whole working trees.

A private IP route alone is not proof of a same-VPC path. VPC IDs, subnet/route-table identity and endpoint evidence must be captured before admission. Unknown topology means deny dispatch.

## 3. Resource admission contract

Use the thresholds already implemented by moana_admission.py and moana_resource_governor.py. Do not weaken them to force a research wave.

At minimum, each worker must have:

- verified X24 instance type and unique worker identity;
- healthy agent heartbeat and a readable task/result mailbox;
- sufficient root, home and scratch storage;
- acceptable CPU and I/O pressure;
- no conflicting high-priority workload;
- a private network path satisfying Section 2;
- an explicit per-worker CPU-slot budget and at most one active research job.

The coordinator must retain CPU, memory, storage and I/O headroom for queue control, verification, result merging and recovery. Python search and orchestration are low-priority; move only profiled hot loops to Zig. Never saturate all available cores merely because they exist.
## 4. Last observed fleet readiness

The last read-only fleet inspection in this work block found the following. This is an operational snapshot, not a claim that the state cannot have changed; refresh it immediately before any dispatch.

| Component | Last observation | Admission |
|---|---|---|
| X48 coordinator | Host reachable; local Moana coordinator/worker identity capture was incomplete because the expected worker configuration was missing | Coordinator-only; no worker fan-out |
| X24-1 | Reachable, but root filesystem was full and I/O pressure was high; worker identity capture was incomplete | Deny |
| X24-2 | Offline | Deny |
| X24-3 | Offline | Deny |
| X24-4 | Reachable, but root filesystem was full and scratch storage was heavily used; worker identity capture was incomplete | Deny |

No complete four-worker identity roster or verified VPC/AZ topology was available. Consequently, zero X24 jobs were dispatched. No cross-VPC transfer was attempted.

This is the correct fail-closed outcome. Do not bypass missing identity, storage, pressure, heartbeat or network evidence. In particular, do not infer that a reachable private IP proves that AWS egress is avoided.

## 5. Recovery checklist before enabling a four-worker wave

1. Restore X24-2 and X24-3 and verify their agents are online.
2. Free root storage on X24-1 and X24-4; verify filesystem usage and inode headroom. Preserve the research worktrees while cleaning only known disposable caches/logs.
3. Verify scratch capacity and I/O pressure on all four workers.
4. Provision the missing worker identity manifests from authenticated instance metadata. Record instance ID, exact instance type, region, AZ, VPC, subnet, private IP and heartbeat.
5. Verify the private network path for each X48-to-worker route. If VPCs differ, prove the approved same-region S3 gateway-mailbox route and disable direct EC2 synchronization.
6. Run the read-only fleet audit and the Moana admission/resource-governor tests.
7. Produce a complete four-worker admission receipt. Only then create the queue wave and assign bounded tasks.

The recovery process must not delete user worktrees, uncommitted research or existing results. Disk remediation is a separate, explicitly reviewed operation.

## 6. Moana Kernel: versioned runtime architecture

The long-term Moana Kernel should support research domains beyond Navier--Stokes while keeping the current blow-up programme as the priority workload.

### Core design

- A small Zig coordinator/runtime owns task lifecycle, resource budgets, cancellation, checkpoint metadata, hashing and result receipts.
- Domain modules use a stable, versioned C ABI. Python is the high-level search/orchestration interface; Zig owns profiled numerical kernels and deterministic inner loops.
- A module is selected or replaced only at a task boundary. Never hot-swap executable code underneath an active task.
- Each module declares ABI version, module hash, domain ID, input/output schema hashes, required CPU features, memory/scratch budgets and checkpoint format.
- The host validates module hashes and compatibility before loading. Workers run bounded tasks with explicit cancellation and no ambient credentials.
- A portable Zig implementation is the baseline. Graviton/AArch64-specific vectorization or assembly is introduced only after profiling demonstrates a material bottleneck and a portable reference implementation exists.

### Research-domain modules

The same runtime can later host independently versioned modules for:

- Navier--Stokes profiles, PDE solvers and spectral analysis;
- interval arithmetic and computer-assisted proof verification;
- formal proof checking and theorem dependency audits;
- numerical linear algebra and eigenvalue/resolvent computations;
- broader mathematics and physics research.

Domain modules must not share mutable global state. Every result records the exact module hash, ABI version, source revision, input hashes, arithmetic mode, resource budget and validation receipt.

### Scheduling policy

The X48 coordinator partitions queues into small, independently verifiable jobs. Workers receive one lease at a time, bounded by the admission policy. A job is retried only when its lease expires or a failure receipt is recorded; duplicate active work is prohibited. Large numerical searches are checkpointed and use deterministic seeds.

For the current Navier--Stokes programme, the first modules should be certificate reconstruction, interval verification, DSS spectral/profile analysis and independent proof audit. Kernel expansion into unrelated domains is deferred until it does not compete with the primary objective.
## 7. Implementation milestones

1. **Fleet identity and readiness:** complete four-worker manifests, private-route evidence, heartbeats and storage/pressure admission.
2. **Mailbox protocol:** immutable hashed task envelopes, artifact chunks, result receipts and lease/cancellation semantics.
3. **Kernel ABI v1:** Zig core and C-compatible plugin descriptor, plus a Python reference host and a mock plugin test.
4. **Worker isolation:** bounded process execution, memory/scratch budgets, CPU-slot admission and safe task-boundary module replacement.
5. **Acceleration:** profile the certificate and spectral workloads; port only hot loops to Zig; benchmark portable AArch64 builds before considering assembly.
6. **Domain expansion:** add new math/physics modules behind the same ABI without changing the core scheduler.

## 8. Current operational decision

The four-X24 wave remains **not admitted** until all four workers are online, their identity manifests are complete, storage and pressure checks pass, and the no-egress private path is proven. The X48 host remains the coordination and low-priority verification hub.

This report documents the required topology and current blockers. It does not authorize bypassing admission, invent worker metadata, or claim that any X24 task was dispatched.


## 9. Machine-readable fleet contract

The companion file moana_four_x24_contract_v1.json is the versioned, sanitized contract for this topology. It deliberately contains no instance IDs, private IPs, VPC IDs, credentials or live heartbeat values; those belong in authenticated per-worker observations and must be refreshed at admission time.

Run check_moana_four_x24_contract_v1.py to validate the static contract. The test enforces the exact four-worker roster, two CPU slots and one active job per worker, fail-closed admission, identity evidence, private-only network paths, immutable content-addressed artifacts, and task-boundary-only Zig module replacement. It does not claim that the live fleet is currently admitted.


## 10. Worker identity manifest schema

The worker identity contract is now machine-checkable:

- moana_worker_identity_v1.schema.json defines the JSON Schema for the four X24 worker identities, authenticated identity-source declaration, VPC/route evidence, private-only path, heartbeat, concurrency cap and canonical SHA-256 manifest digest.
- moana_validate_worker_identity.py is a standard-library-only offline validator. It checks format, private IPv4, same-VPC equality or same-region S3 gateway requirements, no public/direct-cross-VPC/cross-region synchronization, heartbeat freshness, worker concurrency and canonical digest.
- test_moana_worker_identity.py exercises valid same-VPC and regional S3 mailbox manifests plus negative cases.

The validator makes no AWS calls. The identity_source field and SHA-256 digest are not authentication: X48 must independently compare the instance ID/type, VPC, subnet, route table, endpoint, region and IAM/encryption evidence against authenticated cloud metadata before admission. A syntactically valid manifest alone never admits a worker.
