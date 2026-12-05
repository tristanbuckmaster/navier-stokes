# Nonlinear stress stability of the solenoidal cutoff

**Date:** 2026-12-05  
**Status:** conditional quantitative estimate for the Bogovskii-corrected cutoff.  
**Scope:** controls the nonlinear Navier–Stokes term in \(H^{-1}\); does not control the full similarity-profile residual.

## Setup

Assume
\[
|W(y)|\le C(1+|y|)^{-1},\qquad \nabla\cdot W=0.
\]
Let \(\chi_R(y)=\chi(y/R)\), with \(\chi=1\) on \(B_1\), \(\chi=0\) outside \(B_2\), and \(0\le\chi\le C\). Put \(U_R=\chi_R W\) and \(f_R=\nabla\cdot U_R\). On \(A_R=\{R<|y|<2R\}\), suppose the Bogovskii correction \(B_R\in H^1_0(A_R;\mathbb R^3)\) satisfies
\[
\nabla\cdot B_R=-f_R,\qquad
\|\nabla B_R\|_2\le C R^{-1/2},\qquad
\|B_R\|_2\le C R^{1/2}.
\tag{1}
\]
The corrected field \(V_R=U_R+B_R\), extended by zero outside its support where appropriate, is divergence-free.

## Lemma

Under these hypotheses,
\[
\boxed{\|V_R\otimes V_R-W\otimes W\|_{L^2(\mathbb R^3)}
\le C R^{-1/2}.}
\tag{2}
\]
Consequently, for the Leray projection \(\mathbb P\),
\[
\boxed{\|\mathbb P\nabla\cdot(V_R\otimes V_R-W\otimes W)\|_{H^{-1}}
\le C R^{-1/2}.}
\tag{3}
\]

## Proof

First, the velocity tail gives
\[
\|(1-\chi_R)W\otimes W\|_2^2
\le C\int_R^\infty r^2r^{-4}\,dr
\le C R^{-1},
\]
so
\[
\|U_R\otimes U_R-W\otimes W\|_2\le C R^{-1/2}.
\tag{4}
\]

On \(A_R\), \(\|U_R\|_\infty\le C R^{-1}\). The zero extension of \(B_R\) belongs to \(H^1(\mathbb R^3)\), so the Sobolev inequality and (1) give
\[
\|B_R\|_6\le C\|\nabla B_R\|_2\le C R^{-1/2}.
\]
Interpolation between \(L^2\) and \(L^6\) yields
\[
\|B_R\|_4
\le \|B_R\|_2^{1/4}\|B_R\|_6^{3/4}
\le C R^{1/8}R^{-3/8}
=C R^{-1/4}.
\tag{5}
\]
Therefore
\[
\|U_R\otimes B_R\|_2
\le\|U_R\|_\infty\|B_R\|_2
\le C R^{-1/2},
\]
and
\[
\|B_R\otimes B_R\|_2=\|B_R\|_4^2\le C R^{-1/2}.
\tag{6}
\]
Since
\[
V_R\otimes V_R-U_R\otimes U_R
=U_R\otimes B_R+B_R\otimes U_R+B_R\otimes B_R,
\]
(4)–(6) prove (2).

For any \(F\in L^2(\mathbb R^3;\mathbb R^{3\times3})\), distributional divergence satisfies
\[
\|\nabla\cdot F\|_{H^{-1}}\le\|F\|_2.
\]
The Leray projection is an \(L^2\)-bounded Fourier multiplier of operator norm at most one and extends boundedly to \(H^{-1}\). Applying these facts to the stress difference proves (3). \(\square\)

## Interpretation

This estimate closes one part of the localization bookkeeping: the nonlinear transport stress changes by \(O(R^{-1/2})\) in \(L^2\), equivalently its Leray-projected divergence changes by \(O(R^{-1/2})\) in \(H^{-1}\), under the stated Bogovskii bounds.

It is not a bound for the entire similarity operator. In particular, the dilation term \(y\cdot\nabla B_R\), the time derivative of the correction, and the pressure/mode-correction couplings require separate estimates. The estimate also does not show that the actual published localization uses this exact correction or norm budget.

## Exponent audit

The powers are:
- velocity tail stress: \(R^{-1/2}\);
- \(U_R B_R\): \(R^{-1}R^{1/2}=R^{-1/2}\);
- \(B_R\) in \(L^6\): \(R^{-1/2}\);
- \(B_R\) in \(L^4\): \(R^{(1/2)/4}R^{(-1/2)3/4}=R^{-1/4}\);
- \(B_R B_R\) in \(L^2\): \(R^{-1/2}\).

All constants depend on the fixed cutoff, profile decay constant, and Bogovskii operator norm, but not on \(R\).
