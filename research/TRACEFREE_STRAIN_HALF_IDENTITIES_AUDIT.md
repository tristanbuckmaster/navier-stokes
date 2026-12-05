# Audit of the trace-free strain factor and exact half-norm identities

**Date:** 2026-12-05
**Status:** independent algebraic audit of a conditional profile estimate. This is not a Navier–Stokes blow-up result.

## 1. Trace-free spectral factor

For a real symmetric trace-free (3\times3) matrix (S), let its eigenvalues be
\(\lambda_1,\lambda_2,\lambda_3\), with sum zero. For any eigenvalue, say
\(\lambda_1=-(\lambda_2+\lambda_3)\), Cauchy–Schwarz gives
\[
\lambda_1^2=(\lambda_2+\lambda_3)^2
\le 2(\lambda_2^2+\lambda_3^2).
\]
Hence
\[
3\lambda_1^2\le 2(\lambda_1^2+\lambda_2^2+\lambda_3^2)
=2|S|_F^2,
\]
and therefore
\[
\boxed{\lambda_{\max}(S)^2\le \tfrac23|S|_F^2.}
\]
The constant (2/3) is sharp: equality is attained by eigenvalues
\((2a,-a,-a)\), (a\ne0).

## 2. Exact strain/vorticity Plancherel identities

Let (W\) be a sufficiently regular, decaying divergence-free vector field on
\(\mathbb R^3\), and set
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\Omega=\nabla\times W.
\]
For each Fourier frequency \(\xi\), divergence freedom gives
\(\xi\cdot\widehat W(\xi)=0\). Consequently,
\[
|\widehat S(\xi)|_F^2
=\tfrac14|\xi\otimes\widehat W+\widehat W\otimes\xi|_F^2
=\tfrac12|\xi|^2|\widehat W|^2
=\tfrac12|\widehat\Omega|^2.
\]
Multiplying by \(|\xi|^2\) and integrating yields the second identity:
\[
\boxed{\|S\|_2^2=\tfrac12\|\Omega\|_2^2,\qquad
\|\nabla S\|_2^2=\tfrac12\|\nabla\Omega\|_2^2.}
\]
The same identities follow by integration by parts, provided the boundary
terms vanish. The hypotheses (decay/periodicity and sufficient regularity)
are essential; do not apply them to truncated domains without boundary-error
terms.

## 3. Consequence for the weighted strain estimate

Write
\[
A=\|\nabla\Omega\|_2^2,\qquad B=\|\Omega\|_2^2.
\]
Use the scalar Sobolev inequality and Kato's inequality componentwise:
\[
\|\Omega\|_6^2\le C_{\rm Sob}^2 A,
\qquad
\|S\|_3^2\le \|S\|_2\|S\|_6
\le C_{\rm Sob}\|S\|_2\|\nabla S\|_2
=\tfrac12 C_{\rm Sob} A^{1/2}B^{1/2}.
\]
Combining with the sharp trace-free factor,
\[
\begin{aligned}
\int |\Omega|^2\lambda_{\max}(S)^2
&\le \tfrac23\|\Omega\|_6^2\|S\|_3^2\\
&\le \tfrac13 C_{\rm Sob}^3 A^{3/2}B^{1/2}.
\end{aligned}
\]
Thus the coefficient (C_{\rm Sob}^3/3), rather than
(2C_{\rm Sob}^3/3), is justified precisely by **both** exact half-norm
identities. If either identity is unavailable, retain the weaker coefficient
or explicitly account for the missing factor.

For a periodic-in-similarity-time profile, if
\(A_* = \operatorname*{ess\,sup}_s A(s)\),
\(B_* = \operatorname*{ess\,sup}_s B(s)\), and
\(r=\bar A/\bar B\), then
\[
\overline{A^{3/2}B^{1/2}}
\le \sqrt{A_*B_*}\,\bar A.
\]
This gives the averaged upper bound used in the time-supremum product
obstruction. It still requires finite global spatial norms and genuine
similarity-time essential suprema, not sampled maxima.

## 4. Independent check

Run `python3 -B research/check_tracefree_strain_half_identities.py`.
The checker tests the Fourier-mode identity on exact integer vectors and
tests the sharp (2/3) matrix inequality on a finite family of rational
symmetric trace-free matrices. The finite test is a regression aid; the
proof above supplies the universal algebraic argument.

## 5. Scope

This audit validates the algebraic constants in a conditional estimate. It
does not produce the profile, establish the required uniform-in-time bounds,
verify a numerical certificate, or prove finite-time blow-up.
