# Moana Kernel: pinned four-X24 roles and fail-closed admission

Date: 2026-12-06
Status: operational design/roster audit only; staging package is non-deployed and no worker admission is asserted.
Source inspected: /home/ubuntu/ns-research-scratch/moana-kernel-staging-v2-audit-20261206/README.md, V3 pinned-roster task manifest, V2 admission design and the 60-minute resource-guard log.

## Correct architecture

Moana Kernel is a user-space modular research runtime, not a Linux kernel module. Keep Python as the orchestration/reference layer, the versioned C ABI as the stable plugin boundary, and Zig as an optional compute implementation after a measured bottleneck is demonstrated. Module replacement is task-boundary-only: quiesce, validate ABI/schema and artifact hashes, run canary, atomically switch registry, retain rollback. Never live-patch the operating-system kernel. ARM64/Graviton assembly is a later measured optimization, not a prerequisite for the present analytic research.

## Pinned four-X24 roster

The current pinned roster is role-specific; it is not four interchangeable compute workers.

| Canonical slot | Permitted role | Current permission |
|---|---|---|
| x24-01 | Conditional compute | Disabled pending signed identity, fresh resource receipts, private-route attestation, task-bound lease, build admission if needed, and explicit Reservation 242 release |
| x24-02 | Observer only | CPU/memory/disk/PSI/status reads; no compute, file writes or repository mutation |
| x24-i8g | Repository observation | Read-only repository/certificate provenance inspection; no compute or writes |
| x24-original | Control-plane witness | Roster, lease and reservation attestation only; no compute or repository writes |

lanai2 is auxiliary coordinator-compute outside this pinned roster; it is not a substitute fourth X24. x48 remains the canonical integration/control-plane hub. The observed gary-i8g48 hostname is not sufficient to assert that it is the canonical x24-i8g worker without a signed identity crosswalk. Do not infer instance roles from hostnames, private IPs, or availability alone.

## Admission protocol

A compute task may be admitted only when every independent gate is satisfied:
1. Owner-signed identity crosswalk binds canonical slot, device ID, EC2 instance ID, boot ID, machine fingerprint, role-map digest and fencing epoch.
2. A trusted receipt verifier validates signed, fresh, non-replayed worker identity and resource snapshots.
3. Two fresh resource samples meet CPU, memory, disk, PSI and active-job thresholds; use the stricter of the live gate and task budget.
4. The private VPC route is attested with exact source/destination subnet and route-table digest; no NAT, Internet Gateway, public IP, or public-network fallback.
5. A task-bound lease binds exact repository commit, input manifest, command digest, output path, cancellation token and CPU/memory/wall-time budgets.
6. Kūkülü worker admission, MauiMake serial build admission (only if a build is required), and explicit Reservation 242 release are independently confirmed.
7. The task is assigned to a permitted role. Fan-out is at most one compute task per admitted compute worker; the current roster has only one conditional compute slot.

The V2/V3 admission files are pure decision/staging models. Signature booleans supplied by callers are not signatures; trust-store provenance and durable replay protection must be wired before deployment. No manifest field, local validator pass, or receipt-shaped JSON can open a dispatch gate by itself.

## Current execution disposition

The staging manifest records all tasks as unassigned and gates closed. The 60-minute guard log from 03:55–04:55 UTC on 6 December repeatedly recorded NO_DISPATCH_NO_BUILD_NO_TRANSFER_NO_GIT_WRITE; it observed /home free space near 2.6–2.9%, /dev/shm free space 0%, and CPU utilization reaching approximately 99.8% during one sample. The guard correctly kept dispatch inadmissible. This is historical evidence, not a claim about the exact current utilization.

During the present session, the X24 candidate showed elevated load and the X48 repository host had competing CPU-heavy processes and an existing dirty checkout. No Moana workers or subagents were dispatched, no cross-instance artifacts were transferred, and no VPC route was changed. The two mathematical notes were published via the GitHub connector, not synchronized between X48 and X24 over an unverified route.

## Navier–Stokes work assignment

The near-term split should be:
- X48 local: analytic proof development, theorem ledger, weak-form moving-test derivation, and integration of reviewed notes.
- x24-01 (only after admission): one bounded validated-numerics job for DSS residual/tail coefficient verification; 1 CPU, 2 GiB, 1 task, bounded wall time.
- x24-02: observer-only resource receipts.
- x24-i8g: read-only check for public release of the Alpöge–Buckmaster certificate, exact hash, schema and verifier.
- x24-original: witness-only roster/lease/Reservation 242 attestation.

Do not distribute duplicate copies of the same repository or large artifacts through public Internet routes. After private-route attestation, transfer only hash-addressed inputs and outputs over the verified VPC path. Until then, keep work local or use GitHub as the explicitly authorized repository service; do not claim private VPC synchronization.

## Domain expansion and Moana Kernel

Navier–Stokes unforced blow-up remains the only active domain. Numerical PDE and formal verification are cross-cutting capabilities. Algebra, geometry/topology, mathematical physics, statistical physics, quantum mechanics, relativity/gravity and optimization/control remain dormant until the primary objective reaches an independently verified milestone and the user explicitly approves activation.

## Release checklist

- [ ] Signed canonical identity crosswalk and boot/fencing epochs
- [ ] Private VPC route attestation
- [ ] Two fresh resource samples with disk and /dev/shm above thresholds
- [ ] Trusted receipt verifier wired to admission dataclasses
- [ ] Durable replay protection
- [ ] Task-bound lease and cancellation path
- [ ] Kūkülü admission and MauiMake serial slot where applicable
- [ ] Explicit Reservation 242 release
- [ ] Role-specific permissions and one-task fan-out tested
- [ ] Cross-language Python/Zig/C ABI tests and canary/rollback tested
- [ ] Independent review before deployment

Disposition: Keep Moana in fail-closed staging. The current role contract deliberately does not permit running compute on all four X24 slots. Do not relax the roster or dispatch gates to satisfy a desired fan-out count.
