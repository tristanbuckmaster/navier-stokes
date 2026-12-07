# Quantitative Cesaro decay for rotating DSS momentum modes

**Date:** 2026-12-07
**Status:** exact finite-dimensional lemma; conditional application to a rotating-DSS profile.
**Parent:** `DSS_ROTATING_CESARO_INVARIANT_MOMENTUM_IDENTITY_20261207_GPT62.md`.

## 1. Exact operator decomposition

Let (Q\in SO(3)) be a fixed rotation through angle \(\theta\in[0,\pi]\), and let
\[
C_N(Q)=\frac1N\sum_{k=0}^{N-1}Q^k.
\]
Let \(\Pi\) be orthogonal projection onto the rotation axis (for \(Q=I\), \(\Pi=I\)). On the orthogonal plane, identify the rotation with multiplication by \(e^{i\theta}\). The geometric-series identity gives
\[
C_N(Q)-\Pi
=\frac{1-e^{iN\theta}}{N(1-e^{i\theta})}
\quad\text{on }\operatorname{Fix}(Q)^\perp.
\]
Consequently, for \(0<\theta\leq\pi\),
\[
\boxed{\|C_N(Q)-\Pi\|_{\mathrm{op}}
=\frac{|\sin(N\theta/2)|}{N|\sin(\theta/2)|}
\leq \min\!\left\{1,\frac{1}{N|\sin(\theta/2)|}\right\}.}
\tag{1}
\]
The equality is the exact transverse operator norm, not merely an upper estimate. On the invariant axis, \(C_N(Q)=I\) exactly.

For \(Q=I\), the left side is zero. If \(Q\) has finite order \(m\), then \(C_{jm}(Q)=\Pi\) exactly for every positive integer \(j\).

## 2. Consequence for rotating-DSS period averages

Suppose a locally integrable vector coefficient obeys
\[
h(s+P,r)=Qh(s,r)
\]
at each fixed radius, and its one-period mean exists:
\[
\bar h(r)=P^{-1}\int_0^P h(s,r)\,ds.
\]
Then
\[
\frac1{NP}\int_0^{NP}h(s,r)\,ds=C_N(Q)\bar h(r),
\]
so the transverse part of the long-window mean has the explicit bound
\[
\left\|(I-\Pi)\frac1{NP}\int_0^{NP}h(s,r)\,ds\right\|
\leq
\frac{\|(I-\Pi)\bar h(r)\|}
{N|\sin(\theta/2)|}.
\tag{2}
\]
This quantifies the convergence used in the rotating-DSS invariant momentum identity.

The estimate is poorly conditioned for small nonzero rotation angle: to make the transverse mean at most \(\varepsilon\), it suffices that
\[
N\geq \frac{\|(I-\Pi)\bar h(r)\|}
{\varepsilon |\sin(\theta/2)|}.
\]
Thus an apparent finite-window transverse residual is not evidence against the exact Cesaro limit unless the window length is compared with the rotation angle.

## 3. What this does and does not establish

- It sharpens the finite-dimensional averaging step and supplies a quantitative convergence rate.
- It does not estimate the one-period Floquet boundary defect \((Q-I)h(0,r)\).
- It does not imply decay of the transverse coefficient at a fixed phase.
- It does not justify exchanging radial derivatives and the infinite-window limit without distributional convergence or uniform-integrability hypotheses.
- It does not construct a DSS profile, verify any certificate, or imply Navier–Stokes blow-up.

For the full-ball momentum trace, the transverse phasewise defect must still be bounded in the required radial norm. Replacing that task with (2) would be an invalid inference.

## 4. Numerical sanity checks

A lightweight regression should compare the closed-form multiplier with direct matrix summation for several angles, including a small angle and a finite-order rotation. It should also verify that the axial component is unchanged and that the exact finite-order average equals \(\Pi\) at multiples of the order.

## 5. Next falsifiable application

For an actual candidate profile:

1. Extract the exact rotation angle and axis from its recurrence data.
2. Project the measured degree-one coefficient onto axial and transverse parts.
3. Compare the observed windowed transverse mean with (1).
4. Independently compute the one-period boundary defect and its radial scaling.
5. Do not infer full-ball momentum cancellation from transverse Cesaro decay alone.
