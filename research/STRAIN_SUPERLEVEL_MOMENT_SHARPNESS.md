# Sharp first-moment bound for strain-superlevel enstrophy mass

**Date:** 2026-12-05
**Status:** exact, sharp consequence of the averaged vorticity-enstrophy identity; corrects the interpretation of higher-moment mass bounds.
**Scope:** a necessary condition for a smooth, decaying, similarity-periodic profile. This is not a profile construction or a Navier–Stokes blow-up theorem.

## 1. Setup

Assume the averaged profile identity
\[
\overline{\int \Omega\cdot S\Omega}=\nu A+\tfrac14 B,
\qquad A=\overline{\|\nabla\Omega\|_2^2}>0,
\quad B=\overline{\|\Omega\|_2^2}>0,
\]
and a rigorous global cap \(\lambda_{\max}(S)\le M\), with \(M>1/4\). Set
\[
\delta=M-\tfrac14,\qquad a=\nu A/B.
\]
Rayleigh's inequality gives
\[
\overline{\int (\lambda_{\max}(S)-\tfrac14)_+|\Omega|^2}\ge \nu A.
\]
Under the normalized enstrophy-weighted space-time probability measure
\[
d\mu=\frac{|\Omega|^2\,dy\,ds}{PB},
\]
define \(Y=(\lambda_{\max}(S)-\tfrac14)_+/\delta\). Then
\[
0\le Y\le1,\qquad \mathbb E_\mu Y\ge r:=a/\delta.
\]
Consequently \(r\le1\); if a certified cap gives \(a>\delta\), the proposed profile hypotheses are incompatible.

## 2. Sharp tail-mass estimate from the first moment

For \(0<\eta\le1\), let \(P_\eta=\mu\{Y>1-\eta\}\). Pointwise,
\[
Y\le (1-\eta)+\eta\,\mathbf 1_{\{Y>1-\eta\}}.
\]
Taking expectations and using \(\mathbb E Y\ge r\) gives
\[
\boxed{\quad
P_\eta\ge
\max\left\{0,\frac{r-(1-\eta)}{\eta}\right\}.
\quad}
\tag{1}
\]
Equivalently, in the unnormalized variables,
\[
\mu\{\lambda_{\max}(S)>\tfrac14+\delta(1-\eta)\}
\ge
\max\left\{0,\frac{a-\delta(1-\eta)}{\delta\eta}\right\}.
\]

This is sharp given only \(0\le Y\le1\) and \(\mathbb E Y\ge r\). If \(r>1-\eta\), equality is attained by the two-point law with mass \(P_\eta=(r-(1-\eta))/\eta\) at \(Y=1\), and the remaining mass at \(Y=1-\eta\). If \(r\le1-\eta\), the constant law \(Y=r\) has zero superlevel mass. These are measure-theoretic extremizers, not claimed Navier–Stokes profiles.

## 3. Why the higher-moment route is weaker for this question

The integrated threshold identity gives, for integer \(q\ge2\),
\[
\mathbb E Y^q\ge qr-(q-1).
\]
But Jensen also gives
\[
\mathbb E Y^q\ge(\mathbb E Y)^q\ge r^q.
\]
For \(0\le r\le1\), convexity of \(x\mapsto x^q\) gives
\[
r^q\ge 1+q(r-1)=qr-(q-1).
\]
Thus the integrated hierarchy is weaker than the first-moment-plus-Jensen information.

For \(b=1-\eta<r<1\), using the Jensen lower moment and the same two-level event split gives
\[
P_\eta\ge\frac{r^q-b^q}{1-b^q}.
\]
Convexity implies the secant-slope inequality
\[
\frac{r^q-b^q}{r-b}\le\frac{1-b^q}{1-b},
\]
so
\[
\frac{r^q-b^q}{1-b^q}\le\frac{r-b}{1-b}.
\]
The first-moment bound (1) therefore dominates every such q-moment mass bound; for \(q>1\) it is strictly stronger when \(b<r<1\).

Example: \(r=9/10\), \(\eta=1/2\). The sharp first-moment bound is \(4/5\). The q=2 Jensen bound is \(56/75\), while the integrated q=2 bound is \(11/15\). The q=3 Jensen bound is \(604/875\), while the integrated q=3 bound is \(23/35\). All are weaker than \(4/5\).

## 4. Research consequence

A candidate profile audit should compare a validated lower bound for \(a=\nu A/B\), a validated global cap \(M\), and a validated upper bound on the enstrophy-weighted superlevel mass. If the measured/certified mass is below (1), the candidate is excluded from the stated profile class.

The bound concerns enstrophy-weighted space-time mass, not ordinary volume. A finite-grid maximum or sampled superlevel fraction is not a global certificate without validated interpolation and tail bounds. The averaged identity, decay, pressure normalization and integrations by parts remain independent proof obligations.

This note corrects any claim that the integrated q-moment estimate alone gives a sharper superlevel-mass lower bound than the first moment. Higher moments remain useful if independent upper bounds on those moments are available, but the lower hierarchy alone does not improve (1).

## 5. Reproducibility

Run the exact-rational companion with:
python3 research/check_strain_superlevel_moment_sharpness.py

The companion uses exact rational arithmetic. It verifies the moment comparisons, the first-moment extremizer, and the numerical examples. It does not validate the PDE profile hypotheses.
