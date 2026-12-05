# Navier–Stokes research handoff — 2026-12-05 08:40 UTC

## Additional merged mathematical result

PR #98 (merged 2026-12-05; merge commit b26a44d15b04a2e7486bcf996c06159017d8ea83) derives a necessary lower bound on the product of the similarity-time suprema:
\[
\sqrt{A_*B_*}\ge \frac{9\sqrt3\pi^2}{4}\nu,
\]
where \(A_*=\operatorname*{ess\,sup}_s\|\nabla\Omega(s)\|_2^2\) and \(B_*=\operatorname*{ess\,sup}_s\|\Omega(s)\|_2^2\). The derivation combines the averaged vorticity identity, Jensen's inequality, the Sobolev upper bound for the enstrophy-weighted strain second moment, the sharp trace-free strain factor \(2/3\), and optimization over \(r=\bar A/\bar B\). It is conditional on smoothness, spatial decay, periodicity, and finite global-in-space time suprema. It is not a blow-up theorem.

The exact-rational companion checks the minimizer \(r_*=1/(4\nu)\), minimum \(\nu\), and the rational part of the Sobolev prefactor.

## Regression status

A clean detached worktree at the then-current fork/main passed:
- joint support/second-moment tail checker;
- Sobolev strain-second-moment checker;
- trace-free strain sharpening checker;
- time-supremum product checker;
- existing second-moment tail checker;
- weighted strain threshold matrix checker (19,764 general matrices and 5,103 trace-free 3x3 matrices);
- existing Sobolev strain-moment closure checker;
- Python byte-compilation for the new scripts.

The checked main commit was f27be5d556fdcad89c773c7fbee6e75f82525ee7. The fork/main advanced afterward; rerun the suite against the latest main before any release claim.

## Current limitations

- No certificate data or external interval-arithmetic verifier has been recovered from the upstream paper repository.
- Moana admission remains closed: local_compute_authorized=false and worker_jobs_submitted=0 in the available preflight. No authenticated worker/coordinator configuration is available.
- Kukulu worker configuration remains absent.
- Only three x24 candidates are positively identified; the fourth canonical x24 spare remains unresolved.
- No large numerical run, distributed compile, or Zig/assembly conversion was started. Existing processes were left undisturbed.

## Next priority

The key analytical gap is no longer the abstract moment inference: it is obtaining rigorous, useful global-in-space bounds on \(A_*,B_*,\bar A,\bar B\) for the candidate profile, or showing that the candidate cannot satisfy the necessary inequalities. In parallel, recover and independently validate the missing certificate and interval-arithmetic verifier. Do not promote any necessary inequality to a blow-up construction.
