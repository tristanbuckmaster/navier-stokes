# Necessary lower bound on the time-supremum enstrophy product

**Date:** 2026-12-05
**Status:** conditional necessary estimate obtained by combining the averaged vorticity identity, Jensen, Sobolev interpolation, and the sharp trace-free strain factor. Not a profile construction or blow-up theorem.

## 1. Profile quantities and mean strain constraint

Let \(W(s,y)\) be a smooth, divergence-free, spatially decaying, similarity-time-periodic profile on \(\mathbb R^3\). Put
\[
\Omega=\nabla\times W,\quad S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),
\]
\[
A(s)=\|\nabla\Omega(s)\|_2^2,\qquad B(s)=\|\Omega(s)\|_2^2,
\]
and denote period averages by \(\bar A,\bar B\), with \(\bar B>0\). Define
\[
A_*=\operatorname*{ess\,sup}_s A(s),\qquad
B_*=\operatorname*{ess\,sup}_s B(s),\qquad
r=\bar A/\bar B.
\]
The averaged vorticity-enstrophy identity gives
\[
\mathbb E_\mu[\lambda_{\max}(S)]
\ge\kappa:=\frac14+\nu r,
\qquad
d\mu=\bar B^{-1}|\Omega|^2\,dy\,ds
\]
(with the period normalization in \(ds\)).

Jensen therefore forces the full enstrophy-weighted strain second moment to satisfy
\[
Q:=\mathbb E_\mu[\lambda_{\max}(S)^2]\ge\kappa^2.
\]

## 2. Sobolev upper bound with the sharp trace-free factor

For trace-free symmetric \(S\),
\[
\lambda_{\max}(S)^2\le\tfrac23|S|_F^2.
\]
Using homogeneous Sobolev constants \(C_\Omega,C_S\) for \(\Omega,S\), Hölder/interpolation and divergence-free Plancherel give
\[
\int|\Omega|^2\lambda_{\max}(S)^2
\le \frac{C_\Omega^2C_S}{3}A(s)^{3/2}B(s)^{1/2}.
\]
The time-supremum bounds imply
\[
A(s)^{3/2}B(s)^{1/2}
\le \sqrt{A_*B_*}\,A(s).
\]
Consequently
\[
Q\le\frac{C_\Omega^2C_S}{3}\sqrt{A_*B_*}\,r.
\]
Combining with \(Q\ge(1/4+\nu r)^2\) yields
\[
\sqrt{A_*B_*}
\ge \frac{3}{C_\Omega^2C_S}
\frac{(1/4+\nu r)^2}{r}.
\]

## 3. Optimize over the unknown ratio

For \(r>0\),
\[
\frac{(1/4+\nu r)^2}{r}
=\nu^2r+\frac\nu2+\frac1{16r}.
\]
By AM–GM, \(\nu^2r+1/(16r)\ge\nu/2\), with equality at
\(r_*=1/(4\nu)\). Thus
\[
\boxed{
\sqrt{A_*B_*}\ge\frac{3\nu}{C_\Omega^2C_S}.
}
\]
This removes the unknown ratio \(\bar A/\bar B\) from the necessary condition.

If the same sharp scalar Sobolev constant is valid for vector and tensor fields by Kato,
\[
C_\Omega=C_S=C_{\rm Sob}
=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},
\qquad
C_{\rm Sob}^3=\frac{4}{3\sqrt3\,\pi^2},
\]
then
\[
\boxed{
\sqrt{A_*B_*}\ge\frac{9\sqrt3\,\pi^2}{4}\,\nu,
\qquad
A_*B_*\ge\frac{243\pi^4}{16}\,\nu^2.
}
\]
The equality ratio \(r_*=1/(4\nu)\) is only the optimizer of this scalar necessary bound; it does not imply equality in the PDE/Sobolev estimates.

## 4. Interpretation and limitations

A candidate profile or certificate that rigorously gives a smaller value of \(A_*B_*\) is incompatible with this smooth decaying periodic-profile class. Conversely, satisfying the lower bound does not establish a profile or blow-up.

The bound still depends on finite, global-in-space, uniform-in-similarity-time suprema \(A_*,B_*\), and on the averaged vorticity identity. It must not be applied using sampled maxima or truncated spatial domains without certified tail and interpolation errors. The Sobolev constants and Plancherel identities must use the same norm conventions as the certificate.

## 5. Reproduction

Run:
python3 -B research/check_strain_time_supremum_product.py

The exact-rational checker verifies the minimizer \(r_*=1/(4\nu)\), the minimum \(\nu\), and the rational part of the sharp Sobolev prefactor. It does not verify the analytic Sobolev inequalities or the profile hypotheses.
