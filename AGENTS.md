# Repository agent instructions

## Canonical integration target

- Canonical repository: https://github.com/MatthewUtzig/navier-stokes
- Canonical integration branch: main.
- X48 is the designated integration hub. X24 machines are task workers only when their signed identity, role, route, lease, and resource admission are verified.
- Never silently switch to another fork. Any external fork or repository is a source for audit only until its work is independently validated and proposed to the canonical repository.

## Before starting a task

1. Resolve the current remote main SHA; do not trust a stale local main.
2. Read research/MASTER_PROMPT.md, research/MASTER_STATUS_2026-12-05.md, and research/TASK_LEDGER.json.
3. Inspect open PRs, recent commits, and existing task claims to avoid duplicate work.
4. Claim one task ID in the task ledger or coordinate with the master chat before editing overlapping files.
5. Use an isolated worktree and a unique branch. Never work in another chat's checkout or branch.

### Resuming from a handoff

Treat saved checkpoints and chat handoffs as historical context. Before
carrying forward a hold or release, identify the exact project, resource,
operation, governing authority, and fresh observation. A newer copy or
multiple notes citing one another do not supply fresh evidence.

Check Git publication against the intended GitHub repository and exact PR,
target branch, and reviewed head. Respect a current operator restriction
that explicitly covers that action. Use the live authenticated scheduler or
tracker for fleet claims and shared record changes. If one authority is
unavailable, defer the operations that require it and continue independent
work through its normal checks. Record current restrictions separately from
historical notes in the next handoff.

Branch convention:
research/NS-XX-short-topic-YYYYMMDD

## Mathematical evidence requirements

Every mathematical contribution must state:

- Exact theorem or conjecture, definitions, domain, regularity, boundary conditions, and all hypotheses.
- A complete proof or an explicitly labelled conditional argument.
- Dependencies on earlier lemmas and the exact version/commit containing them.
- Equality cases, sign assumptions, limiting cases, and known counterexamples.
- Reproducible validation, including commands and outputs.
- What the result does not prove and the next missing implication.

Evidence labels:

- R0: conjecture or exploratory calculation.
- R1: derived mathematical result with stated hypotheses.
- R2: independently checked mathematical result.
- R3: validated computational certificate with reproducible inputs.
- R4: formally verified theorem with clean build and axiom/sorry audit.
- R5: independently reproduced end-to-end blow-up proof.

A unit test, numerical experiment, merged PR, or conditional lemma does not by itself establish R3, R4, or R5. Never claim that Navier–Stokes blow-up is proved unless the complete unforced PDE argument from smooth divergence-free finite-energy initial data to finite-time breakdown is established.

## Git and publication rules

- Do not push directly to main.
- Commit only task-owned files on the task branch; do not stage unrelated changes.
- Push the branch and open a PR against the latest main.
- PRs must include the task ID, base SHA, theorem statement, proof, dependencies, validation, evidence label, limitations, and remaining obligations.
- Review the exact PR head and rerun relevant checks before merging.
- Merge only the reviewed head SHA. Do not merge when required checks fail, the mathematical hypotheses are unclear, or the branch duplicates another task.
- Never force-push, rewrite another chat's branch, or merge an alternate fork without explicit review.

## Moana fleet and distributed execution

- X48 is the coordinator and final integration hub.
- Use only the latest signed worker roster and role policy. A proposed role map in an open PR is not an active authorization.
- Never infer canonical worker identity from hostname, IP address, device order, or a chat label.
- The proposed pinned topology is one conditional compute role and separate observer/repository-observer/control-plane-witness roles. Only the latest merged and signed policy is authoritative.
- Fail closed if identity, private VPC route, signed/fenced lease, task-manifest binding, resource telemetry, or worker service state is missing or stale.
- A lease must bind task ID, task-manifest digest, code revision, input digests, resource budget, worker identity, and fencing epoch.
- Require fresh resource samples and all policy thresholds before dispatch. Include CPU and I/O PSI, load per CPU, memory, root/home/scratch capacity, shared-memory capacity, and D-state process count.
- Do not bypass admission to use a worker. Do not transfer research artifacts between X48 and X24 unless the private VPC route is attested; avoid public AWS egress.
- Observers may inspect or verify only within their pinned capabilities; do not give them compute jobs.

## Performance and Moana Kernel

- Profile before optimizing. Convert Python hot paths to Zig only when measurements show a real CPU bottleneck; do not convert proof code merely for appearance.
- Keep Python for search/prototyping and exact symbolic work; use Zig through a versioned, tested ABI for finalized hot kernels.
- Require deterministic reference equivalence, bounded resource use, immutable artifact hashes, and rollback before runtime hot-swapping.
- Architecture-specific ARM assembly is permitted only after profiling demonstrates a benefit and correctness tests cover it.
- Moana Kernel is a user-space research runtime, not an operating-system kernel.

## Delegation and reporting

- Use subagents only when an actual delegation tool is available. Never claim work was delegated when no agent was spawned.
- Every task report must include commit SHA, PR URL, validation output, evidence level, unresolved gaps, and next task.
- The master chat resolves duplicate claims, integrates results, maintains the proof dependency graph, and updates the status ledger.
