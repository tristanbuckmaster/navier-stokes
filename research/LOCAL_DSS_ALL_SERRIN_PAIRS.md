# Local DSS concentration forces divergence of an entire Serrin ray

**Date:** 2026-12-05  
**Status:** conditional corollary from the interval-wise local L6 bound; exact exponent calculation, not a new profile or blow-up construction.

## 1. Input hypothesis

Assume the hypotheses of `LOCAL_L6_DSS_INTERVAL_LOWER_BOUND.md`. In particular, assume a nonzero profile phase and strong continuity of the DSS orbit in the profile space. Then there are disjoint physical-time bands `J_n` accumulating at `T=1`, a fixed `R>0`, and `c_6>0` such that

\[
\|u(t)\|_{L^6(B_{R\sqrt{1-t}})}\ge c_6(1-t)^{-1/4},\qquad t\in J_n,
\]
for all sufficiently large `n`.

The conclusion below uses only this established conditional lower bound and finite-volume norm monotonicity.

## 2. Every finite Serrin exponent p >= 6

Let `6 <= p < infinity`. On a finite-measure set `B`, Holder's inequality gives

\[
\|f\|_{L^6(B)}\le |B|^{1/6-1/p}\|f\|_{L^p(B)},
\]
so

\[
\|u(t)\|_{L^p(B_{R\sqrt{\tau}})}
\ge |B_R|^{1/p-1/6}\tau^{\frac32(1/p-1/6)}
 c_6\tau^{-1/4}
 =c_p\tau^{-\frac12+\frac{3}{2p}},
\]
where `tau=1-t` and `c_p=c_6 |B_R|^(1/p-1/6)` is positive and independent of `t`.

For the Serrin-critical time exponent

\[
q=\frac{2p}{p-3},\qquad \frac2q+\frac3p=1,
\]
we have

\[
q\left(-\frac12+\frac{3}{2p}\right)=-1.
\]
Therefore on every sufficiently late band,

\[
\int_{J_n}\|u(t)\|_{L^p(\mathbb R^3)}^q\,dt
\ge c_p^q\int_{J_n}(1-t)^{-1}\,dt
=2\delta c_p^q>0.
\]
Summing over the disjoint bands yields

\[
\boxed{u\notin L^q((t_0,1);L^p(\mathbb R^3))
\quad\text{for every }6\le p<\infty,
\quad q=\frac{2p}{p-3}.}
\]

This extends the already-recorded `(p,q)=(6,4)` consequence to the full finite Serrin ray `p >= 6`. It is not a new regularity criterion; it is a family of necessary norm divergences for the same conditional DSS concentration scenario.

## 3. Endpoint p=infinity

The finite-volume estimate also gives

\[
\|u(t)\|_{L^\infty}\ge c_\infty(1-t)^{-1/2},
\]
so `integral ||u||_infinity^2 dt` diverges on the same bands. This is a scaling-critical endpoint quantity, but this note does not invoke an endpoint Serrin continuation theorem.

## 4. Why the range p >= 6 is the range obtained here

For `p >= 6`, the L6-to-Lp finite-volume inequality provides a lower bound with the correct direction. For `3 < p < 6`, the same inequality gives an upper bound on the Lp norm from L6, not the lower bound needed here. No conclusion for that part of the Serrin curve follows from this argument alone.

## 5. Logical dependencies and limitations

The result remains conditional on the profile/orbit hypotheses and the interval-wise transfer estimate. It does not supply the missing numerical certificate, establish strong orbit continuity from the profile equation, or prove nonlinear stability. It also does not construct a solution of the unforced Navier–Stokes equations.

**Classification:** exact Holder/scaling corollary of a conditional local DSS concentration lemma; not an independent blow-up theorem.
