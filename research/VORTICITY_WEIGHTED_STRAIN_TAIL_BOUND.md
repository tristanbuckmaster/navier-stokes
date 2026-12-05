# Vorticity-weighted high-strain tail bound

**Date:** 2026-12-05
**Status:** exact necessary tail-fraction bound conditional on a smooth, decaying, similarity-periodic profile and a certified global upper bound for principal strain; not a profile construction or blow-up theorem.

## 1. Setup

Let
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\Omega=\nabla\times W,\qquad
\lambda=\lambda_{\max}(S).
\]
Let the overbar denote integration over space and averaging over one similarity period. Define
\[
A=\overline{\|\nabla\Omega\|_2^2},\qquad
B=\overline{\|\Omega\|_2^2}>0.
\]
Assume the averaged vorticity identity
\[
\overline{\int\Omega\cdot S\Omega}
=\nu A+\tfrac14B
\]
and a certified global bound \(\lambda\le M\), with \(M>1/4\).

The Rayleigh inequality \(\Omega\cdot S\Omega\le\lambda|\Omega|^2\) implies
\[
\overline{\int(\lambda-\tfrac14)|\Omega|^2}\ge\nu A.
\]
Since \((x)_+\ge x\),
\[
\overline{\int(\lambda-\tfrac14)_+|\Omega|^2}\ge\nu A.
\]

Normalize the vorticity-weighted space-time measure:
\[
d\mu=\frac{|\Omega(s,y)|^2\,dy\,ds}{PB},
\]
where \(P\) is the similarity period. Then \(\mu\) is a probability measure and
\[
X=(\lambda-\tfrac14)_+\in[0,\delta],\qquad
\delta=M-\tfrac14,\qquad
\mathbb E_\mu X\ge a:=\nu A/B.
\]
In particular, consistency requires \(a\le\delta\). If a certified \(M\) gives \(a>\delta\), no profile can satisfy all the stated hypotheses.

## 2. High-strain tail fraction

For any threshold \(0\le\tau<a\), the pointwise bound
\[
X\le\tau+(\delta-\tau)\mathbf 1_{\{X>\tau\}}
\]
holds because \(0\le X\le\delta\). Integrating and using \(\mathbb E_\mu X\ge a\) gives
\[
a\le\mathbb E_\mu X
\le\tau+(\delta-\tau)\mu\{X>\tau\}.
\]
Therefore
\[
\boxed{\quad
\mu\{\lambda>\tfrac14+\tau\}
\ge\frac{a-\tau}{\delta-\tau}
=\frac{\nu A/B-\tau}{M-\tfrac14-\tau},
\quad 0\le\tau<\nu A/B\le M-\tfrac14.
\quad}
\]

This is a quantitative lower bound on the fraction of *vorticity-weighted space-time enstrophy* exposed to principal strain above \(1/4+\tau\). It is not a lower bound on ordinary spatial volume: the vorticity weight may concentrate on a small set.

The bound is sharp as an infimum among scalar random variables with \(0\le X\le\delta\) and mean at least \(a\): two-level distributions with values approaching \(\tau\) and \(\delta\) approach equality. This scalar sharpness does not assert that such a distribution is realized by a Navier–Stokes profile.

## 3. Relation to the moment hierarchy

The positive-part moment estimates imply
\[
\mathbb E_\mu X^q\ge a^q,\qquad q\ge1.
\]
The tail-fraction inequality is complementary: it turns the first-moment constraint plus a certified upper bound into an explicit lower bound on how much vorticity-weighted measure must lie above any subcritical strain threshold.

A numerical profile audit can therefore compare:
- a validated upper bound \(M\) for \(\lambda_{\max}(S)\);
- a validated lower bound for \(a=\nu A/B\);
- validated upper bounds for \(\mu\{X>\tau\}\) at selected \(\tau\).

If the measured/certified tail fraction is below the displayed lower bound, the candidate is excluded from this profile class. A finite-grid estimate is insufficient without rigorous interpolation and tail control.

## 4. Limitations

- The identity, finiteness of \(A,B\), and all integrations must be justified under the profile's actual decay and regularity.
- \(M\) must be a global space-time upper bound, not a sampled maximum.
- This is a necessary condition, not a profile construction, stability theorem, or smooth-data blow-up proof.
- It does not establish the profile-to-initial-data implication.

## 5. Exact-rational companion

Run:
\`python3 research/check_vorticity_weighted_strain_tail.py\`

The companion checks the formula, boundary cases, monotonicity in the threshold, and the inconsistency condition using exact rational arithmetic. It does not construct a profile.
