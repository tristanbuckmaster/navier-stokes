# NS-12-S2 — Pinned X24 role/capability contrac

**Date:** 2026-12-07
**Parent:** NS-12 (Moana fleet admission; remains blocked pending live identity, route and lease evidence)
**Evidence level:** R1 structural policy implementation and tests
**Branch:** `research/NS-12-S2-pinned-role-capability-contract-20261207`

## Problem

The repository contained two incompatible descriptions of the X24 pool. The generic brokered-transport preflight models four compute workers named X24-01 through X24-04. The role-aware operating instructions distinguish compute, observation, repository-observation and control-plane-witness responsibilities. The historical fleet audit also records that the canonical physical identity board was unavailable and that no worker had been admitted.

A logical role map must not be confused with physical device authentication or compute admission.

## Pinned logical role contrac

| Logical node | Role | Permitted task class |
|---|---|---|
| x24-01 | conditional compute | one bounded compute task, only after separate authenticated admission |
| x24-02 | observer-only | read-only observation |
| x24-i8g | repository observation | read-only repository/diff/provenance inspection |
| x24-original (alias: sparking-x24-spares) | control-plane witness | identity, route and task-state witness only |
| lanai2 | auxiliary coordinator-compute | auxiliary role outside the four-X24 roster; never a fourth-X24 substitute |
| X48 | control plane | canonical integration and validation; compute disabled |

The role contract deliberately contains no device IDs, IP addresses, VPC IDs, instance-family assertions, signed receipts or lease tokens. Those values must be obtained and authenticated separately.

## Implementation

- Added `moana/fleet/pinned_roster.py`, a strict, duplicate-key-rejecting structural validator.
- Added `moana/fleet/pinned_roster.example.json`, containing only the pinned logical role map.
- Added 15 unit tests for exact role mapping, role swaps, compute enablement, auxiliary-node substitution, duplicate/missing/extra workers, unknown identity fields and dispatch fail-closed behavior.
- Updated fleet documentation to separate logical roles from physical identity and admission.
- Marked `brokered_admission.py` and its multi-VPC transport description as an experimental four-compute schema, not the current pinned role roster.
- Clarified the Moana Kernel deployment notes: the role contract does not authenticate devices, acquire leases, dispatch subagents or load native code.

The validator always returns `dispatch_permitted=false`, `subagent_dispatch_permitted=false` and an empty `admitted_workers` list, even when the logical role manifest is structurally valid. It rejects any attempt to enable compute from a role label alone. The three observer/witness roles cannot be upgraded to compute by editing JSON. lanai2 is accepted only in the auxiliary list with `pinned_x24_slot=false`.

## Validation performed

- `python3 -B -m unittest moana.tests.test_pinned_roster -v`: 15/15 passed.
- `python3 -B -m moana.fleet.pinned_roster --manifest moana/fleet/pinned_roster.example.json`: structurally valid; zero admitted workers; dispatch disabled.
- `python3 -B -m json.tool moana/fleet/pinned_roster.example.json`: passed.
- `git diff --check`: passed.

## Limitations and admission status

This is a role/capability reconciliation, not live fleet enrollment. The connected tool surface does not provide the authoritative physical-device board or a trusted subagent/lease dispatcher. No live endpoint was cryptographically bound to a pinned role; no route or zero-egress receipt was verified; no worker task was launched; no build was submitted.

The parent NS-12 must remain `blocked_admission` until the physical identity board, signed registrations/heartbeats, private route and transfer-cost evidence, resource telemetry, operator approval and fenced lease are independently verified. No inference from hostname, private IP, architecture or instance-family guess is accepted.

## Next step

Bind the four logical roles to the authoritative physical-device board without changing their capabilities. Then admit at most one bounded x24-01 task after all independent gates pass. Continue the primary Navier–Stokes mathematics on X48 in the meantime.
