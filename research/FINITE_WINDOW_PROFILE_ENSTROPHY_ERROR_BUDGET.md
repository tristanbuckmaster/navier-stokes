# Finite-window enstrophy error budget for approximate DSS profiles

**Date:** 2026-12-05

**Status:** exact finite-window identity and rigorous necessary estimate under stated hypotheses; not a blow-up theorem.

## 1. Motivation

A computed discretely self-similar profile is rarely exactly periodic at the ends of a finite similarity-time window. Combining a nonzero PDE residual with an assumed period closure can therefore understate the error. The endpoint enstrophy defect must be retained explicitly.

Let \(W(s,y)\) be smooth and divergence-free on \([s_0,s_1]\times\mathbb R^3\), with sufficient spatial decay for the integrations by parts. Let \(S=s_1-s_0>0\), and suppose its profile-equation residual is
\[
R=\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q.
\]
Set \(G(s)=\|\nabla W(s)\|_2^2\), \(D(s)=\|\Delta W(s)\|_2^2\), and
\[
N(s)=\int (W\cdot\nabla)W\cdot(-\Delta W)\,dy.
\]
For any integrable quantity define \(\langle F\rangle=S^{-1}\int_{s_0}^{s_1}F(s)\,ds\).

## 2. Exact finite-window identity

Pair the residual equation with \(-\Delta W\), obtaining
\[
\tfrac12G'(s)+\nu D(s)+N(s)+\tfrac14G(s)
=\langle R(s),-\Delta W(s)\rangle_{L^2_y}.
\]
Integrating over the finite window gives
\[
\boxed{\langle N\rangle=\langle\langle R,-\Delta W\rangle\rangle
-\nu\langle D\rangle-\tfrac14\langle G\rangle
-\frac{G(s_1)-G(s_0)}{2S}.}
\]
The double brackets on the residual term mean the time average of its spatial inner product. No periodicity assumption is used.

## 3. Certified residual and endpoint-defect estimate

Let
\[
\epsilon_R=\langle\|R(s)\|_2^2\rangle^{1/2},\qquad
D_2=\langle D\rangle^{1/2},\qquad
\delta_G=|G(s_1)-G(s_0)|.
\]
Cauchy–Schwarz yields
\[
\boxed{\langle-N\rangle\geq
\nu D_2^2+\tfrac14\langle G\rangle
-\epsilon_R D_2-\frac{\delta_G}{2S}.}
\]
Thus two independent defects consume the enstrophy-balance margin: the PDE residual in \(L_s^2L_y^2\), and the endpoint mismatch in \(\|\nabla W\|_2^2\). Exact periodicity is the special case \(\delta_G=0\); an exact profile equation is the special case \(\epsilon_R=0\).

A certificate may replace \(\delta_G\) by a rigorously bounded endpoint interval difference. It must not replace it with a visually small plot discrepancy or a floating-point estimate without an outward error enclosure.

## 4. Use as a falsification test

For a candidate profile, compute outward-rounded enclosures for \(\epsilon_R\), \(D_2\), \(\langle G\rangle\), and both endpoint values of \(G\). Independently compute the mean nonlinear term in gradient and vorticity forms. If a rigorous upper bound for \(\langle-N\rangle\) is smaller than the right-hand side of the boxed lower bound, the candidate is excluded under the stated smoothness and decay hypotheses.

Conversely, satisfying this inequality is only a necessary consistency check. It does not prove existence, stability, exact periodicity, matching to smooth initial data, or blow-up.

## 5. Scope

This estimate is designed for finite-window numerical and computer-assisted profile searches. It is not a replacement for the full PDE residual estimate, spatial-tail bounds, or perturbative construction. It does not establish unforced Navier–Stokes blow-up or global regularity.
