# Higher strain-excess moments forced by the averaged enstrophy identity

**Date:** 2026-12-05
**Status:** exact necessary inequalities conditional on a smooth, decaying, similarity-periodic profile and a certified global upper bound for principal strain.
**Scope:** this is a profile obstruction/diagnostic, not a profile construction or a Navier–Stokes blow-up theorem.

## 1. Setup

Let
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\Omega=\nabla\times W,\qquad
\lambda=\lambda_{\max}(S).
\]
Let the overbar denote averaging over one similarity period together with spatial integration, and define
\[
A=\overline{\|\nabla\Omega\|_2^2},\qquad
B=\overline{\|\Omega\|_2^2}.
\]
Assume \(A,B>0\), all quantities below are finite, the averaged identity holds,
\[
\overline{\int \Omega\cdot S\Omega}
=\nu A+\tfrac14B,
\]
and the global essential upper bound \(\lambda\le M\) holds, where \(M>1/4\). Put \(\delta=M-1/4\).

For every threshold \(c\), the Rayleigh bound and
\((\lambda-c)|\Omega|^2\le(\lambda-c)_+|\Omega|^2\)
give
\[
\overline{\int(\lambda-c)_+|\Omega|^2}
\ge \nu A+(\tfrac14-c)B. \tag{1}
\]

## 2. Moment hierarchy

Fix any real \(q\ge2\). Multiply (1), for \(c\in[1/4,M]\), by the nonnegative weight \((c-1/4)^{q-2}\) and integrate in \(c\). Tonelli's theorem applies to the nonnegative left-hand side. Since \(\lambda\le M\), for each space-time point,
\[
\begin{aligned}
\int_{1/4}^{M}(c-\tfrac14)^{q-2}(\lambda-c)_+\,dc
&=\int_0^{(\lambda-1/4)_+}s^{q-2}((\lambda-\tfrac14)-s)\,ds\\
&=\frac{(\lambda-\tfrac14)_+^q}{q(q-1)}.
\end{aligned}
\]
The right-hand side of the integrated (1) is
\[
\nu A\frac{\delta^{q-1}}{q-1}
-B\frac{\delta^q}{q}.
\]
Therefore
\[
\boxed{
\overline{\int(\lambda-\tfrac14)_+^q|\Omega|^2}
\ge q\nu A\delta^{q-1}-(q-1)B\delta^q.
} \tag{2}
\]
Equivalently,
\[
\frac{\overline{\int(\lambda-\tfrac14)_+^q|\Omega|^2}}{B}
\ge q\nu\frac AB\delta^{q-1}-(q-1)\delta^q.
\]

For \(q=2\), (2) is exactly the second-moment estimate. For \(q=3\),
\[
\overline{\int(\lambda-\tfrac14)_+^3|\Omega|^2}
\ge 3\nu A\delta^2-2B\delta^3.
\]

The lower bound is strictly positive whenever
\[
0<\delta<\frac{q}{q-1}\nu\frac AB.
\]
Thus a certified upper bound \(M\) constrains a whole hierarchy of enstrophy-weighted strain-excess moments, not only the first and second moments.

## 3. Interpretation and limitations

- These are necessary conditions on a profile satisfying the stated hypotheses; they do not construct a profile or prove finite-time blow-up.
- The essential-supremum bound \(M\) must cover all similarity times and all space. A finite-grid maximum is not enough without validated interpolation and tail estimates.
- The averaged vorticity identity, integrations by parts, and finiteness assumptions must be independently justified for the candidate profile.
- A negative right-hand side is a vacuous lower bound, not evidence for or against existence.
- Higher moments emphasize large strain excess but do not independently establish stability, matching to admissible initial data, or dynamical accessibility.

## 4. Reproducibility

Run:
python3 research/check_periodic_profile_strain_excess_moments.py

The companion test uses exact rational arithmetic for the algebraic hierarchy and its positivity threshold. It does not numerically construct a Navier–Stokes profile or validate the analytic hypotheses.
