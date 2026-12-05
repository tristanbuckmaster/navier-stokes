# Periodic trace-free strain/vorticity half-norm identities

**Date:** 2026-12-05
**Status:** exact Fourier/Plancherel identity on the flat three-torus; this is a domain extension of an algebraic estimate, not a profile construction or blow-up theorem.

## 1. Setup and Fourier conventions

Let \(\mathbb T^3=\mathbb R^3/(2\pi\mathbb Z)^3\) for definiteness. Let
\(W\in H^2(\mathbb T^3;\mathbb R^3)\) be divergence-free, with
\(\nabla\cdot W=0\). Define
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\Omega=\nabla\times W.
\]
Write the Fourier series
\[
W(x)=\sum_{k\in\mathbb Z^3}\widehat W(k)e^{ik\cdot x}.
\]
Divergence freedom is \(k\cdot\widehat W(k)=0\) for every
\(k\ne0\); it imposes no restriction on the constant mode \(\widehat W(0)\).

For a single mode \(k\), with polarization \(a=\widehat W(k)\), the
strain and vorticity coefficients (ignoring the common factor \(i\)) are
\[
\widehat S(k)=\tfrac12(k\otimes a+a\otimes k),\qquad
\widehat\Omega(k)=k\times a.
\]
A direct Frobenius calculation gives
\[
|\widehat S(k)|_F^2
=\tfrac12\bigl(|k|^2|a|^2+|k\cdot a|^2\bigr).
\]
For divergence-free nonzero modes this reduces to
\[
|\widehat S(k)|_F^2=\tfrac12|k\times a|^2
=\tfrac12|\widehat\Omega(k)|^2.
\]
Multiplying by \(|k|^2\) gives the corresponding gradient identity.

## 2. Zero Fourier mode

At \(k=0\), both \(\widehat S(0)\) and
\(\widehat\Omega(0)\) vanish for every constant vector
\(\widehat W(0)\). Their gradients also vanish. Thus the constant mean
velocity is unrestricted and contributes zero to all four derivative norms.
There is no need to impose zero mean on \(W\) to obtain the identities.

The fields \(S\) and \(\Omega\), however, automatically have zero spatial
mean because they are derivatives of periodic fields.

## 3. Parseval identities

Summing the modewise identities and applying Parseval yields
\[
\boxed{\|S\|_{L^2(\mathbb T^3)}^2
=\tfrac12\|\Omega\|_{L^2(\mathbb T^3)}^2,}
\]
and
\[
\boxed{\|\nabla S\|_{L^2(\mathbb T^3)}^2
=\tfrac12\|\nabla\Omega\|_{L^2(\mathbb T^3)}^2.}
\]
The identities are exact for the stated regularity by density, and extend
to any flat torus by replacing the integer frequency lattice with the
corresponding dual lattice. The common Fourier normalization factor cancels
from both sides.

## 4. Poincare and Sobolev caveat

The homogeneous whole-space Sobolev inequality cannot be copied verbatim to
arbitrary periodic functions: a nonzero constant function has zero gradient
but nonzero \(L^6\) norm. On the torus, use the mean-zero Sobolev/Poincare
inequalities. This is legitimate for \(S\) and \(\Omega\), whose means
vanish automatically:
\[
\|g\|_{L^6(\mathbb T^3)}
\le C_{\mathbb T^3}\|\nabla g\|_{L^2(\mathbb T^3)}
\quad\text{when }\int_{\mathbb T^3}g=0.
\]
The constant depends on the torus geometry/side length and the norm
normalization. Consequently the periodic weighted-strain estimate uses
\(C_{\mathbb T^3}\), not the sharp whole-space Aubin–Talenti constant
without further justification. The half-norm identities themselves are
independent of this Sobolev-constant issue.

## 5. Exact regression

Run
`python3 -B research/check_periodic_tracefree_half_identities.py`.
The checker covers zero and nonzero integer frequencies and rational
divergence-free polarizations, including the unrestricted constant mode.
It verifies the finite exact-arithmetic regression only; the Fourier
calculation above is the proof for all modes.

## 6. Scope

This establishes a domain-specific identity needed when transferring the
trace-free strain estimate to periodic profiles. It does not establish a
periodic discretely self-similar profile, its existence or stability, a
numerical certificate, or finite-time blow-up.
