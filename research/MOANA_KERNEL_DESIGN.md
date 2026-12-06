# Moana Kernel: research-runtime architecture and fleet restoration plan

**Date:** 2026-12-05
**Status:** design specification only; no runtime deployment or worker dispatch authorized.
**Priority:** secondary infrastructure track. The immediate scientific objective remains the unforced 3D Navier–Stokes blow-up problem.

## 1. Meaning of “Moana Kernel”

Moana Kernel should be a modular scientific-research runtime, not a replacement or hot-patched Linux kernel. It should let the same research task run through interchangeable, versioned compute backends while preserving a single auditable task and artifact contract.

The first supported workload is Navier–Stokes profile analysis, exact-rational proof checks, validated numerics, and Lean verification. Later domain packs may add other areas of mathematics and physics without changing the scheduler's trust boundary.

## 2. Intended topology

- **X48:** coordinator, source-of-truth task graph, review/merge hub, and content-addressed artifact registry.
- **Four X24 workers:** isolated compute workers after each machine's canonical identity, enrollment, live capacity, and private route are authenticated.
- **Control plane:** signed worker enrollment, policy, queue, lease, health, cancellation, and result receipt.
- **X24 worker data plane:** bulk artifacts may move between X24 workers only after their same-VPC membership, private addresses, route tables, security groups, network ACLs, and DNS are verified.
- **X48↔X24 data plane:** X48 and the X24 fleet are treated as separate VPCs. Bulk transfer is disabled until an approved private inter-VPC route (the actually provisioned VPC peering, Transit Gateway, or PrivateLink path) is verified end-to-end. Never fall back to public IPs, Internet Gateway, NAT, or public object-storage endpoints.
- **Metadata mailbox:** GitHub may carry small immutable control-plane records only: source commit/tree hashes, task manifests, compact summaries, and signed result receipts. Never send numerical arrays, checkpoints, large logs, or certificate payloads through GitHub/public endpoints.
- **Cost gate:** private addressing does not imply zero AWS transfer cost. Record region/AZ, route, and expected transfer billing; verify cross-AZ, cross-region, peering, or Transit Gateway charges before bulk transfer.
- **GitHub:** source history, review, PRs, and durable research publication; not a substitute for private bulk artifact transport.

Do not infer a logical worker identity from a hostname or IP alias. Resolve each endpoint against the authoritative fleet roster.

## 3. Current restoration blocker

A previous advisory recorded a local file under ~/.config/moana-fleet, but the approved shared tracker path /mnt/voltmp/moana-tracker-20261117/moana/run.py was absent on the X48 and the three inspected X24 candidates during this session. The moana-fleet and kukulu executables were not found on those endpoints. No signed worker configuration was found at ~/.config/kukulu-fleet/worker.json, ~/.config/moana-fleet/worker.json, or /etc/moana-coordinator-compute/worker.json on the inspected candidates.

The previously recorded moana.policy.v1 limits (one CPU slot, 8 GiB memory, one concurrent job, 30-second leases, 900 seconds wall time, plus the recorded health thresholds) are historical local settings only. They are not an authenticated X24 admission policy and do not authorize dispatch. The last Moana test log reports 26 local tests passing, but those tests do not establish a live scheduler, signed worker enrollment, or an operational dispatch path.

The connected-device registry exposes three X24 candidates; the expected fourth canonical X24 identity is not present. A separate 64-vCPU ARM64 host at ip-10-75-48-125 is online but is not authenticated as a canonical X24 worker. The X48↔X24 private inter-VPC route has not been verified in this session.

No subagent-spawn endpoint is exposed at the current tool surface. Do not claim delegation or dispatch. The installed fleet documentation says not to replace the missing authenticated Kūkülü admission path with direct SSH, arbitrary compiler launches, or a generic/legacy moana-fleet wrapper.

Therefore: **no worker dispatch until the approved runtime, signed worker configurations, canonical identities, fresh health, verified private route, and fenced leases are restored.** Do not synthesize credentials, tokens, schemas, or worker identities.

## 4. Job and artifact contract

Every task should carry an immutable manifest containing:
- task ID, parent task ID, branch/worktree, and exact repository commit;
- source-tree hash, input hashes, parameter set, deterministic seed, and toolchain lock;
- requested CPU, memory, scratch, I/O, wall-time, and output limits;
- required VPC route and authenticated worker identity;
- execution command, tests, expected outputs, and proof classification;
- result hashes, logs, exit status, and a signed worker receipt.

Artifacts are content-addressed and immutable. A task may publish only into its assigned result namespace. Promotion to the research branch requires independent review and reproducibility.

## 5. Subagent/work-item model

