# Moana Kernal: four-x24 worker admission and runtime design

This directory contains a conservative admission-gate prototype for coordinating four X24 research workers from an X48 coordinator. The research roster is pinned to `m8gd.24xlarge` and `r8gd.24xlarge` instances with exactly 96 vCPUs each; 64-vCPU X16 staging machines and foreign-VPC instances do not count toward the four-worker roster. The preflight and resource governor are read-only safeguards, deliberately separate from the installed Moana/Kukulu release until its live worker schema and enrollment process are confirmed.

## Current operational finding

The x48-side Moana/Kukulu fleet health check previously failed because the expected worker configuration was missing. The four x24 candidates therefore must not be treated as registered or schedulable. The template below contains placeholders only; it does not invent worker IDs, private addresses, VPC IDs, credentials, or heartbeat data.

Run the preflight with:

    python3 preflight.py --manifest workers.template.json

The template is expected to report BLOCKED. That is the safe result until all four workers have authenticated identities, private network paths, fresh heartbeats, and resource samples. This tool never submits or dispatches jobs.

## Admission policy

The initial policy mirrors the observed four-host candidate policy:

- Require all four x24 workers to be registered and ready before enabling the fleet.
- Pin each worker to `m8gd.24xlarge` or `r8gd.24xlarge` and exactly 96 vCPUs; a 64-vCPU host cannot fill an X24 slot.
- Allow at most two active workers concurrently, not four, until resource telemetry justifies raising the limit.
- Limit each worker task to two CPU slots, one I/O slot, and 8 GiB RAM.
- Keep x48 coordinator work to one job and one CPU slot; use it for scheduling, provenance, tests, and Git integration rather than heavy numerical work.
- Refuse public-network egress. Accept either same-VPC private addressing or an explicitly verified private VPC-peering / transit-gateway route for control-plane and heartbeat traffic only.
- Require research artifacts to synchronize through versioned GitHub branches with content hashes. Direct X24-to-X48 cross-VPC artifact payload is forbidden (`cross_vpc_payload_bytes = 0`); a private route is not permission to transfer bulk payloads.
- Require unique worker IDs, private IPs, fresh heartbeats, and secret references. Never put tokens or private keys in the manifest or repository.
- Gate dispatch on CPU PSI, I/O-some PSI, full-I/O PSI, D-state process count, and available memory on both coordinator and every worker. Missing or malformed worker observations fail closed; the example policy caps full-I/O PSI avg10 at 5% and D-state processes at two.
- Measure `/home` and `/tmp` independently of root, scratch, and data mounts; require at least 10 GiB free on each for both coordinator and workers.

The PSI thresholds in workers.template.json are conservative starting values and must be reconciled with the installed Moana policy before live dispatch. The preflight is an additional guard, not a replacement for the fleet scheduler. Its GitHub-branch/zero-payload fields validate the declared policy only; the installed scheduler and worker runtime must independently enforce that transfer rule. This read-only preflight is not a network firewall or egress-control mechanism.

The preflight rejects non-finite or negative numeric telemetry and policy values (including NaN and infinities), rejects booleans where numeric values are expected, and requires exact integer types for schema/count fields. D-state counts are mandatory for the coordinator and every worker; an unreadable or partial local /proc process table also blocks the coordinator preflight. Its private-path allowlist must contain exactly the supported private route kinds. These checks prevent malformed telemetry from passing comparisons such as NaN > limit, which is false in IEEE-754 arithmetic.

## Proposed role split

These are suggested research roles, not active assignments:

1. x24-1: profile PDE, spherical harmonics, and pressure operators.
2. x24-2: interval arithmetic and certificate reproduction.
3. x24-3: log-periodic tail and numerical exploration.
4. x24-4: independent proof audit and regularity-obstruction search.

Moana should schedule at most two roles concurrently. Research artifacts are content-addressed and synchronized through versioned GitHub branches; the X24 and X48 VPCs exchange zero direct artifact-payload bytes. The x48 host remains the control plane and integration point.

## Moana Kernal architecture

Treat the Moana Kernal as a research orchestration kernel, not a custom Linux kernel module. Its core services should be:

- **Task registry:** typed task manifests with domain, objective, dependencies, input hashes, runtime, resource request, and proof-status label.
- **Admission controller:** worker identity, VPC path, CPU/I/O PSI, memory, heartbeat, and concurrency checks before a lease is issued.
- **Worker lease manager:** short-lived signed leases, cancellation, bounded runtime, and heartbeat expiry.
- **Artifact store:** content-addressed inputs/outputs, SHA-256 hashes, immutable run manifests, and versioned GitHub-branch synchronization; direct cross-VPC artifact payload is prohibited.
- **Plugin registry:** versioned solver modules for Navier–Stokes, mathematics, physics, and future domains.
- **Provenance ledger:** source commit, toolchain, parameters, random seeds, numerical precision, certificate hashes, and reviewer status.
- **Review gate:** separate computational evidence from mathematical proof; only independently checked claims can be promoted.

## Python, Zig, and Graviton policy

1. Explore and validate algorithms in Python first.
2. Profile the actual workload. Port only a demonstrated CPU-hot loop to Zig; do not rewrite exploratory mathematics prematurely.
3. Use Zig's C ABI for Python interop, with pinned Zig/Python versions and differential tests comparing outputs.
4. Cross-compile for the actual ARM64 Graviton target and run the same regression corpus on an x24 before deployment.
5. Add custom assembly only after a benchmark demonstrates a material bottleneck and a reference implementation remains available.
6. Swap versioned plugins at task boundaries. Do not hot-patch kernel memory or replace a running process's code.

This allows the same orchestration kernel to host later math/physics domains without coupling those domains to the operating-system kernel.

## Deployment sequence

