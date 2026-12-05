# Navier–Stokes research continuation — 2026-12-05 08:35 UTC

## Mathematical improvement
- Added `research/STRAIN_SUPERLEVEL_SECOND_MOMENT.md` and `research/check_strain_superlevel_second_moment.py`.
- Starting from the conditional enstrophy-weighted mean `E_mu lambda_max(S) >= kappa`, an independently certified second-moment upper bound `E_mu[X^2] <= Q`, and threshold `0 <= c < kappa`, proved `mu(X>c) >= (kappa-c)^2/Q` by Cauchy–Schwarz.
- Combined it with the sharp support-cap estimate `(kappa-c)/(M-c)`; the stronger is the maximum of the two. The exact checker includes a strict-improvement case and a case where the support bound remains stronger.
- Important limitation: this is a conditional abstract inference lemma. The PDE-controlled upper bound Q, including full spatial tails and the full similarity period, is not yet available. The existing moment hierarchy gives lower bounds on moments and does not supply this upper bound.
- Updated README.md to index the new research note.

## Validation
Passed:
- check_strain_superlevel_second_moment.py
- check_sharp_strain_superlevel_mass.py
- check_strain_superlevel_layercake.py
- check_logarithmic_tail_endpoint.py
- check_strain_excess_moment_hierarchy.py
- check_vorticity_strain_alignment_defect.py
- check_pointwise_enstrophy_peak_threshold.py
- check_residual_aware_dss_vorticity_enstrophy.py
- git diff --check

All tests above use exact rational arithmetic where applicable. No full Lean build, numerical certificate replay, or profile existence verification was performed.

## Git
- New research commit: 3ba1263.
- Fetched concurrent fork/main changes through ce24207, merged them without force-push, and pushed merge commit 705ed4b to fork/main (MatthewUtzig/navier-stokes).
- This session's changes and concurrent fork updates are included in 705ed4b.
- Upstream origin/tristanbuckmaster/navier-stokes was not modified.
- Working tree was clean immediately after push; README index edit after the push still needs commit/push if not included in the final commit.

## Fleet / Moana / Kūkulu
- x48 research hub confirmed by prior fleet record: ip-10-75-48-125, repo /home/ubuntu/navier-stokes-upstream.
- Three x24 candidates are online: ip-10-74-16-152, ip-10-74-16-123, ip-10-74-16-24. A fourth canonical x24 worker is not identified in the current online roster.
- All three x24 candidates lack ~/.config/moana-fleet/worker.json and ~/.config/kukulu-fleet/worker.json. Existing pinned Kūkülü wrapper on x24-01 is not sufficient: its health/workers checks fail without the authenticated worker config. No credentials were fabricated or copied.
- No verified Moana scheduler/admission endpoint or subagent-spawn endpoint is available in this tool session. No fleet job dispatch, compilation, cross-host transfer, or worker process mutation was attempted.
- The x48 machine has no verified Moana/Kūkülü fleet coordinator configuration. Do not bypass the scheduler with direct remote shell builds.
- No Python hot loop or 100% CPU bottleneck was identified in this work; no Zig rewrite or custom assembly is justified. Keep Python as the reference implementation. Treat the Moana Kernal as a future modular research-runtime design, not a self-modifying operating-system kernel.

## Next decisive tasks
1. Derive or disprove a useful PDE-controlled upper bound for Q = B^{-1} avg integral |Omega|^2 lambda_max(S)^2. Do not confuse it with the lower moment estimates already obtained.
2. Audit whether the alignment-defect scalar can provide a profile-specific second-moment or covariance estimate beyond the abstract moment bound.
3. Obtain the missing certificate and exact hash/serialization manifest; reproduce outward-rounded Arb/FLINT interval bounds and reconcile every paper hypothesis with the Lean comparator.
4. Restore authorized Moana/Kūkülü worker enrollment and verify the canonical fourth x24 identity before dispatch.

## Duration and handoff
This continuation has not run for the requested full hour. Do not claim otherwise. No unattended research process was left running. The distributed phase remains blocked on authenticated fleet admission.


## Final repository reconciliation — 2026-12-05 08:39 UTC

- Committed README and fleet/handoff updates as `fdf0b36`.
- Concurrent research branches advanced fork/main during the push. Fetched and merged both updates without force-push; final merge `1b2485a` is now pushed to `MatthewUtzig/navier-stokes:main`.
- Re-ran the new second-moment regression and the concurrent two-term cutoff regression after reconciliation; both passed. `git diff --check` passed and the checkout was clean at the final check.
- The mathematical result remains conditional: the PDE-controlled upper bound for the enstrophy-weighted second strain moment is still open. No profile or blow-up theorem has been established.
