# Moana X48/X24 live resource recheck

**Captured:** 2026-12-07 05:52:43–05:52:44 UTC
**Method:** read-only Desktop Commander host probes (uptime, filesystem, memory, process table and process-name census).
**Evidence class:** observational snapshot only; not an authenticated fleet receipt, PSI pair, lease, route attestation, or dispatch authorization.

## Observed hosts

| Logical candidate | Host observation | CPU/load observation | Storage observation | Admission interpretation |
|---|---|---|---|---|
| X48 coordinator | `ip-10-75-48-97`, online | load averages 37.53 / 1372.07 / 2539.71 (1/5/15 min); top Java processes 624% and 256% CPU | root 6% used; `/home` 92% used, 227 GB available | control-plane work only; no numerical dispatch |
| X24 candidate A | `ip-10-74-16-72`, online | load averages 29.79 / 28.86 / 37.56; top Java processes 371%, 349%, 226%; a Git CLI process was also using 400% during the probe | root 77% used; `/home` 99% used, 28 GB available | deny new compute pending storage and pressure recovery |
| X24 candidate B | `ip-10-74-16-152`, offline in Desktop Commander inventory | no live telemetry | no live telemetry | deny |
| X24 candidate C | `ip-10-74-16-24`, offline in Desktop Commander inventory | no live telemetry | no live telemetry | deny |
| Auxiliary `lanai2` | online, x86_64 | separate host; not measured in this probe | separate host; not measured in this probe | do not substitute for a pinned X24 role |

The X48 5- and 15-minute load averages are historical windows and remain very high despite the much lower 1-minute sample. X24 candidate A has a full `/home` filesystem at 99% and multiple active high-CPU Java processes. Neither host has a complete two-sample PSI/load/process-pressure report attached to an authenticated worker identity.

## Fleet contract result

The checked-in Moana contracts already provide:
- four pinned logical X24 roles, distinct from the auxiliary `lanai2` host;
- separate direct-private-VPC and brokered same-region multi-VPC transport preflights;
- storage preflight for root, home and scratch;
- Linux PSI, effective-cgroup CPU capacity, load-per-CPU, runnable-task and process-census pressure checks;
- two distinct stable samples, same boot ID, 5–15 second spacing, fresh receiver age and fail-closed handling;
- immutable task/result receipts, source/input hashes, worker roles and resource budgets;
- a Zig user-space module lifecycle scaffold, not a privileged OS kernel or deployed dynamic loader.

These modules are preflight/contracts, not a live deployment. The example pinned roster intentionally leaves device IDs and dispatch disabled. No authenticated signed worker roster, signed heartbeat, VPC/endpoint route receipt, transfer-cost receipt, fenced lease or operator approval was established in this recheck.

## Decision

```text
X48 numerical compute:       HOLD
X24-A new compute:           HOLD (home storage 99%; high concurrent CPU load)
X24-B / X24-C:               DENY (offline)
lanai2 as X24 substitute:    DENY (not a pinned X24 slot)
Moana subagent dispatch:     DISABLED
Public Git worker transfer:  DISABLED
Private-VPC dispatch:        NOT VERIFIED
```

Do not infer that VPC transfer is egress-free from private-looking addresses. Direct cross-VPC mode requires verified bidirectional route receipts; brokered mode requires authenticated same-region S3/SQS private-endpoint and endpoint-policy evidence. Neither was collected here.

## Next safe steps

1. Recover X24-A `/home` capacity and investigate the existing high-CPU processes before admitting any additional job.
2. Recheck X48 after its sustained load history has recovered; retain its coordinator/integration role and avoid heavy builds.
3. Bring the two offline X24 devices online and re-authenticate their pinned roles; do not reassign `lanai2`.
4. Collect two fresh PSI/load/process snapshots per host with the trusted collector in the actual task cgroup; bind them to authenticated host identity and boot ID.
5. Verify the chosen direct-private or brokered VPC path from live AWS configuration, including endpoint/route policy and transfer-cost evidence.
6. Only then issue a fenced lease with per-task CPU, memory, disk and wall-clock budgets. The preflight module itself must continue to return `dispatch_permitted=false`.

No worker was dispatched and no resource policy was relaxed by this audit.
