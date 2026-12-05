# Moana Kernel: pinned X24 roles and fail-closed admission policy

**Date:** 2026-12-05  
**Status:** design and read-only preflight; not a live scheduler deployment.  
**Primary workload:** Navier–Stokes unforced DSS proof research.

## 1. Purpose

The Moana Kernel must coordinate research without turning the four X24 endpoints into four interchangeable compute workers. Their roles are pinned and non-interchangeable. The scheduler must fail closed if the authoritative roster, signed worker identity, current health, Kūkülü admission, private route, or fenced lease cannot be verified.

The machine-readable contract is in moana_x24_role_policy.json. The standard-library validator and tests are intentionally read-only: they never contact workers, acquire leases, start builds, or dispatch tasks.

## 2. Canonical topology

| Logical endpoint | Pinned role | Compute permission |
|---|---|---|
| x24-01 | Conditional compute | Only after all independent admission gates pass |
| x24-02 | Observer-only | Never |
| x24-i8g | Repository observation | Never |
| x24-original | Control-plane witness | Never |
| lanai2 | Auxiliary coordinator-compute | Outside the pinned roster; never a substitute X24 |

The X48 is the main coordinator and source of truth. The X24 roles are not inferred from hostnames, IP addresses, device aliases, or labels. A separate signed roster binding must establish which physical endpoint corresponds to each logical ID.

## 3. Admission state machine

The required state progression is:

1. **UNSEEN:** no trusted identity binding.
2. **IDENTIFIED:** canonical signed roster binding verified.
3. **ENROLLED:** signed worker enrollment and capabilities verified.
4. **HEALTHY:** fresh CPU, I/O, memory, disk, process, and capacity snapshot passes policy.
5. **ROUTED:** private VPC route attestation verified; public artifact transfer remains disabled.
6. **ADMITTED:** Kūkülü returns a positive admission receipt for the specific worker and task.
7. **LEASED:** a fenced, time-bounded lease is granted.
8. **RUNNING:** one admitted task executes within CPU, memory, wall-time, and I/O limits.
9. **RECEIPTED:** outputs, logs, hashes, exit state, and provenance are returned.

Any missing, stale, ambiguous, or contradictory evidence returns the task to BLOCKED. A role label alone never grants admission.

Only x24-01 may proceed through the compute path. x24-02, x24-i8g, and x24-original remain observation/witness endpoints even if they have spare CPU or memory.

## 4. Build and artifact controls

- Kūkülü is the required build-admission authority.
- MauiMake is the shared serial build coordinator.
- At most one admitted build runs at a time.
- No direct compiler invocation may bypass admission or MauiMake.
- Until a private VPC route is positively attested, cross-host data-plane transfer is disabled.
- GitHub may carry task IDs, status, concise summaries, and hashes only; large numerical artifacts and build outputs must not be sent through public endpoints.
- lanai2 may assist as an auxiliary coordinator-compute node, but it cannot replace any pinned X24 role.

## 5. Resource and CPU policy

The current research queue's conservative per-job ceilings are one concurrent job per worker, two CPU slots, 4 GiB memory, 600 CPU seconds, and 1,800 wall seconds. The validator rejects a queue that exceeds these ceilings.

Pause and resume thresholds, nice/ionice settings, and live health checks belong to the authenticated scheduler policy. This read-only tool does not treat a static JSON value as proof that a worker is healthy.

Python remains the reference implementation. Convert a hot path to Zig only after profiling demonstrates a real bottleneck and the Python reference has regression tests. ARM64 assembly is considered only after the Zig implementation is measured and equivalence-tested. Do not use assembly or custom kernels to bypass CPU limits.

## 6. Moana Kernel runtime boundary

The Moana Kernel is a user-space, domain-neutral research orchestrator, not a modified operating-system kernel. Runtime extensibility is provided through signed, versioned domain packs and stable interfaces:

- scheduler and admission core;
- task graph and dependency manager;
- artifact registry with content hashes and provenance;
- proof/numerics domain packs;
- Python reference kernels;
- optional Zig backends behind a versioned C ABI;
- optional architecture-specific microkernels after profiling and equivalence tests.

Swap domain packs only at task boundaries using immutable manifests and verified module versions. Do not hot-patch privileged kernel code or inject arbitrary executable code into running workers. The same scheduler trust boundary must apply when later adding other mathematics or physics.

Subagent delegation is allowed only through an authenticated, supported spawn endpoint. If no such endpoint is available, work remains on the coordinator or is queued; do not claim that a subagent was delegated.

## 7. Current deployment status

The read-only preflight found no installed Moana/Kūkülü worker executable, signed worker configuration, or active worker service on the x24-01 candidate. The canonical X48 root filesystem is full; its separate scratch volume is available for low-priority scratch research, but root-repository clones, repacks, and builds are blocked until storage is recovered.

The current queue uses host aliases such as x24-123, x24-152, x24-24, and x24-75 as preferred workers. These are not logical roster IDs and must be rejected until an authoritative signed roster binding is available. The queue's four tasks remain proposals, not admitted jobs.

No X24 compute task, build, cross-host artifact transfer, or subagent delegation is authorized by this note. This policy documents the safe path to restore them; it does not synthesize credentials or deploy a runtime.

## 8. Validation

Run:

- python3 -B validate_moana_x24_role_policy.py /path/to/queue.json
- python3 -B -m unittest -v test_moana_x24_role_policy.py

The preflight always reports dispatch_allowed=false. A positive result means only that the manifest is structurally eligible for an external signature/admission verifier; it is never a dispatch authorization.