When a supported agent-dispatch endpoint is available, split work into independent, bounded tasks:
1. profile-equation and asymptotic derivation;
2. certificate schema and interval-verifier audit;
3. Lean statement-to-paper correspondence;
4. numerical candidate and tail validation;
5. fleet/runtime engineering.

Each task gets its own worktree, branch, file allowlist, resource manifest, and completion receipt. No two agents edit the same working tree. The coordinator reconciles and reviews commits; an agent's “completed” status is not proof of correctness.

At the present tool surface no subagent-spawn endpoint is exposed. Do not claim that work was delegated when only a local work queue or advisory was used.
## 6. Compute backends and the Zig/Python boundary

- **Python reference backend:** authoritative exploratory implementation and readable reference for research algorithms.
- **Zig acceleration backend:** optional only after profiling identifies a sustained CPU-bound hot loop. Use Zig/Python interop through a stable C ABI or supported extension boundary.
- **ARM64/Graviton specialization:** add vectorization or hand-written assembly only after a reproducible benchmark shows a meaningful gain over optimized Zig.
- **Parity gate:** compare deterministic outputs against the Python reference, with exact rational or outward-rounded interval checks where proof-critical. Preserve the Python implementation as the oracle.
- **Promotion:** a kernel backend is versioned, hashed, signed, benchmarked, tested, and rolled back atomically. Never replace a running worker's code by mutating the OS kernel or swapping unreviewed machine code.

No conversion is justified merely because a machine is busy. The exact-rational research checks in this session were tiny and did not create a CPU bottleneck.

## 7. Mathematical proof artifact pipeline

The runtime should preserve the chain
\[
\text{paper theorem}\to\text{formal statement}\to
\text{certificate schema}\to\text{interval verifier}\to
\text{reproducible receipt}.
\]
For Navier–Stokes:
- exact-rational identities and algebraic lemmas;
- interval-arithmetic profile and tail certificates;
- Lean proof source and pinned toolchain;
- finite-box quadrature with certified exterior-tail budgets;
- residual, periodic-closure, incompressibility, and pressure checks;
- a theorem ledger distinguishing conditional results from a complete smooth-data blow-up proof.

A numerical plot or ordinary floating-point residual is exploratory evidence only.

## 8. Implementation sequence

1. Restore the official Moana runtime and Kūkülü control-plane wrapper from its authoritative source.
2. Restore signed worker enrollment and map all four X24 endpoints to canonical roster identities; verify the X48 coordinator identity separately.
3. Verify X24-to-X24 same-VPC routing and the X48-to-X24 private inter-VPC route. Check private IPs, route tables, security groups, network ACLs, DNS, flow logs, and the absence of public/NAT fallback; record AZ/region and expected transfer costs.
4. Verify each worker's fresh health, load, CPU/IO PSI, memory, scratch, active processes, queue, and fenced lease. Do not dispatch on stale telemetry.
5. Implement a coordinator adapter that dispatches only through the authenticated scheduler contract.
6. Add content-addressed private-VPC artifact transfer with hashes and resumable receipts. Keep GitHub to compact metadata and signed receipts, never bulk numerical artifacts.
7. Add independent worktree-based agent tasks and merge gates only after an authenticated agent-dispatch endpoint exists.
8. Add Python reference kernels; profile before adding Zig; profile again before ARM64 assembly.
9. Add other math/physics domain packs only after the Navier–Stokes proof pipeline is reproducible.

## 9. Historical fleet snapshot (superseded by the 19:20 identity refresh)

The connected X48 coordinator is gary-i8g48 (OS hostname ip-10-75-48-74), ARM64/aarch64, 192 vCPUs, and approximately 1.5 TiB RAM. At inspection, load average was about 81.10; I/O pressure reported avg10 about 7.37 for some and 6.55 for full. Keep it to coordination and one-core low-priority diagnostics; do not launch large simulations while competing Git and process activity remains.

Three canonical X24 candidates were visible in the connected-device registry:
- ip-10-74-16-123: 64 CPUs, load about 1.69, I/O pressure near zero; still not authenticated for dispatch.
- ip-10-74-16-152: 96 CPUs, load about 36.18, I/O pressure avg10 about 53.4 for some and 53.2 for full; paused.
- ip-10-74-16-24: 96 CPUs, load about 4.11, I/O pressure avg10 about 0.26; still not authenticated for dispatch.

An additional host, ip-10-75-48-125, has 64 CPUs and ARM64 architecture, but load about 39.55 and I/O pressure avg10 about 30.56. It is not authenticated as a canonical X24 worker and remains paused. The expected fourth canonical X24 identity was not present in the connected-device registry.

