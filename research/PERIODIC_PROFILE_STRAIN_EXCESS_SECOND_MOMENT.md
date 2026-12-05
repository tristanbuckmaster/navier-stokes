# A second-moment lower bound for periodic-profile strain excess

**Date:** 2026-12-05
**Status:** exact consequence of the averaged vorticity-enstrophy identity.
**Scope:** the same smooth, decaying, periodic self-similar profile hypotheses as the strain-superlevel concentration note. This is a necessary profile constraint, not a profile construction or a blow-up theorem.

## 1. Setup

Let
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\Omega=\nabla\times W,\qquad
\lambda=\lambda_{\max}(S).
\]
Write the space-time average over one similarity period as an overbar, and set
\[
A=\overline{\|\nabla\Omega\|_2^2},\qquad
B=\overline{\|\Omega\|_2^2}.
\]
Assume \(A,B>0\), all displayed integrals are finite, and
\[
\overline{\int \Omega\cdot S\Omega}
=\nu A+\tfrac14 B.
\]
The Rayleigh bound \(\Omega\cdot S\Omega\leq\lambda|\Omega|^2\) implies, for every real \(c\),
\[
\overline{\int (\lambda-c)_+|\Omega|^2}
\geq \nu A+(\tfrac14-c)B. \tag{1}
\]

## 2. Integrate the threshold family

Assume the principal strain is essentially bounded above by \(M>1/4\). Integrate (1) over \(c\in[1/4,M]\). Tonelli's theorem applies to the nonnegative left integrand, and for every \(\lambda\leq M\),
\[
\int_{1/4}^{M}(\lambda-c)_+\,dc
=\tfrac12(\lambda-\tfrac14)_+^2.
\]
Consequently,
\[
\boxed{
\tfrac12\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\geq \nu A(M-\tfrac14)-\tfrac12B(M-\tfrac14)^2.
} \tag{2}
\]
Equivalently, with \(\delta=M-1/4\),
\[
\boxed{
\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\geq 2\nu A\delta-B\delta^2.
}
\]

When \(0<\delta<2\nu A/B\), the right side is strictly positive. After division by \(B\), this supplies a quantitative lower bound on the enstrophy-weighted second moment of the strain excess:
\[
\frac{\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}}{B}
\geq 2\nu\frac AB\delta-\delta^2.
\]

## 3. Interpretation and limitations

This strengthens the first-moment/superlevel-mass diagnostic: under a certified global upper bound \(M\), it constrains not only how much enstrophy must occur above the threshold, but also the squared size of the principal-strain excess weighted by enstrophy.

The estimate is only a necessary condition. It does not imply existence, stability, or dynamical accessibility of a profile. The essential-supremum bound must be rigorous; a finite-grid maximum is insufficient without a validated interpolation and tail estimate. All averaging, integrations by parts, and the vorticity identity retain the original profile hypotheses.
