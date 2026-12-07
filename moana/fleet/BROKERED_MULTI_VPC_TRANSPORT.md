# Moana brokered multi-VPC transport preflight

## Purpose

**Status: experimental transport schema only; not the current pinned X24 role roster.** This document describes a hypothetical four-compute-worker broker topology. The current user-pinned roles are x24-01 (conditional compute), x24-02 (observer-only), x24-i8g (repository observation), and x24-original (control-plane witness). lanai2 is auxiliary and is not an X24 slot. Do not populate this four-compute schema from those role labels or infer device identity from a hostname.

The existing direct-worker admission path requires a worker and X48 to share a VPC/AZ and uses direct private-IP route attestations. The current pinned role contract has one conditional compute candidate; no authenticated physical inventory or private path is available, so this example must not be read as an observed topology. This add-on provides a separate, fail-closed preflight for a hypothetical regional private-object-broker pattern: each admitted compute worker and X48 independently reaches the same-region S3/SQS services through its own private endpoint; hosts never connect directly across VPCs.

This is a source-level preflight extension only. It is not deployed, does not call AWS APIs, does not verify signatures, does not create endpoint policies, does not acquire queue leases, and cannot authorize dispatch.

## Data path

1. X48 creates an immutable task manifest containing the input digest, source commit, worker role, resource budget, and expiry.
2. Each admitted X24 independently fetches the manifest from a regional S3 bucket through its VPC-local private S3 endpoint and obtains a fenced task lease from SQS through its VPC-local private SQS interface endpoint.
3. The worker writes content-addressed results and a signed receipt to the bucket through the same private endpoint. No direct X24-to-X48 connection is used.
4. X48 independently fetches and verifies result hashes, source pins, lease identity, and mathematical acceptance tests.
5. Conflicting results remain separate immutable artifacts; only X48 integration creates Git commits and merges.

## Required evidence per node

- Fresh signed node-identity receipt and canonical role binding.
- Same AWS region as the broker; VPC groups may differ.
- S3 gateway or interface endpoint with route-table evidence (for gateway endpoints), endpoint policy digest, and same-region attestation.
- SQS interface endpoint with private DNS evidence, endpoint policy digest, and same-region attestation.
- Explicit negative attestations for NAT gateway, internet gateway, public fallback, and direct host-to-host route.
- Zero estimated inter-region/egress transfer cost, supported by a current billing/route receipt rather than a user-supplied assertion alone.
- Fresh worker config digest, clean isolated worktree, pinned Git base, signed lease, heartbeat, CPU/memory/disk telemetry, and scratch readiness.

An endpoint hash in the manifest is only a reference to evidence. The validator checks its shape and consistency; an authenticated coordinator must independently retrieve and verify the receipt bytes before any future dispatch implementation.

## Conservative initial limits

- X48 is control-plane/integration-only; numerical compute is disabled.
- Exactly four pinned worker IDs: `X24-01` (profile), `X24-02` (interval),
  `X24-03` (proof audit), and `X24-04` (reproducibility). Each must explicitly
  attest `instance_family=x24`, `architecture=arm64`, and `compute_jobs_enabled=true`.
  The X48 hub must explicitly remain `compute_jobs_enabled=false`.
- One active task per worker, at most four CPU slots per worker and twelve
  aggregate CPU slots across the four workers. This gives a conservative
  initial three-slot allocation per worker; the cap is not expanded by nominal
  vCPU count.
- 25% CPU quota and 35% memory limit per task after admission.
- Minimum 35% available memory and 20% free disk, with tighter local pressure gates allowed.
- Dispatch remains disabled and max_active_jobs remains zero in this implementation.

## Validate

```sh
python3 -B -m unittest moana.tests.test_brokered_admission -v
python3 -B moana/fleet/brokered_admission.py --manifest moana/fleet/brokered_fleet.example.json
```

The example manifest is intentionally unverified and must return a denial. A synthetic in-memory positive fixture verifies the schema logic only; it is not a live fleet admission.

## Why not direct cross-VPC transfer

Private RFC1918 addresses do not prove a private route, zero AWS egress, same-region placement, or endpoint-policy isolation. The brokered mode avoids a direct host route entirely, but it is still blocked until both VPCs have verified endpoints, endpoint policies, IAM permissions, and a tested same-region path. Do not replace these requirements with SSH, rsync, a public Git remote, or an assumed VPC peering connection.

## Dispatch boundary

The validator rejects partial or renamed rosters, role swaps, non-ARM64/non-X24
worker declarations, implicit compute enablement, per-worker slot overflow, and
aggregate slot budgets above twelve. A fully matching four-worker fixture is
still only a schema/preflight success, not live enrollment.

The result always sets dispatch_permitted=false and admitted_workers=[]. Authenticated control-plane identity, signed worker leases, operator approval, live AWS endpoint readback, and scheduler dispatch are intentionally unimplemented. A passing preflight is not a launch authorization.