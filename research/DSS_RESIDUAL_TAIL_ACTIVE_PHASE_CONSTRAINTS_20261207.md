# DSS residual-tail threshold and active-parameter phase constraints

Date: 2026-12-07  
Status: exact scaling lemma plus rational regression tests; conditional and not a verification of the unreleased Alpöge–Buckmaster certificate.

## 1. Annular pairing threshold

Let A_R=R A_1 in R^3, where A_1 is a fixed smooth annulus bounded away from the origin. Let
\[
\Psi_R(y)=R^{-2}\Psi_1(y/R),\qquad \Psi_1\in H^1_0(A_1)^3.
\]
The solenoidal property is needed to annihilate a pure pressure gradient in a weak pairing; it is not needed for the absolute-value estimate below.

Assume a uniform pointwise residual bound on the moving annulus:
\[
|F(s,y)|\le C |y|^{-\beta},\qquad y\in A_{R(s)},\quad
R(s)=R_0 e^{(s-s_0)/2}.
\]
Scaling gives
\[
\|F(s)\|_{L^2(A_R)}\le C_1 C R^{3/2-\beta},\qquad
\|\Psi_R\|_2=R^{-1/2}\|\Psi_1\|_2.
\]
Consequently
\[
|\langle F,\Psi_R\rangle|\le C_2 C\|\Psi_1\|_2 R^{1-\beta}.
\]
For beta>1, integration in similarity time yields
\[
\int_{s_0}^{\infty}|\langle F,\Psi_R\rangle|\,ds
\le \frac{2C_2 C\|\Psi_1\|_2}{\beta-1}R_0^{1-\beta}.
\]
If the signal is bounded below by c_* R_0^(-1/2), the residual-to-signal ratio scales as
\[
R_0^{3/2-\beta}.
\]

Thus:
- beta>3/2: the residual is asymptotically negligible relative to this signal;
- beta=3/2: same scale, requiring a strict constant margin;
- 1<beta<3/2: time-integrable but not negligible at large scale;
- beta<=1: this estimate does not yield an integrable infinite-time tail.

The exponent is dimension-specific: the calculation uses three spatial dimensions and the stated R^-2 test normalization.

## 2. Leading DSS phase cancellation

For a leading harmonic of the Appendix B.1 ansatz, the cited Appendix C.4 computation gives the leading residual multiplier
\[
i\ell\left(\frac c2-\frac{2\pi}{S}\right).
\]
For every active nonzero leading harmonic, square-integrability of the residual forces
\[
c=\frac{4\pi}{S}.
\]
With the affine parameterization
\[
c(\alpha)=c(0)+k\cdot\alpha,\qquad
S(\alpha)^{-1}=S(0)^{-1}+\zeta\cdot\alpha,
\]
the necessary compatibility is
\[
(k-4\pi\zeta)\cdot\alpha=0
\]
on every parameter direction for which a nonzero leading harmonic is active.

**Important qualification:** the vector identity zeta=k/(4 pi) follows only if the active parameter directions span the full parameter space. If the active directions span a proper subspace, only the projected relation is forced. The theorem permits parameter sets with empty interior, so assuming full-dimensional activity would be unjustified.

Coincident leading modes must first be grouped by their complete time, azimuthal and logarithmic-radial frequency. The L2 argument forces the combined coefficient of each independent oscillatory class to vanish; it does not force duplicate representations separately to vanish.

## 3. Conditional r^-2 tail implication

The finite-harmonic radial ansatz has leading amplitudes proportional to
\[
1-\sigma=\frac{L}{r+L}=O(r^{-1}).
\]
After the exact leading phase cancellation, the remaining amplitude correction is O(r^-2). The nonlinear term and Laplacian are O(r^-3) when W=O(r^-1), grad W=O(r^-2), and D^2 W=O(r^-3); the stated pressure correction is also O(r^-3) when its scalar potential is O(r^-2), and compactly supported forcing vanishes outside its support.

This suggests a uniform pointwise residual tail O(r^-2), which is safely above the beta=3/2 threshold. It is still conditional on checking the complete residual representative, all phase derivatives, angular/time/parameter uniformity, polynomial cell joins, and the pressure convention from the actual certificate bytes.

## 4. Regression checks

The script check_dss_tail_scaling_exact.py uses only Python exact Fraction arithmetic to check:
- the annular pairing and relative-signal exponents;
- the beta=1 time-integrability threshold;
- the strict beta=3/2 relative-signal threshold;
- the distinction between full-span and lower-dimensional active-parameter constraints.

Run: python3 research/check_dss_tail_scaling_exact.py

The regression test checks algebraic consequences of assumptions. It does not compute certificate constants, inspect certificate bytes, or prove profile existence.

## 5. Next falsification targets

1. Obtain the authors' exact certificate and pin its hash.
2. Canonicalize duplicate leading modes by complete frequency.
3. Verify (k-4 pi zeta) dot alpha=0 on the actual active parameter span, with the paper's exact phase conventions.
4. Enclose the full residual expansion and its first required derivatives uniformly over every polynomial cell and parameter.
5. Check the pressure correction, cell interfaces and forcing support.
6. Produce a certified value of C_tail; no numerical constant is asserted here.
7. Justify the moving-test pairing at the regularity of the actual error equation.

No blow-up conclusion follows from this conditional scaling lemma alone.
