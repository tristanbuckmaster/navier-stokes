# Periodic strain/vorticity half-norm identities

**Date:** 2026-12-05  
**Status:** exact domain extension of a Fourier identity; not a profile construction or blow-up theorem.

## 1. Statement on the three-torus

Let \(W\in H^1(\mathbb T^3;\mathbb R^3)\) be divergence-free and define
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\Omega=\nabla\times W.
\]
With the same normalization of the torus measure on both sides, Parseval gives
\[
\boxed{\|S\|_{L^2(\mathbb T^3)}^2
=\tfrac12\|\Omega\|_{L^2(\mathbb T^3)}^2,\qquad
\|\nabla S\|_{L^2(\mathbb T^3)}^2
=\tfrac12\|\nabla\Omega\|_{L^2(\mathbb T^3)}^2.}
\]
No spatial-decay hypothesis is needed on the torus. The identities hold for Sobolev fields by density after proving them for trigonometric polynomials.

## 2. Fourier-mode derivation, including the zero mode

For a Fourier frequency \(k\in\mathbb Z^3\), divergence freedom gives
\[
k\cdot\widehat W(k)=0.
\]
For \(k\ne0\), the symmetric-gradient coefficient is
\[
\widehat S(k)=\tfrac{i}{2}
\big(k\otimes\widehat W(k)+\widehat W(k)\otimes k\big).
\]
Using \(k\cdot\widehat W(k)=0\),
\[
|\widehat S(k)|_F^2
=\tfrac12|k|^2|\widehat W(k)|^2
=\tfrac12|k\times\widehat W(k)|^2
=\tfrac12|\widehat\Omega(k)|^2.
\]
Multiplication by \(|k|^2\) proves the derivative identity mode by mode. At \(k=0\), both \(\widehat S(0)\) and \(\widehat\Omega(0)\) vanish because they are derivatives of a periodic field. Thus the zero mode contributes zero to both identities; the mean of \(W\) itself is unrestricted.

## 3. Consequences and caveats for periodic estimates

Both \(S\) and \(\Omega\) have zero spatial mean. Therefore Poincare's inequality controls their \(L^2\) norms by their first derivatives, with constants depending on the torus periods. Periodic Sobolev estimates can consequently be written in homogeneous-looking form after inserting the corresponding Poincare constant.

For example, with a torus-dependent constant \(C_{\mathbb T}\),
\[
\|\Omega\|_6\le C_{\mathbb T}\|\nabla\Omega\|_2,
\qquad
\|S\|_6\le C_{\mathbb T}\|\nabla S\|_2.
\]
The half-norm identities then transfer the whole-space interpolation estimates to the torus, but the constants and any mean/zero-mode hypotheses must be stated explicitly. One must not use the whole-space homogeneous Sobolev constant unchanged without proving the periodic inequality.

## 4. Verification

Run `python3 -B research/check_periodic_tracefree_half_identities.py`. The exact-rational regression checks the mode identities for zero and nonzero integer frequencies and divergence-free rational polarizations. The proof above, not the finite regression, establishes the general identity.

## 5. Scope

This extends the exact algebraic identities to the periodic domain relevant to the unforced torus problem. It does not establish the periodic profile, the needed time-uniform bounds, the numerical certificate, or finite-time blow-up.
