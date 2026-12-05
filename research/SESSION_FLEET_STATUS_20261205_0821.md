# Navier–Stokes continuation and fleet status — 2026-12-05 08:21 UTC

## Repository checkpoint

- Active hub checkout: `/home/ubuntu/navier-stokes-upstream` on `ip-10-75-48-125` (ARM64, Neoverse-N1, 64 online CPUs).
- Active branch: `research/dss-local-l6-concentration-20261205-gpt62`.
- The conditional weighted-strain second-moment estimate and exact-rational exponent checker were already present in the shared checkout at session start. The checker passes all four exponent/scaling assertions. Its hypotheses require uniform-in-similarity-time enstrophy and `D(s)^(3/2)` integrable in similarity time; an `L^1_s` bound on `D` alone does not suffice.
- The interval-wise DSS concentration note and scaling checker were also present. `python3 -B research/check_dss_interval_scaling.py` passes. Its interval upgrade is conditional on strong continuity of the DSS orbit in the profile space; the note explicitly does not assert that the Lean `IsOrbit` structure supplies this continuity.
- Local integration merge `c6b6c11` was pushed successfully to fork branch `research/dss-local-l6-concentration-20261205-gpt62` (remote `fork`, MatthewUtzig/navier-stokes). Remote readback before push showed the prior branch head `abf9d3c`; push advanced it to `c6b6c11`.
- This is a fork-branch push, not a merge into fork `main` or upstream `tristanbuckmaster/navier-stokes`.

## Fleet / Moana / Kukulu

- Online candidate hosts observed: `ip-10-74-16-123` (64 CPUs), `ip-10-74-16-24` (96 CPUs), `ip-10-74-16-152` (96 CPUs), and hub `ip-10-75-48-125` (64 CPUs).
- The fleet readiness record says the canonical worker registrations x24-01, x24-02, x24-i8g and x24-original are not verified by these current host aliases. Do not enroll or dispatch by alias.
- The hub has no authenticated Moana worker config/CLI or authenticated Kukulu fleet config. The three X24 candidates do not collectively provide verified worker credentials, canonical identity, fresh scheduler admission, and VPC-only transfer evidence. The coordinator-compute candidate is not to be treated as an ordinary worker.
- The hub showed load average around 35 and I/O PSI around 51% in the latest sample; concurrent Git fetch/pack activity is substantial. The X24-24 and X24-152 candidates also had concurrent Git maintenance/fetch activity; X24-152 had Python research processes near one full CPU each.
- No new Moana job, remote compile, cross-host transfer, or subagent dispatch was launched. No scheduler bypass or credential copying was attempted. Do not convert Python to Zig based on CPU saturation until an identified research process is measured at saturation; no such conversion was justified here.
- No Kukulu compilation was started because the authenticated coordinator/worker route and admission were unavailable.

## Scientific next steps

1. Obtain the actual Alpöge–Buckmaster certificate and independent interval-arithmetic verifier; reproduce the 128-bit Arb/FLINT checks from pinned source and data.
2. Audit whether the DSS orbit assumptions provide strong continuity in the profile space; otherwise keep interval-wise concentration conditional.
3. Build a profile-data pipeline that exports time-resolved enstrophy, dissipation, principal strain and alignment defect with validated spatial tails and outward-rounded quadrature.
4. Keep numerical diagnostics, formalized conditional lemmas, and a theorem for the original unforced PDE as separate evidence levels.

## Time accounting

This continuation did not complete the requested one-hour window. The repository checkpoint and branch push are recorded; no claim of one hour of execution is made.
