# Canonical pressure kernel: distributional contact-term audit
Date: 2026-12-07 UTC
Parent: DSS_CANONICAL_PRESSURE_TAIL_DERIVATION_20261207_GPT62.md
Classification: exact distributional normalization correction; conditional pressure-tail estimate remains conditional on the stated pointwise profile bounds.

## Correction
The double-Riesz kernel is not only its off-origin principal-value kernel. With
\[
q=\partial_i\partial_j(-\Delta)^{-1}f_{ij},\qquad
\Gamma(x)=\frac{1}{4\pi|x|},\quad -\Delta\Gamma=\delta_0,
\]
the distributional Hessian is
\[
\partial_i\partial_j\Gamma
=\operatorname{p.v.}\frac{3x_ix_j-|x|^2\delta_{ij}}{4\pi|x|^5}
-\frac13\delta_{ij}\delta_0.
\]
Thus the pressure includes the local contact term
\[
q(x)=\operatorname{p.v.}\int K_{ij}(x-y)f_{ij}(y)\,dy
-\frac13\operatorname{tr}f(x).
\]
For f=W\otimes W, the contact term is -|W(x)|^2/3 and is O(A^2|x|^-2) under |W|<=A(1+|x|)^-1. It therefore preserves the O(A^2|x|^-2) tail conclusion, but it must be present in any exact normalization comparison or Mellin/spherical-harmonic reconstruction.

## Proof impact
The four-region estimate for the principal-value part is unchanged:
- interior |y|<R/2: O(A^2 R^-2);
- local ball |x-y|<R/2 after subtracting f(x): O(A^2 R^-2);
- transition annulus: O(A^2 R^-2);
- exterior |y|>2R: O(A^2 R^-2).

Add the contact term separately. This avoids silently identifying the distributional Riesz kernel with its off-origin representative. The estimate is still conditional on the global pointwise bounds for W and grad W; finite energy alone does not supply them.

## Exact isotropic regression
For f=c I, the off-origin trace of K vanishes because
\[
\sum_i(3x_i^2-|x|^2)/(4\pi|x|^5)=0.
\]
The contact term has trace -c. This agrees with the Fourier multiplier
\[
\sum_i\widehat{R_iR_i f}=-\sum_i\frac{\xi_i^2}{|\xi|^2}c=-c
\]
for nonzero frequency. Any implementation returning zero for a constant isotropic tensor has dropped the distributional contact term.

## Scope
This is a normalization correction and a tail-estimate bookkeeping improvement. It does not recover the missing numerical certificate, establish the profile decay assumptions, construct a DSS profile, or prove blow-up.
