# Vorticity profile equation and periodic enstrophy balance

**Correction/audit date:** 2026-12-05

**Status:** exact identity for the smooth periodic-up-to-isometry strong profile.

## 1. Start from the velocity profile equation

In the viscosity-one backward-similarity normalization, the velocity profile satisfies
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\Delta W,
\qquad \nabla\cdot W=0.
\]
Set \(\omega=\nabla\times W\).

The curl of the dilation field is
\[
\nabla\times\big((y\cdot\nabla)W\big)
=(y\cdot\nabla)\omega+\omega.
\]
The additional \(\omega\) term is essential: it comes from differentiating the factor \(y\). Also, for divergence-free \(W\),
\[
\nabla\times\big((W\cdot\nabla)W\big)
=(W\cdot\nabla)\omega-(\omega\cdot\nabla)W.
\]
Therefore the correct vorticity profile equation is
\[
\boxed{
\partial_s\omega+\omega+\frac12(y\cdot\nabla)\omega
 +(W\cdot\nabla)\omega
=(\omega\cdot\nabla)W+\Delta\omega.}
\]
A formula with only \(\frac12\omega\) in front of the vorticity is missing the commutator contribution from \(\nabla\times((y\cdot\nabla)W)\).

## 2. Periodic-up-to-isometry enstrophy identity

Assume
\[
W(s+P,y)=U W(s,U^{-1}y),\qquad U^\mathsf TU=I,
\]
and the strong-profile decay
\[
|\omega(s,y)|\le C(1+|y|)^{-2},\qquad
|\nabla\omega(s,y)|\le C(1+|y|)^{-3}.
\]
Let
\[
S=\frac12(\nabla W+\nabla W^\mathsf T).
\]
Pair the vorticity equation with \(\omega\) and integrate over \([0,P]\times B_R\).

The time endpoint term vanishes because \(U\) is orthogonal and maps \(B_R\) onto itself. The zero-order and dilation terms combine to
\[
\begin{aligned}
&\int_{B_R}\left(|\omega|^2+
\frac12(y\cdot\nabla\omega)\cdot\omega\right)dy\\
&\qquad=\frac14\int_{B_R}|\omega|^2dy
+\frac R4\int_{\partial B_R}|\omega|^2dS.
\end{aligned}
\]
The transport term is
\[
\int_{B_R}(W\cdot\nabla)\omega\cdot\omega\,dy
=\frac12\int_{\partial B_R}|\omega|^2W\cdot n\,dS.
\]
The stretching term is
\[
(\omega\cdot\nabla)W\cdot\omega
=\omega^\mathsf TS\omega,
\]
because the antisymmetric part of \(\nabla W\) has zero quadratic form. Finally,
\[
\int_{B_R}\Delta\omega\cdot\omega\,dy
=-\int_{B_R}|\nabla\omega|^2dy
+\int_{\partial B_R}\omega\cdot\partial_n\omega\,dS.
\]

The boundary terms vanish as \(R\to\infty\):
\[
R\int_{\partial B_R}|\omega|^2=O(R^{-1}),\quad
\int_{\partial B_R}|\omega|^2|W|=O(R^{-3}),\quad
\int_{\partial B_R}|\omega||\nabla\omega|=O(R^{-3}).
\]
Consequently
\[
\boxed{
\int_0^P\int_{\mathbb R^3}\omega^\mathsf TS\omega\,dy\,ds
=\frac14\int_0^P\int_{\mathbb R^3}|\omega|^2\,dy\,ds
+\int_0^P\int_{\mathbb R^3}|\nabla\omega|^2\,dy\,ds.}
\]

## 3. General viscosity normalization

If the Laplacian in the velocity profile equation is \(\nu\Delta W\), the vorticity diffusion term is \(\nu\Delta\omega\), and the last term in the identity becomes
\[
\nu\int_0^P\int_{\mathbb R^3}|\nabla\omega|^2.
\]
The Alpöge–Buckmaster profile theorem and the associated research notes use the normalized coefficient \(\nu=1\).

## 4. Consequences and audit scope

This correction changes the displayed vorticity equation but **does not change** the enstrophy identity used in the Hardy-enhanced strain bound: the correct curl equation has coefficient \(1\) on \(\omega\), which combines with the dilation term to produce the positive \(\frac14\|\omega\|_2^2\) term.

The identity is conditional on the smooth strong-profile decay and periodic-up-to-isometry assumptions. It does not apply directly to the weak profile before its regularity/decay upgrade, does not verify the external numerical certificate, and does not prove profile existence or finite-time blow-up.
