# Periodic similarity-profile energy identity and scale obstruction

**Date:** 2026-12-05  
**Status:** exact identity under smoothness/decay and periodicity assumptions; restricted profile-family obstruction only.  
**Parent:** `TEMPORAL_DILATION_COERCIVITY.md` and `LOW_FREQUENCY_SCALE_OBSTRUCTION.md`.

## 1. Profile equation and energy pairing

Consider a smooth divergence-free solution of the unforced similarity-profile equation on \(\mathbb R^3\):
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W+\tfrac12(y\cdot\nabla W+W)+\nabla q=0.
\]
Assume sufficient spatial decay for integration by parts and pressure cancellation, and periodicity in similarity time with period \(T\). Pair with \(W\) and integrate over space:
- \(\langle\partial_sW,W\rangle=\tfrac12\partial_s\|W\|_2^2\);
- \(-\langle\Delta W,W\rangle=\|\nabla W\|_2^2\);
- \(\langle(W\cdot\nabla)W,W\rangle=0\) by incompressibility;
- \(\langle\nabla q,W\rangle=0\);
- \(\langle\tfrac12(y\cdot\nabla W+W),W\rangle=-\tfrac14\|W\|_2^2\) in dimension three.

Thus
\[
\boxed{\tfrac12\partial_s\|W(s)\|_2^2+\nu\|\nabla W(s)\|_2^2-\tfrac14\|W(s)\|_2^2=0.}
\]
Integrating over one period gives the exact balance
\[
\boxed{\nu\int_0^T\|\nabla W(s)\|_2^2\,ds
=\tfrac14\int_0^T\|W(s)\|_2^2\,ds.}
\]
The identity is necessary, not sufficient, for a profile.

## 2. Dilation scaling

For \(W_L(s,y)=\Phi(s,y/L)\),
\[
\int_0^T\|W_L(s)\|_2^2ds=L^3\int_0^T\|\Phi(s)\|_2^2ds,
\qquad
\int_0^T\|\nabla W_L(s)\|_2^2ds=L\int_0^T\|\nabla_z\Phi(s)\|_2^2ds.
\]
Therefore any exact periodic profile in this family must satisfy
\[
\boxed{\nu L\int_0^T\|\nabla_z\Phi\|_2^2ds
=\tfrac14L^3\int_0^T\|\Phi\|_2^2ds.}
\]
For a fixed nonzero \(\Phi\), this forces
\[
L^2=4\nu\,\frac{\int_0^T\|\nabla_z\Phi\|_2^2ds}
{\int_0^T\|\Phi\|_2^2ds},
\]
so no fixed-shape dilation sequence with \(L\to\infty\) can consist of exact periodic profiles. More generally, such a sequence is excluded if the rescaled gradient-to-mass ratio stays uniformly bounded while the rescaled mass stays bounded away from zero.

## 3. Relation to the temporal-dilation estimate

The energy identity uses the cancellation of the quadratic transport term when paired with \(W\), whereas the temporal-dilation estimate controls \(\partial_sW+\mathcal DW\) in spacetime \(L^2\). These are complementary necessary conditions. Neither controls the full nonlinear profile equation by itself, and neither rules out profiles with multi-scale concentration or unbounded rescaled gradient ratio.

## 4. Limitations

- The integration by parts requires the stated decay/regularity; non-decaying critical tails require cutoffs and a justified limit, including pressure-flux terms.
- Time periodicity is used to remove the endpoint energy difference. For nonperiodic profiles, retain \(\tfrac12(\|W(T)\|_2^2-\|W(0)\|_2^2)\).
- This does not prove that a Navier–Stokes blow-up profile exists or does not exist.
- The scale obstruction applies to a fixed-shape or uniformly controlled dilation family, not arbitrary profiles.

**Evidence classification:** exact energy pairing and scaling identity under explicit assumptions; no numerical certificate and no blow-up theorem.
