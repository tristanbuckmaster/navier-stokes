# Moana fleet readiness — 2026-12-05 08:02 UTC

## Session target topology (corrected from the 07:56 UTC fleet handoff)
- x48 main hub and active Navier–Stokes checkout: `ip-10-75-48-125`, ARM64, 64 CPUs reported, `/home/ubuntu/navier-stokes`.
- Three x24 worker candidates observed online: `ip-10-74-16-152` (96 CPUs), `ip-10-74-16-123` (64 CPUs), and `ip-10-74-16-24` (96 CPUs).
- The fourth requested x24 spare was not positively identified as online in this session.
- `gary-i8g48` is an additional connected machine (ARM64, 192 CPUs); it was not established as the designated x48 hub and should not be used as such without a control-plane identity check.

## Moana/Kukulu readiness findings
- The Moana fleet Python release is installed on `ip-10-74-16-152` under `/home/ubuntu/.local/lib/moana-fleet/releases/4c486b173910693bbafe191907ad44faa1435a558b70e38dfa0356feb0e3b11a`.
- The Kukulu client wrappers exist there, but the configured worker file `/home/ubuntu/.config/kukulu-fleet/worker.json` is absent.
- `kukulu-moana-fleet health` therefore fails immediately with ENOENT before contacting a coordinator.
- `moana-fleet-worker.service` and `moana-coordinator-compute.service` are inactive on that worker.
- Equivalent Moana/Kukulu configuration files and unit files were not found on the inspected hub and two other x24 workers.
- The fleet package exposes strict manifest validation and authenticated submission, but there is no configured authenticated route from these hosts to the canonical coordinator in this session.

## Safety decision
Do not fabricate credentials, edit hash-pinned installed releases, bypass Moana admission, or launch uncoordinated worker jobs. This would violate the user's CPU admission and VPC-only coordination requirements. Moana delegation and Kukulu compilation coordination remain blocked until the worker config/coordinator service is restored and health reports ready.

## Resource observations
- x48 hub load average was about 41–51 on 192 CPUs during inspection, with several Java workers and Git processes active.
- x24 10.74.16.152 load average was about 34 on 96 CPUs.
- x24 10.74.16.123 load average was about 1.3 on 64 CPUs.
- x24 10.74.16.24 load average was about 2.6 on 96 CPUs.
- The research x24 host had multiple Git processes active; no additional large CPU-bound numerical run was launched.

## Research work completed in this session
- Derived the weighted threshold-excess estimate from the period-averaged vorticity-enstrophy identity:
  `avg ∫ (lambda_max(S)-c)_+ |Omega|^2 >= nu*A + (1/4-c)*B`.
- At `c=1/4`, this gives `avg ∫ (lambda_max(S)-1/4)_+ |Omega|^2 >= nu*A`.
- If `lambda_max(S) <= M`, the enstrophy fraction in `{lambda_max(S)>c}` is at least `(nu*A/B+1/4-c)/(M-c)`, when the numerator is positive.
- Added exact-rational tests and documented assumptions/limitations.
- Both the new test and the preceding peak-strain obstruction test passed; `git diff --check` passed after trimming trailing whitespace.
- Commit pushed to origin branch `research/periodic-profile-enstrophy-balance-20261205`: `6fc062d` — `research: quantify strain superlevel enstrophy concentration`.

## Outstanding
1. Restore authenticated Moana/Kukulu worker configuration and coordinator health before any delegated computation.
2. Verify VPC-only transfer path and prove no public egress is used for worker synchronization.
3. Keep concurrent changes in README and other research files untouched; they were not included in the above commit.
4. Next mathematical step: test whether the weighted superlevel bound can be combined with candidate-profile tail/regularity constraints to rule out or sharpen a concrete self-similar profile.
