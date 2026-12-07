# Moana X48/X24 fleet admission

This is a fail-closed preflight gate for the user-pinned logical topology:

- one X48 control-plane hub, with compute disabled;
- x24-01: conditional compute candidate (at most one bounded task after separate admission);
- x24-02: observer-only;
- x24-i8g: repository observation only;
- x24-original (historical label `sparking-x24-spares`): control-plane witness only;
- lanai2: auxiliary coordinator-compute node outside the pinned X24 roster, never a fourth X24 substitute.

The role/capability contract is `moana/fleet/pinned_roster.py`. It validates logical roles only and contains no live device identities. The three observer/witness roles cannot be upgraded to compute through manifest edits. The generic four-compute broker schema is experimental and must not be treated as this roster.

The module is deliberately a **static preflight validator, not a dispatcher**.
It does not SSH, copy files, launch processes, authenticate identities, verify
live private routes, acquire leases, or make network requests. A dispatcher
must require preflight success AND separately authenticated roster, route,
operator approval and a fenced worker lease with enforced resource limits.
No output of this module alone can authorize dispatch.

## Admission policy

The role roster and the physical device roster are separate. `pinned_roster.py` checks the exact logical roles; a trusted control plane must separately bind each role to an authenticated device ID and signed registration. Only x24-01 is a conditional compute candidate. x24-02, x24-i8g and x24-original are observation/witness roles and must remain non-compute. lanai2 is auxiliary and cannot fill a pinned X24 slot. The physical device/IP roster must be manually approved only after identity and private-route evidence are verified. The network declaration must affirm that the private route has been verified and bulk sync does not use public egress.

A fresh probe must exist for every rostered node. Default hard limits:

| Signal | Admission limit |
|---|---:|
| CPU PSI avg10 | <= 5% |
| Memory PSI avg10 | <= 5% |
| I/O PSI avg10 | <= 5% |
| 1-minute load / vCPU | <= 0.75 |
| D-state processes | 0 |
| Available memory | >= 1024 MiB |
| Scratch free | >= 2048 MiB |
| Shared memory (/dev/shm) free | >= 2048 MiB |
| Probe age | <= 300 seconds |
| Worker CPU threads | 1 |
| Worker concurrency | 1 |

The roster may choose stricter limits, but cannot weaken these ceilings. Probe schema v2 requires `shm_free_mib`; missing or malformed shared-memory telemetry fails closed. The 2048 MiB floor is a capacity guard, not an attestation that `/dev/shm` is a distinct mount or that the probe is authenticated.

## Run

From the repository root:

```bash
python3 -B moana-kernel/fleet_admission.py \
  moana-kernel/fleet.example.json \
  moana-kernel/probe.example.json
```

The example roster intentionally has `canonical_roster_approved=false` and
`private_route_verified=false`; it must be rejected. It contains placeholders,
not actual device IDs, addresses, VPC identifiers or availability zones.

Before compute is enabled, an operator must authenticate the X48 identity and the x24-01 physical device binding, verify its private route and resource telemetry, approve the task manifest, and issue a fenced lease. Observer and witness roles may provide read-only evidence only after their own identities are authenticated. The validator does not infer or invent device identities, instance families, routes or approvals.

## AWS traffic note

Private-IP-only traffic in a VPC avoids routing bulk synchronization over the
public internet. Same-AZ placement is also required by this gate to avoid
common cross-AZ transfer charges. Actual billing depends on the precise AWS
service, route, endpoint and traffic path; verify the account's topology and
pricing before large transfers.

## Safety properties

- Any missing, extra, offline, duplicated or unhealthy node rejects the whole
  fleet; there is no partial dispatch.
- A stale probe rejects the fleet.
- Public bulk egress, unverified private routes, VPC/AZ mismatches and
  unapproved rosters reject the fleet.
- The result always reports `dispatch_started=false`.
- No subagent or remote worker is launched by this module.

The current Moana deployment remains observation-only until the real canonical
roster and live probes pass this gate.

### Result v2: preflight is not authenticated admission

The `moana-x24-fleet-preflight-result-v2` report exposes `preflight_passed`
and `preflight_eligible_worker_ids` for diagnostics only. The latter is empty
whenever any global or local condition fails. All legacy authorization fields
(`admitted`, `dispatch_ready`, `dispatch_started`, `eligible_worker_ids`)
are permanently false/empty, including for a syntactically perfect roster and
fresh healthy probe. `roster_authenticated`, `private_route_authenticated`
and `fenced_lease_verified` are also permanently false. Existing consumers
must not interpret `private_vpc_only`, `same_vpc`, or `same_availability_zone`
as observed routing facts: those fields describe supplied declarations only.
The CLI returns zero for preflight success, not dispatch authority, and two
for rejection. A dispatcher must never use its exit code as a lease token.
This intentionally changes the v1 result semantics to agree with the separate
moana/fleet preflight boundary. No actual fleet configuration is changed.
