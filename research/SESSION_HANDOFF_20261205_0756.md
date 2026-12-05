# Research session handoff — 2026-12-05 07:56 UTC

## Work completed
- Added and pushed the derivative mixed-norm scaling documentation index update (commit `4d8da0e`).
- Added and pushed `research/PERIODIC_PROFILE_AMPLITUDE_THRESHOLD.md` and its algebraic regression check (commit `141c8bb`).
- The amplitude bound follows by evaluating the exact periodic profile enstrophy identity at a maximum of \(\|\nabla W\|_2^2\), applying the 3D Gagliardo–Nirenberg inequality, and minimizing over \(r=\|\Delta W\|_2/\|\nabla W\|_2\). It is conditional on smoothness, periodicity, spatial decay, and a consistently normalized Gagliardo–Nirenberg constant.
- Opened PR #8: https://github.com/MatthewUtzig/navier-stokes/pull/8 . The remote branch is actively receiving other commits; the PR currently contains the branch's combined research changes. It is open, not merged.

## Verification
The following lightweight regression scripts passed:
- `check_critical_mixed_norm_scaling.py`
- `check_derivative_mixed_norm_scaling.py`
- `check_periodic_profile_enstrophy_balance.py`
- `check_periodic_profile_amplitude_threshold.py`
- `check_periodic_profile_energy_balance.py`
- `check_vorticity_profile_balance.py`
- `check_cutoff_dilation_flux_coefficient.py`

`git diff --check origin/main...HEAD` still reports Markdown hard-break trailing whitespace and one extra EOF blank line in several research notes. This is a style warning; the mathematical scripts above passed. No Lean build or certificate verification was performed in this session.

## Fleet / Moana / Kukulu status
- Online hosts confirmed: x48 `ip-10-75-48-125`; x24 candidates `ip-10-74-16-123`, `ip-10-74-16-24`, `ip-10-74-16-152`.
- x48 has a high load average and many simultaneous Git fetch/index-pack processes. x24-02 has an active Git fetch; x24-03 has active Python and Git research jobs at high CPU; x24-01 was comparatively idle.
- The x48 `moana-fleet-worker.service` is not installed/active, and `~/.config/moana-fleet/worker.json`, `~/.config/kukulu-fleet/worker.json`, and `/etc/moana-fleet` were absent on x48. The prior session handoff also reports missing authenticated worker configurations on the x24 roster.
- No Moana authenticated health/advisory or fresh fenced lease was obtained. No work was dispatched to x24 workers, no compiler was launched, and no Kukulu compilation was bypassed.
- Do not add more compute or copy large artifacts across the fleet until the worker identities/configurations and live admission are restored. Keep x48 as coordinator and use VPC-local transfer only after a valid Moana job is admitted.

## Next steps
1. Resolve PR #8 against the current upstream main and review the combined 9-commit diff before merging.
2. Restore the correct Moana and Kukulu worker configs; query authenticated fleet health and confirm eligible slots before scheduling.
3. Reproduce the new amplitude-threshold calculation with a certified Gagliardo–Nirenberg constant if it is to be used numerically.
4. Continue the unforced profile audit. These identities and scaling bounds do not construct a singular solution and do not establish blow-up.
