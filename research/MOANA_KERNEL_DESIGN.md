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
- **Data plane:** private VPC transport for worker-to-hub and worker-to-worker artifacts. Do not move large artifacts between X24 and X48 through public endpoints.
- **GitHub:** source history, review, PRs, and durable research publication; not a substitute for private worker artifact transport.

Do not infer a logical worker identity from a hostname or IP alias. Resolve each endpoint against the authoritative fleet roster.

## 3. Current restoration blocker

The X48 currently has a local file under ~/.config/moana-fleet, but no installed moana-fleet executable. Its last advisory record says:
- candidate_workers is empty;
- dispatch_authorized is false;
- dispatch_state is invalid_capture;
- no capacity was reserved, no lease acquired, and no job submitted;
- the reason is FileNotFoundError for moana-fleet.

The local policy is schema moana.policy.v1 and currently limits a local job to one CPU slot, 8 GiB memory, one concurrent job, 30-second leases, and 900 seconds wall time. It requires at least 16 GiB available memory, 32 GiB free scratch, CPU/IO PSI below 10, load per CPU below 0.75, and a mounted /mnt/voltmp scratch root. This is a local X48 policy, not an authenticated X24 worker policy.

The last Moana test log reports 26 tests passing, but those tests do not establish that the live scheduler, authenticated worker enrollment, or dispatch path exists. The installed fleet documentation says not to replace the missing authenticated Kūkülü admission path with direct SSH, arbitrary compiler launches, or a generic/legacy moana-fleet wrapper.

Therefore: **no worker dispatch until the approved runtime, signed worker configurations, canonical identities, fresh health, and fenced leases are restored.** Do not synthesize credentials, tokens, schemas, or worker identities.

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
2. Restore signed worker enrollment and map all four X24 endpoints to canonical roster identities.
3. Verify each worker's fresh health, load, CPU/IO PSI, memory, scratch, active processes, VPC routes, queue, and fenced lease.
4. Implement a coordinator adapter that dispatches only through the authenticated scheduler contract.
5. Add content-addressed VPC artifact transfer with hashes and resumable receipts.
6. Add independent worktree-based agent tasks and merge gates.
7. Add Python reference kernels; profile before adding Zig; profile again before ARM64 assembly.
8. Add other math/physics domain packs only after the Navier–Stokes proof pipeline is reproducible.

## 9. Live fleet snapshot for this session

The connected X48 host is gary-i8g48 (OS hostname ip-10-75-48-74), 192 CPUs, load about 59, 11 D-state processes, and approximately 568 GiB available memory. It is suitable as a low-priority coordination hub, not a reason to launch a large simulation.

The four online X24 candidates observed were:
- ip-10-74-16-123: 64 CPUs, load about 1.65, zero D-state processes, about 923 GiB free on its scratch volume; best current compute candidate, but not authenticated for dispatch.
- ip-10-74-16-24: 96 CPUs, load about 8.66, six D-state processes; light work only.
- ip-10-74-16-152: 96 CPUs, load about 34.66, 27 D-state processes; paused.
- ip-10-75-48-125: 64 CPUs, load about 31.14, 23 D-state processes; paused.

These are observed endpoints, not verified logical worker identities. No VPC artifact transfer or worker job was launched.

**Conclusion:** preserve the X48-as-hub / X24-as-workers design, but keep dispatch fail-closed until authenticated Moana/Kūkülü admission is restored. The Moana Kernel remains a modular, versioned scientific runtime design; the Navier–Stokes proof remains the primary objective.
