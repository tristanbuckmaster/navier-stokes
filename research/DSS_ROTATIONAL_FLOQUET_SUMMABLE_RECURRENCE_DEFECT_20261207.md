# Summable recurrence defects and the rotational DSS Floquet limit

**Date:** 2026-12-07  
**Status:** exact perturbative sequence lemma; application requires a proved summable recurrence defect.  
**Parent:** `DSS_ROTATIONAL_FLOQUET_CO_ROTATING_MOMENTUM_DEFECT_20261207.md`.

## 1. Approximate rotational recurrence

Let (Q\in O(3)) be fixed and let (c_n\in\mathbb R^3) be a degree-one coefficient sampled once per similarity period. Replace exact recurrence by
\[
c_{n+1}=Qc_n+e_n,
\]
where (e_n) is the one-period recurrence defect. Define the co-rotating sequence
\[
d_n:=Q^{-n}c_n.
\]
Orthogonality gives the exact telescoping identity
\[
d_{n+1}-d_n=Q^{-(n+1)}e_n.
\]
In particular,
\[
|d_{n+1}-d_n|=|e_n|.
\]

## 2. Summable-defect theorem

If
\[
\sum_{n=0}^{\infty}|e_n|<\infty,
\]
then (d_n) converges to a vector (d_\infty\), with the quantitative tail bound
\[
|d_\infty-d_n|\leq\sum_{k=n}^{\infty}|e_k|.
\]
Consequently,
\[
c_n=Q^n d_\infty+o(1),\qquad
|c_n|\longrightarrow|d_\infty|.
\]
The laboratory Cesàro mean obeys
\[
\frac1N\sum_{n=0}^{N-1}c_n
\longrightarrow P_Qd_\infty,
\]
where (P_Q) is the orthogonal projection onto (mathrm{Fix}(Q)). To prove this, write (c_n=Q^nd_\infty+Q^n(d_n-d_\infty)). The Cesàro mean of the first term converges by the finite-dimensional orthogonal decomposition; the norm of the average of the second term is bounded by (N^{-1}\sum_{n<N}|d_n-d_\infty|\to0).

Thus approximate recurrence with summable error preserves the key obstruction: a vanishing laboratory average forces only the fixed-axis component of (d_\infty) to vanish. It does not force (|c_n|\to0).

## 3. What weaker error control gives

- If (e_n\to0) but is not summable, then (d_{n+1}-d_n\to0), but (d_n) need not converge.
- If only (N^{-1}\sum_{n<N}|e_n|\to0), this alone does not imply convergence of (d_n); long coherent drifts may remain.
- A weighted or block-summable error estimate can be useful, but must be matched to the actual recurrence and desired Cesàro conclusion.

This prevents approximate DSS closure from being inferred merely from a small one-period residual.

## 4. Application checklist

For a candidate profile or numerical certificate, derive (Q), define the sampled degree-one coefficient in a single convention, and bound the period-to-period defect (e_n) in the same vector norm. The bound must be summable over all future periods. A per-period tolerance independent of (n) is not enough.

The result is a conditional stability lemma for the rotational averaging correction. It neither proves the required summability for a Navier–Stokes profile nor constructs a profile or proves blow-up.