The topology record places the X24 workers in a shared VPC and the X48 coordinator in a separate VPC, but route tables, security groups, network ACLs, DNS, and the private inter-VPC path were not verified during this snapshot. Keep all X48↔X24 bulk transfer disabled until that path and its cost are verified. The shared Moana tracker runtime and signed worker configs were absent on the inspected hosts. No worker job, subagent task, or VPC artifact transfer was launched.

**Conclusion:** preserve the X48-as-hub / X24-as-workers design, but keep dispatch fail-closed until authenticated Moana/Kūkülü admission is restored. The Moana Kernel remains a modular, versioned scientific runtime design; the Navier–Stokes proof remains the primary objective.

## 2026-12-05 admission hardening: fail-closed four-worker federation

The reference admission planner now enforces the operational constraints below. It is a pure policy evaluator and planner; it does not contact instances, spawn processes, or launch jobs.

- The worker roster must contain exactly four unique, pinned x24 identities. All four must pass admission before any task is assigned; partial-pool dispatch is forbidden.
- Each worker must present a verified instance identity, attestation digest, private application handshake, route-evidence digest, and fresh telemetry snapshot.
- Required resource evidence includes load per vCPU, CPU PSI, I/O PSI (some and full), D-state count, available memory, scratch free space, root-disk utilization, CPU slots, active-job count, and telemetry age. Missing, malformed, non-finite, or stale metrics fail closed.
- Default worker limits are load1/vCPU <= 0.5, CPU PSI <= 5%, I/O PSI some/full <= 5%, D-state processes = 0, available memory >= 64 GiB, scratch >= 32 GiB, root-disk use <= 85%, telemetry age <= 15 seconds, two CPU slots, and one active job per worker.
- The x48 coordinator is control-plane only: one CPU slot, at most one control job, at most 8 GiB job memory budget, and its own fresh resource/identity evidence must pass the coordinator envelope.
- The dispatch cap is two concurrent jobs across the four workers. The coordinator is never counted as a compute worker.
- Same-VPC private transport is the default. Cross-VPC sync remains disabled unless an operator explicitly enables it and the worker supplies verified private route evidence, same-AZ placement, no NAT/IGW data path, a private application handshake, no public route, and explicit transfer-cost approval.
- The checked-in example policy intentionally has dispatch disabled and operator approval disabled. Placeholder identities and null telemetry values are not admissible.

The current fleet has not produced a complete four-worker attested roster and the x48-to-x24 private data path has not been approved by the admission evidence. Therefore this change does not authorize dispatch. It hardens the planner so that incomplete registration, pressure, stale telemetry, or unverified VPC routing cannot silently become a job assignment.

The planner coordinates deterministic compute-task manifests; it does not expose an LLM subagent-spawn API. No subagent or worker job is claimed to have been launched by this documentation or code change.



## 10. Current identity and route correction — 2026-12-05 20:10 UTC

The later read-only identity refresh supersedes the earlier three-candidate count in section 9: only two connected physical m8gd.24xlarge ARM64 X24 candidates were identified. The other connected ARM64 hosts are r8gd.16xlarge and i4g.16xlarge; the x86 host is m7i.4xlarge. Four logical X24 slots remain the requested policy, not the observed fleet size. No signed enrollment maps the two physical candidates to canonical worker IDs.

The current example policy supports same-VPC transport or cross-VPC VPC peering/Transit Gateway only with private route, private application handshake, no NAT/IGW data path, public route disabled, same-AZ, and explicit transfer-cost evidence. Dispatch and operator approval remain false. The X48-to-X24 private route is still unverified; no worker task or bulk transfer is authorized.


## 2026-12-06 four-X24 operational contract

The machine-readable topology and no-egress rules are maintained in moana_four_x24_contract_v1.json. The current readiness snapshot and worker-recovery checklist are in MOANA_FLEET_READINESS_AND_KERNEL_ROADMAP_20261206.md. These documents codify the existing fail-closed admission model: X48 coordinates; all four X24 workers must be verified; direct cross-VPC EC2 synchronization and public egress are denied; a same-region S3 gateway mailbox is the only approved cross-VPC artifact path after endpoint, route, IAM and encryption verification.

The Moana Kernel remains a supporting platform for the Navier--Stokes objective. Its Zig/C-ABI modules are versioned and replaceable only at task boundaries. Python remains the orchestration/search layer; AArch64 assembly is considered only after profiling. The current four-worker fleet is not admitted until live identity, storage, pressure, heartbeat and private-route evidence all pass.


## 2026-12-06 worker identity preflight

Every X24 worker manifest must validate against moana_worker_identity_v1.schema.json and moana_validate_worker_identity.py before it is passed to the live Moana admission/resource-governor path. The validator is offline and checks consistency only; X48 must independently authenticate the instance and network facts through cloud metadata and route/endpoint inspection. A manifest hash is an integrity checksum, not an identity signature.
