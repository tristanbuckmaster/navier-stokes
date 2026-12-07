# Dimension-sharp moving-annulus residual threshold

**Date:** 2026-12-07
**Status:** conditional scaling lemma with exact-rational regression tests. Not a profile-existence result and not a verification of the Alpöge–Buckmaster certificate.
**Parent:** `DSS_RESIDUAL_TAIL_ACTIVE_PHASE_CONSTRAINTS_20261207.md`.

## 1. Setup

Let the spatial dimension be an integer (d\ge2), let (A_R=R A_1\subset\mathbb R^d) be a dilated smooth annulus, and let
\[
\Psi_R(y)=R^{-(d+1)/2}\Psi_1(y/R),\qquad \Psi_1\in H^1_0(A_1)^d.
\]
This normalization fixes the gradient norm:
\[
\|\nabla\Psi_R\|_2=R^{-3/2}\|\nabla\Psi_1\|_2,
\qquad
\|\Psi_R\|_2=R^{-1/2}\|\Psi_1\|_2.
\]
The pressure-annihilation use still requires \(\nabla\cdot\Psi_R=0\). The absolute-value estimate below does not.

Assume on the moving annulus
\[
|F(s,y)|\le C|y|^{-\beta},\qquad
R(s)=R_0e^{(s-s_0)/2}.
\]
Scaling gives
\[
\|F(s)\|_{L^2(A_R)}
\le C_1 C R^{d/2-\beta},
\qquad
|\langle F,\Psi_R\rangle|
\le C_2 C\|\Psi_1\|_2 R^{(d-1)/2-\beta}.
\]

## 2. Two distinct thresholds

Put \(a=(d-1)/2-\beta\). Since \(R(s)=R_0e^{(s-s_0)/2}\),
\[
\int_{s_0}^{\infty}R(s)^a\,ds
=
\begin{cases}
\dfrac{2R_0^a}{-a},&a<0,\\
\infty,&a\ge0.
\end{cases}
\]
Thus absolute time-integrability of this residual pairing requires
\[
\boxed{\beta>(d-1)/2.}
\]

Suppose separately that the tested signal has lower bound
\[
|S(R_0)|\ge c_*R_0^{-1/2}.
\]
The residual-to-signal ratio at the initial annulus is bounded at the scaling level by
\[
C R_0^{(d-1)/2-\beta}/(c_*R_0^{-1/2})
=(C/c_*)R_0^{d/2-\beta}.
\]
Hence asymptotic negligibility relative to that signal requires
\[
\boxed{\beta>d/2.}
\]
At \(\beta=d/2\), the ratio is scale-invariant and constants must provide a strict margin. For \((d-1)/2<\beta<d/2\), the time-integrated error is finite but this estimate does not make it small relative to the signal at large \(R_0\).

In three dimensions these thresholds are respectively \(\beta>1\) and \(\beta>3/2\), recovering the prior annular-tail calculation.

## 3. Interpretation and limits

The two thresholds answer different questions and must not be conflated. Integrability in similarity time is weaker than asymptotic domination of a nonzero signal. The result is conditional on a uniform pointwise residual bound over the entire moving annulus, the stated test normalization, and a separately established signal lower bound.

For a Navier–Stokes certificate audit, the missing tasks remain: prove the residual estimate from the actual certificate bytes, verify pressure and interface terms, justify the weak pairing at the available regularity, and certify the signal lower bound. No blow-up conclusion follows from this scaling lemma.

## 4. Regression

Run:

`python3 research/check_moving_annulus_dimension_threshold.py`

The test uses exact rational arithmetic for dimensions and exponents; it does not approximate a certificate or solve the PDE.
