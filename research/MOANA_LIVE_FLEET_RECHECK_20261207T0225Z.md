# Moana X48/X24 live recheck — 2026-12-07 02:25 UTC

Status: HOLD / observation-only. No worker dispatch, lease issuance, or bulk transfer was attempted.

## X48 coordinator observation

The reachable X48 coordinator reported 64 logical CPUs, 16.7% CPU utilization, load1 12.15 (0.19 per logical CPU), CPU PSI avg10 0.00%, I/O PSI avg10 0.65%, I/O-full PSI avg10 0.64%, zero D-state processes, 186.3 GiB available memory, 38.4 GiB root free, 1,017.9 GiB home free, and 1,017.9 GiB scratch free on a separate device. `/dev/shm` was a separate tmpfs with 123.6 GiB free. This is a local observation, not an authenticated coordinator attestation.

## X24 candidate observations

One reachable private-host candidate (`ip-10-74-16-72`) reported load averages 34.52/31.30/25.19, root filesystem 81% used with 18 GiB free, and many concurrent Git processes individually near 100% CPU. This candidate is not eligible for additional research dispatch under the conservative resource policy.

Other previously registered private-host candidates (`ip-10-74-16-152` and `ip-10-74-16-24`) were offline at the device-list snapshot. Spare X24 registrations were also offline. No mapping from these device registrations to the canonical four-worker roster was authenticated; therefore the actual four-slot roster remains unresolved.

## Admission evidence

- The Moana resource governor's X48 snapshot succeeded after using the observed local scratch/data mount paths.
- The four-X24 preflight regression suite passed 71 tests.
- The example fleet manifest was rejected as expected: canonical roster unapproved, private route unverified, and probe stale (age approximately 113,270 seconds). Its placeholder `online` values are fixture data, not live observations.
- The static fleet preflight always leaves `dispatch_started=false`; it is not a dispatcher or proof of identity.

## Decision and next safe steps

1. Keep dispatch disabled. Do not use the overloaded X24 candidate as a worker.
2. Reconcile the canonical four-X24 identity roster with the trusted coordinator; do not infer worker roles from hostnames or IP addresses.
3. Obtain fresh signed heartbeats, authenticated private-route and transfer-cost attestations, and fresh per-host CPU/I/O PSI, D-state, memory, root/home/tmp/scratch and shared-memory observations.
4. Admit at most two workers concurrently only after the trusted Moana lease service independently validates all evidence. Keep X48 to one coordinator job and one CPU slot.
5. Continue Python-first research on X48 only within its coordinator budget; port measured hot loops to Zig only after profiling and differential tests.

The Moana Kernel remains a user-space, fail-closed research orchestration/plugin framework, not an operating-system kernel. This report records observations and does not authorize scheduling.
