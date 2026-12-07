# D19 cutoff quadrupole for a homogeneous degree -1 tail

**Date:** 2026-12-07
**Status:** exact conditional scaling identity. This is a tail diagnostic, not a pressure convergence theorem or blow-up result.

## Setup

Let the leading velocity tail be
\[
W(r,\omega)=r^{-1}a(\omega),
\]
and define the D19-invariant axial anisotropy density
\[
b(\omega)=a_3(\omega)^2-\tfrac12(a_1(\omega)^2+a_2(\omega)^2),
\qquad B=\int_{S^2}b(\omega)\,d\omega.
\]
For a smooth radial cutoff \(\chi\), equal to one near zero and compactly supported, set
\[
D_\chi(R)=\int_{\mathbb R^3}\chi(|x|/R)^2
\left(W_3^2-\tfrac12(W_1^2+W_2^2)\right)dx.
\]

## Exact homogeneous-tail formula

Polar coordinates cancel the powers \(r^2\cdot r^{-2}\), giving
\[
\boxed{D_\chi(R)=R\,B\int_0^\infty\chi(s)^2\,ds.}
\]
Consequently
\[
\boxed{\frac{dD_\chi}{d\log R}=D_\chi(R).}
\]
The same result follows from the transition-shell identity
\[
\frac{dD_\chi}{d\log R}
=-2\int s\chi(s)\chi'(s)\,ds\;R B
=R B\int\chi(s)^2ds,
\]
where integration by parts uses compact support and regularity at the origin.

Thus:
- If \(B\ne0\), the cutoff quadrupole coefficient grows linearly in \(R\); it cannot converge to a finite unrenormalized constant.
- If \(B=0\), the exact homogeneous leading term cancels, but this says nothing about the next asymptotic coefficient or a nonhomogeneous remainder.
- D19 symmetry restricts the integrated tensor to the axial scalar channel, but does not force \(B=0\).

## Explicit quintic cutoff

For \(0\le s\le1\), take
\[
\chi(s)=1-10s^3+15s^4-6s^5,
\]
and zero for \(s\ge1\). This polynomial is not flat on a neighborhood of zero; it has chi(0)=1, chi'(0)=chi''(0)=0, and is a C² radial-compatible test cutoff. For this explicit profile the normalization is
\[
\int_0^1\chi(s)^2ds=\frac{181}{462}.
\]
Hence \(D_\chi(R)=\frac{181}{462}RB\).

## Limits and next obligation

The identity is kinematic. It does not identify the actual angular coefficient of the Alpöge–Buckmaster profile, prove it is nonzero, or control its subleading tail. A valid pressure conclusion requires the actual profile coefficients, uniform angular remainder bounds, core/tail matching, canonical Riesz pressure and phase-dependent cutoff errors. The quadrupole is the next allowed D19-invariant tensor channel after the vector dipole is eliminated by the combined 19-fold rotation and half-turn.

No profile existence, finite-energy realization, regularity failure, or blow-up follows.
