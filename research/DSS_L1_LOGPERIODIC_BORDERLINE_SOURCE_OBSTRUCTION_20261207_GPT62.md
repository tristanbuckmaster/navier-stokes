# Log-periodic borderline source: phasewise momentum-defect obstruction

**Date:** 2026-12-07
**Status:** exact conditional asymptotic lemma; no candidate DSS profile is shown to satisfy the hypotheses.

## 1. Setup

For the ordinary-periodic degree-one poloidal mode, the full-ball defect identity is

\[
\bar M_R^{(1p)}
=-\frac{4\pi\nu}{3}R^3
\left(\bar f''+\frac4R\bar f'\right)a
+\frac{4\pi}{3}R^3 S(R)a,
\qquad S(R):=\bar n_1(R)+\bar q_1'(R).
\]

Assume differentiated tail bounds
\[
\bar f=O(R^{-1-\delta}),\quad
\bar f'=O(R^{-2-\delta}),\quad
\bar f''=O(R^{-3-\delta}),\qquad \delta>0.
\]
Then the viscous contribution is \(O(R^{-\delta})\), hence
\[
\bar M_R^{(1p)}
=\frac{4\pi}{3}R^3 S(R)a+o(1).
\]

## 2. Log-periodic borderline source

Suppose the combined nonlinear-plus-pressure source has the borderline form
\[
S(R)=R^{-3}\bigl(c(\log R)+o(1)\bigr),
\]
where \(c\) is bounded and continuous. Then
\[
\boxed{\bar M_R^{(1p)}
=\frac{4\pi}{3}c(\log R)a+o(1).}
\]

If \(c\) is periodic and nonzero, the defect cannot converge to zero. More precisely, for any phase \(\phi\), choose
\[
R_k=\exp(\phi+kP),
\]
where \(P\) is a period of \(c\). Along this sequence,
\[
\bar M_{R_k}^{(1p)}
\longrightarrow \frac{4\pi}{3}c(\phi)a.
\]
Two phases with different values of \(c\) therefore give distinct subsequential limits. In particular, a zero Cesàro mean of \(c\) is insufficient: the full-ball defect is phasewise, not merely averaged over logarithmic radius.

For continuous periodic \(c\), the condition \(\bar M_R^{(1p)}\to0\) forces \(c\equiv0\). If \(c\) is only bounded and oscillatory, vanishing requires \(c(\log R)\to0\), which must be proved separately.

## 3. Consequence for candidate profiles

A borderline \(R^{-3}\) estimate is not enough to close the momentum trace gate. The coefficient must be resolved:
- prove it vanishes phasewise;
- prove an exact cancellation with the viscous coefficient at the same asymptotic order; or
- accept a nonzero/oscillatory defect and abandon the proposed trace closure.

This is particularly relevant when the tail has discrete-scale or log-periodic modulation. A scale-averaged cancellation cannot replace the pointwise-in-scale condition.

## 4. Limitations

- The result assumes the source expansion uniformly enough that the stated \(o(1)\) remainder holds along all phase subsequences.
- The canonical pressure contribution is included in \(S\); it cannot be omitted.
- Ordinary periodicity in similarity time is still assumed in the underlying degree-one identity. Rotational/twisted recurrence needs its co-rotating formulation.
- This is a conditional obstruction, not a profile construction or blow-up proof.

## 5. Falsifiable next step

For any candidate tail, compute the coefficient \(c(\phi)\) of the combined convection-plus-canonical-pressure source over a full logarithmic period. Test whether it vanishes identically, not merely whether its phase average vanishes.
