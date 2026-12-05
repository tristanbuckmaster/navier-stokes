# Session update — full O(3) relative-periodic invariance

**Date:** 2026-12-05

## Mathematical improvement

The actual formal profile interface in lean/README.md and lean/NOTICE allows a fixed linear isometry, including orientation-reversing maps:
\[
W(s+S,y)=QW(s,Q^Ty),\qquad Q\in O(3).
\]

Generalized the relative-periodic enstrophy result from SO(3) to all of O(3). Under an improper orthogonal map, vorticity is an axial vector:
\[
\Omega(s+S,y)=\det(Q)\,Q\Omega(s,Q^Ty).
\]
The determinant sign is essential for the vector identity. It cancels in quadratic enstrophy, dissipation and vortex-stretching functionals. The profile operator, strain, convection, Laplacian and pressure gradient remain O(3)-equivariant.

Therefore all scalar profile functionals used in the period-averaged enstrophy identity are periodic under the complete isometry class in the formal hypothesis. In particular,
\[
\overline{\int\Omega\cdot S_W\Omega}
=\nu\,\overline{\|\nabla\Omega\|_2^2}
+\frac14\,\overline{\|\Omega\|_2^2}.
\]

## Verification

- Exact Fourier regression passed with Python bytecode disabled, nice priority 19 and one pinned CPU on the X48 hub.
- Tested two proper quarter-turns and the reflection diag(-1,1,1), whose determinant is -1.
- The checker verifies the curl pseudovector sign, strain covariance, convection/Laplacian covariance, Betchov identity and invariance of all scalar integrals.
- Output: PASS: exact Fourier identities and O(3) covariance, including reflection sign.

## Scope

This is a conditional symmetry and identity result. It does not establish a profile, validate the numerical certificate, prove cutoff limits for the actual profile, or establish finite-time blowup. The remaining analytic task is to verify the profile's spatial estimates and the required integrations by parts or cutoff limits.

## Fleet

The latest Moana admission refresh reports zero verified eligible X24 workers. No distributed compute or numerical sweep was dispatched. The regression was a bounded one-CPU algebraic test on the X48 hub.

## Git

Worktree: ns-relative-periodic-profile-invariance-20261205
Branch: research/orthogonal-periodic-profile-invariance-20261205
Base: research/strain-stretching-sharp-bound-20261205 at b630cdc.
