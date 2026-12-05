# Jensen equivalence audit for the optimized strain-excess hierarchy

**Date:** 2026-12-05
**Status:** exact consequence of the stated profile identity; mathematical simplification, not a blow-up theorem.

## Setup and assumptions

Let a smooth, decaying, similarity-periodic profile satisfy the averaged vorticity-enstrophy identity
\[
\overline{\int \Omega\cdot S\Omega\,dx}=\nu A+\tfrac14 B,
\qquad A=\overline{\|\nabla\Omega\|_2^2}>0,\quad
B=\overline{\|\Omega\|_2^2}>0.
\]
Assume \(\lambda=\lambda_{\max}(S)\le M\) pointwise, with \(\delta=M-1/4>0\). All integrals and averages are assumed finite.

## Normalize the enstrophy-weighted measure

On similarity-time × space, define the probability measure
\[
d\mu=\frac{|\Omega|^2}{B}\,dx\,ds.
\]
The Rayleigh quotient inequality \(\Omega\cdot S\Omega\le\lambda|\Omega|^2\) and the identity imply
\[
\mathbb E_\mu[\lambda]\ge\frac14+\frac{\nu A}{B}.
\]
Since \(X=(\lambda-1/4)_+\ge\lambda-1/4\),
\[
\mathbb E_\mu[X]\ge a:=\frac{\nu A}{B}.
\]
But \(0\le X\le\delta\), so necessarily
\[
\boxed{\delta\ge a=\nu A/B.}
\tag{1}
\]
This cap-admissibility condition follows immediately from the first-moment identity. In particular, a proposed profile cap with \(M-1/4<\nu A/B\) is impossible under these assumptions.

## Every optimized moment bound is Jensen

For each real \(q\ge1\), convexity gives
\[
\frac{H_q}{B}=\mathbb E_\mu[X^q]
\ge (\mathbb E_\mu X)^q
\ge a^q.
\]
Equivalently,
\[
\boxed{H_q\ge\frac{(\nu A)^q}{B^{q-1}}.}
\tag{2}
\]
For integer \(q\ge2\), this is exactly the unconstrained optimum of the previously derived threshold family
\[
F_q(d)=q\nu A d^{q-1}-(q-1)B d^q
\]
at \(d=a=\nu A/B\), since
\[
F_q(a)=\frac{(\nu A)^q}{B^{q-1}}.
\]
The cap constraint is automatically compatible only when (1) holds. Therefore the optimized hierarchy is not a new independent family of PDE restrictions: its best lower bound is the ordinary Jensen consequence of the first-moment identity.

## Equality and sharpness

Equality in Jensen requires \(X\) to be constant \(\mu\)-almost everywhere. Equality in the chain additionally requires the Rayleigh quotient inequality to saturate in the enstrophy-weighted average and no positive contribution lost by replacing \(\lambda-1/4\) with its positive part. These are stringent conditions; the algebraic lower bound need not be attained by an actual Navier–Stokes profile.

## Research consequence

Do not present the optimized q-moment family as independent progress beyond the first-moment strain-excess estimate. Retain it as a convenient corollary and focus on genuinely new information:
1. an upper bound for the same weighted moment from the profile PDE;
2. spatial/frequency localization that is not reducible to a single probability-measure Jensen inequality;
3. geometric information on the distribution of strain directions relative to vorticity;
4. a certified global cap or tail estimate, with all spatial and similarity-time hypotheses verified.

A nonexistence proof requires a contradiction between a rigorously derived lower bound and an independent upper bound for the same quantity. The lower hierarchy alone does not supply that upper bound.

## Scope limitation

This is conditional on the displayed averaged identity, its integration-by-parts justification, and the pointwise eigenvalue cap. It neither constructs nor excludes a profile, and it does not prove finite-time blow-up or global regularity.
