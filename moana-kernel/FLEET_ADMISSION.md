# Moana X48/X24 fleet admission

This is a fail-closed preflight gate for the requested topology:

- one X48 control-plane hub;
- exactly four X24 compute workers;
- private IPv4 transport within one VPC and one availability zone;
- no public bulk-data egress;
- one CPU thread and one concurrent job per worker.

The module is deliberately a **static preflight validator, not a dispatcher**.
It does not SSH, copy files, launch processes, authenticate identities, verify
live private routes, acquire leases, or make network requests. A dispatcher
must require preflight success AND separately authenticated roster, route,
operator approval and a fenced worker lease with enforced resource limits.
No output of this module alone can authorize dispatch.

## Admission policy

The roster must contain the exact five-node topology and be manually approved
as the canonical device/IP roster. The network declaration must affirm that
the private route has been verified, all nodes share a VPC and AZ, and bulk
sync does not use public egress.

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

To enable the real fleet, an operator must replace all placeholders with the
canonical X48/X24 device IDs and private network data, verify the private route
and same-AZ placement, approve the canonical roster, and generate a fresh probe
for all five devices. The validator does not infer or invent those details.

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
