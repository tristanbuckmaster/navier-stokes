# Session continuation — 2026-12-05 09:12 UTC

## Objective
Continue toward a rigorous finite-time blow-up result for the original unforced 3D incompressible Navier–Stokes equations. Parent research baseline: research/MASTER_PROMPT.md.

## Mathematical improvement committed and pushed
- Added research/PERIODIC_SUBLEVEL_EXCLUSION_ZERO_SLICE.md.
- Proved an elementary periodic scalar lemma: if a nonnegative C1 periodic function G satisfies G'<0 wherever 0<G<L, then either G is identically zero or G>=L everywhere.
- The proof handles the zero-minimum case explicitly by taking a first crossing of an intermediate level and applying the mean value theorem. This avoids relying on an unproved forward-uniqueness assertion for a profile whose velocity may have a non-L2 1/|y| tail.
- Applied the lemma to G(s)=||grad W(s)||_2^2, conditional on the already-derived profile enstrophy identity and strain/Sobolev differential inequality. It closes the scalar endpoint logic in the uniform enstrophy barrier; it does not improve the threshold or prove profile existence/blow-up.
- git diff --check passed for the new file.
- Commit a5be6f2944bb3c6c3720e705b4b5f731ab26b2a5 pushed to origin/research/optimized-strain-excess-hierarchy-20261205; git ls-remote matched the local HEAD.

## Repository hygiene
The primary checkout contains concurrent modifications and untracked files from other research work. Only the new scalar-lemma note was staged and committed. All unrelated modifications were left untouched. The checkout remains dirty because those parallel changes are still present.

## Fleet and Moana/Kukulu
- x48 remains the integration/research hub. Its observed load average was about 45 on 64 CPUs, with many concurrent Git fetch/show and GitHub CLI processes. No additional heavy numerical workload was launched.
- Three ARM64 x24 candidates are connected, but the current pinned Moana v92 role policy identifies only x24-01 as conditionally eligible for compute, and only after explicit enablement, fresh signed identity/telemetry, verified queue/reservations/scratch/private-VPC route, and a fenced scheduler claim. x24-02 and x24-i8g are observer-only; x24-original is control-plane witness only. Device hostnames/IPs do not prove the mapping to those logical worker roles.
- The fourth x24 spare is offline in the Desktop Commander inventory.
- No authenticated Moana/Kukulu worker config or live dispatch receipt was established in this session. No jobs, leases, or cross-host transfers were initiated. Do not bypass this with direct SSH/rsync or uncoordinated builds.
- No measured Python CPU saturation justified Zig conversion. The Moana Kernel remains a user-space runtime proposal; no runtime hot-swap or custom assembly was deployed.

## Next decisive research tasks
1. Audit the exact hypotheses and conclusion of the self-similar profile existence theorem against the paper and Lean statements.
2. Verify that the polynomial tail bounds justify every pressure and nonlinear integration-by-parts term in the profile enstrophy identity.
3. Audit the localization theorem's divergence correction, pressure residual, and finite-dimensional unstable-mode correction.
4. Obtain the missing numerical certificate and independently reproduce its interval arithmetic; do not treat a Lean build as verification of absent external numerical data.
5. Re-run the Moana pinned-role/health gate before any worker dispatch or Kukulu compilation coordination.

## Status
This is a small rigorous logical cleanup in a conditional necessary-condition argument. No finite-time blow-up construction, global regularity proof, or independently verified breakthrough is claimed. This continuation is not a claim that the requested one-hour window has elapsed.


## Additional mathematical improvement — nonlinear localization stress
- Added research/SOLENOIDAL_CUTOFF_NONLINEAR_STRESS_HM1.md and research/check_solenoidal_cutoff_stress_exponents.py.
- Under the already-derived Bogovskii bounds ||grad B_R||_2=O(R^-1/2), ||B_R||_2=O(R^1/2), and the profile tail ||W||_infinity(A_R)=O(R^-1), proved ||V_R tensor V_R - W tensor W||_2=O(R^-1/2).
- Therefore the Leray-projected nonlinear term changes by O(R^-1/2) in H^-1. The proof uses the R^3 Sobolev inequality, L2-L6 interpolation to L4, and the L2 boundedness of the Leray projection.
- Exact rational exponent checker passed, Python byte-compilation passed, and git diff --check passed.
- Commit 6542a2d (research: bound nonlinear stress of solenoidal cutoff) pushed to origin. This is a nonlinear-stress estimate only; it does not bound the dilation term y dot grad B_R, correction time derivative, or full profile residual, and does not prove blow-up.


## Pull request / integration status
- Existing PR #59 is OPEN: https://github.com/MatthewUtzig/navier-stokes/pull/59.
- It now points at head e4f882a3d4c9ab5411c7f0522a33d6660b2657c2, matching the pushed branch head.
- The local graph reports 206 commits on origin/main not contained in this branch and 81 commits on this branch not contained in origin/main. GitHub currently reports mergeable UNKNOWN, mergeStateStatus UNKNOWN, and no status checks in the PR response.
- Do not merge blindly or force-update/rebase this shared branch while the checkout has concurrent uncommitted research changes. The work is published to the research branch and PR #59; integration into main remains blocked pending a safe clean-worktree rebase/update, fresh checks, and review.
