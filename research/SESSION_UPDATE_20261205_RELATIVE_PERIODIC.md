# Session update — relative-periodic profile invariance

**Date:** 2026-12-05

## Mathematical improvement

Added a conditional analytic extension of the periodic-profile enstrophy framework to relative periodicity:
\[
W(s+S,y)=QW(s,Q^Ty),\qquad Q\in SO(3).
\]

The profile operator is rotation-equivariant. Vorticity, strain, derivatives, Laplacian and nonlinear transport transform covariantly; the scalar functionals \(\|\Omega\|_2^2\), \(\|\nabla\Omega\|_2^2\), \(\|\nabla W\|_2^2\), \(\|\Delta W\|_2^2\), and \(\int\Omega\cdot S_W\Omega\) are therefore similarity-time periodic.

Consequently, the period-averaged identity remains valid:
\[
\overline{\int\Omega\cdot S_W\Omega}
=\nu\,\overline{\|\nabla\Omega\|_2^2}
+\frac14\,\overline{\|\Omega\|_2^2}.
\]

This allows the existing amplitude and strain necessary conditions to apply to a fixed-rotation recurrence, provided the same smoothness, decay and integration-by-parts hypotheses hold.

## Verification

- Exact Fourier regression passed on the X48 hub with nice -n 19, one pinned CPU, and Python bytecode disabled.
- Verified divergence-free structure, curl/strain covariance, Laplacian and convection covariance, Betchov identity, and invariance of all tested scalar integrals under two proper quarter-turn rotations.
- Output: PASS: exact Fourier identities and SO(3) covariance.
- The regression is algebraic, not a PDE solution or a proof of profile existence.

## Scope and next dependency

This is a conditional identity extension, not an unforced blow-up theorem. The next mathematical check is to match the actual recurrence in the Alpöge–Buckmaster construction to the fixed-rotation form and verify that its stated spatial bounds justify the required cutoff limits.

## Fleet and execution

The latest read-only Moana admission refresh reports zero verified eligible X24 workers. No fleet job was dispatched. The exact regression was a bounded, low-priority, one-CPU check on the X48 hub; no numerical sweep or full Lean build was run.

## Git

Worktree: ns-relative-periodic-profile-invariance-20261205
Branch: research/relative-periodic-profile-invariance-20261205
Parent: the strain-stretching-sharp-bound research branch.
