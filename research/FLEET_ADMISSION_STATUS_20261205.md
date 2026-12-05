# Navier–Stokes fleet admission status

**Date:** 2026-12-05
**Coordinator target:** canonical x48 checkout at `ip-10-75-48-125`, `/home/ubuntu/navier-stokes`.
**Status:** x48 reachable; distributed Moana/Kūkülü admission blocked by missing worker configuration. No fleet jobs dispatched.

## Reachability observed

| Registration / host | Observed CPU count | Observation | Admission status |
|---|---:|---|---|
| `ip-10-75-48-125` | 64 | Contains canonical research checkout and Git remotes | Hub candidate; no local Kūkülü wrapper/config found |
| `ip-10-74-16-123` | 64 | Online; no `~/.local/bin/kukulu-fleet` or worker config found | Not admitted |
| `ip-10-74-16-24` | 96 | Online; has `ns-q5-superlevel-audit` workspace; no wrapper/config found | Not admitted |
| `ip-10-74-16-152` | 96 | Online; wrapper and Kūkülü libraries installed | Not admitted: wrapper health/workers report missing `~/.config/kukulu-fleet/worker.json`; only coordinator CA certificate is present in that directory |
| `mainpc` | n/a | Remote endpoint reports it uses the intake daemon | Intake-only; no shell execution or compute dispatch |
| `gary-i8g48` | n/a | Identity/config inspection timed out | Role not verified; do not schedule |

The registered original x24/coordinator endpoint was not confirmed reachable in this inspection. Do not equate the online hostnames with pinned logical worker names until the signed worker configuration confirms identity.

## Safety and network posture

- No compiler, numerical simulation, or research workload was dispatched to x24 workers.
- No cross-host repository clone or artifact transfer was initiated; this avoids unnecessary VPC/AWS egress and unadmitted execution.
- The installed Kūkülü pilot is hash-pinned and allowlist-based. Do not bypass it with arbitrary shell/compiler execution or invent a worker JSON schema.
- The prior documented Moana path is `~/.config/moana-fleet/worker.json` with `MOANA_WORKER_CONFIG` override; the installed Kūkülü wrapper currently reports looking for `~/.config/kukulu-fleet/worker.json`. Reconcile these contracts from the pinned framework source and approved deployment manifest before provisioning.

## Required admission steps

1. Confirm the canonical x48 host and the four pinned logical worker identities against the Moana coordinator roster.
2. Recover the approved, signed worker configuration and its expected schema; do not derive credentials, CA trust, or worker identity from guesses.
3. Provision the approved config on each pinned worker and verify the configured `MOANA_WORKER_CONFIG` / wrapper behavior.
4. Run `health` and `workers` on each worker and confirm coordinator registration, CPU/memory limits, and VPC-only artifact transport.
5. Submit only a one-slot, low-priority, short-lived smoke test through the approved Kūkülü allowlist; verify receipts and CPU admission before any research task.
6. Keep the x48 repository canonical. Transfer immutable, hash-verified task inputs over the private VPC path only after admission.

## Research work completed in this session

- Added and pushed the polynomial-tail cutoff justification for the period-averaged enstrophy identity.
- Added and pushed the peak strain-eigenvalue obstruction, `ess sup lambda_max(S) >= 1/4 + nu A/B > 1/4`, with an exact-rational algebra regression test.
- The unsupported RMS-only Hölder estimate remains explicitly withdrawn; second time moments do not control the mixed third-order moment.

## Explicit limitations

This status note records a point-in-time reachability/configuration inspection. It does not claim that the four-worker fleet was initialized, that subagents ran, or that one hour of distributed computation was completed. Resume only after authorized worker admission is restored.

## GitHub review state

The research branch is pushed to the fork and updates the existing open pull request #11 against `tristanbuckmaster/navier-stokes` (`main`). The PR is open, reports `mergeable: UNKNOWN`, has no review decision, and exposes no status checks in the inspected response. Do not force-merge or merge upstream without a fresh mergeability/check review and maintainer approval. The fork branch is clean and tracks `origin/research/periodic-profile-enstrophy-balance-20261205`.