1. Obtain the exact installed Moana/Kukulu worker schema and supported enrollment command.
2. Register all four x24 identities and populate a local-only manifest with private addresses and secret references.
3. Verify same-VPC or private-peering control-plane routes in both directions; verify public egress is disabled for worker traffic and direct cross-VPC artifact payload remains zero.
4. Run this preflight and the installed fleet health check.
5. Start with two low-cost smoke-test jobs, one CPU slot each; verify heartbeat, artifact hashes, cancellation, and no public egress.
6. Raise to the configured two-CPU-slot task only after telemetry is clean.
7. Only then assign the certificate, pressure, log-periodic-tail, and independent-review research slices.

Until steps 1–4 pass, no x24 compute is dispatched. This avoids bypassing Moana's scheduler or guessing at worker credentials and network topology.

## Advisory resource governor

`resource_governor.py` provides two read-only operations:

- `snapshot` collects local CPU utilization, load per core, CPU/I/O pressure, available memory, root/home/tmp/scratch/data free space, exact root and `/dev/shm` byte capacities, and D-state process counts. It verifies that `/dev/shm` is a tmpfs mount on a device separate from root. It reads procfs and filesystem metadata only; it makes no network calls and writes no files.
- `advise` evaluates a coordinator snapshot and four worker snapshots against the manifest resource policy and the existing identity/private-route preflight. It returns `READY_FOR_SIGNED_LEASE_REVIEW` or `HOLD`; `dispatch_enabled` is always false.

Example local snapshot:

    python3 -B infra/moana-kernel/resource_governor.py snapshot --scratch-path /srv/x24-1-scratch --data-path /srv/x24-1/data --interval 1

Example fleet evaluation:

    python3 -B infra/moana-kernel/resource_governor.py advise --manifest infra/moana-kernel/workers.template.json --coordinator-snapshot coordinator.json --worker-snapshots workers.json

The resource policy is read from `resource_policy` in `workers.template.json`. Missing, malformed, non-finite, stale, or over-threshold telemetry fails closed. The default admission floors require at least 64 GiB free on the root filesystem and at least 10% free on a verified `/dev/shm` tmpfs mount; exact integer byte counts are checked against the reported percentage. These floors intentionally reject undersized root volumes even when their current free space is high. The governor caps active workers at two, checks scratch/shared-memory device separation and per-job resource budgets, and never starts, stops, or dispatches processes. A positive recommendation is only a precondition for signed-lease review; it is not worker identity, route verification, or authorization.

Run the standard-library regression suite with:

    python3 -B -m unittest discover -s infra/moana-kernel -p 'test_*.py' -v

## Architecture and private-transfer attestation

The fleet preflight now requires the coordinator to declare compute role x48 and architecture aarch64, and each worker to declare compute role x24 and architecture aarch64. This is an explicit role/architecture check, not authentication: signed worker identity is still required before a lease. A host reporting x86_64 or a different compute role cannot satisfy an X24 slot.

Every worker route must identify source and destination VPC IDs and a region matching both endpoints. Same-VPC paths use billing class same_vpc_reviewed; VPC peering uses vpc_peering_metered; transit gateway uses transit_gateway_metered. Each path must carry a fresh transfer-cost attestation containing an ID, estimated GiB, estimated USD cost, approved USD budget, and attestation age. The preflight rejects stale attestations and estimates above budget.

Private VPC peering and transit gateway avoid public-network fallback when correctly configured, but they do not guarantee zero AWS data-transfer charges. In particular, cross-VPC and cross-AZ transfer may be metered. The manifest must record the applicable billing class and budget; do not infer a zero-cost route from an RFC1918 address or a private route. All attestation fields are self-reported preflight data and must be authenticated by the trusted control plane before signed-lease review. Dispatch remains disabled by this tool.


## 2026-12-06 live fleet recheck

See `FLEET_RECHECK_20261206T1020Z.md` for the latest observed four-X24/X48 resource and admission status. The decision is HOLD: two X24 root filesystems are effectively full, one has severe I/O pressure and D-state processes, another has high CPU pressure, and authenticated Moana identities/private-route attestations are absent. This is an observation record, not a dispatch authorization.


## Domain plugin registry (2026-12-07)

`domain_plugins.py` validates a versioned, architecture-aware plugin registry for three research domains: Navier–Stokes, mathematics, and physics. The example manifest deliberately enables only `navier-stokes`; mathematics and physics are registered but gated until an independently recorded primary-objective completion decision. This prevents future extensibility from diverting compute before the unforced blow-up objective is resolved.

The registry is metadata-only. It does not load native code or dispatch work. A plugin may be marked `verified` only when it has a versioned C-compatible ABI, a target matching the host architecture, a content hash, an opaque signature reference, an OS/container sandbox profile, and both self-test and differential-test receipts. A SHA-256 hash is integrity metadata, not a signature. Native execution remains blocked until a trusted signature verifier and sandbox launcher are integrated. Plugin swaps are permitted only at task boundaries; hot-patching a running process or kernel memory is prohibited.

On the observed Graviton/ARM64 research hosts, the target architecture is `aarch64`. Python remains the exploration/orchestration layer; Zig modules must expose the versioned C ABI and pass the same differential regression corpus before they are eligible. The current accessible host has no Zig compiler installed and sustained I/O pressure is above the coordinator gate, so no toolchain installation, compilation, or native plugin execution was attempted.

Validate the example registry with:

    PYTHONPATH=infra/moana-kernel python3 -B -m unittest discover -s infra/moana-kernel -p 'test_*.py' -v

The registry tests include duplicate IDs, path traversal, ABI mismatch, architecture mismatch, missing signature/sandbox attestations, and attempts to enable mathematics/physics before the primary objective is complete.
