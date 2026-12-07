# Explicit finite-window error for summable DSS recurrence defects

Date: 2026-12-07  
Status: exact deterministic bound for the finite-dimensional orthogonal recurrence.

Let Q be orthogonal, P the orthogonal projection onto Fix(Q), and
\[
b_{k+1}=Qb_k+e_k,\qquad \sum_{j\ge0}\|e_j\|<\infty.
\]
Set \(\delta_Q=\sigma_{\min}((I-Q)|_{\operatorname{Fix}(Q)^\perp})>0\) when the complementary subspace is nontrivial. Define
\[
M_N=\frac1N\sum_{k=0}^{N-1}b_k,\qquad
M_\infty=Pb_0+\sum_{j=0}^{\infty}Pe_j.
\]
Then
\[
\begin{aligned}
\|M_N-M_\infty\|
\le{}&
\frac{2}{N\delta_Q}\|(I-P)b_0\|
+\frac1N\sum_{j=0}^{N-2}(j+1)\|Pe_j\|\\
&+\sum_{j=N-1}^{\infty}\|Pe_j\|
+\frac{2}{N\delta_Q}\sum_{j=0}^{N-2}\|(I-P)e_j\|.
\end{aligned}
\tag{1}
\]
Terms involving the complementary subspace are omitted if it is zero-dimensional.

## Proof

Iterating the recurrence and averaging yields
\[
M_N=C_N(Q)b_0+
\frac1N\sum_{j=0}^{N-2}\sum_{m=0}^{N-2-j}Q^m e_j,
\qquad C_N(Q)=\frac1N\sum_{m=0}^{N-1}Q^m.
\]
On the fixed subspace, the contribution is exactly
\[
Pb_0+\sum_{j=0}^{N-2}\left(1-\frac{j+1}{N}\right)Pe_j.
\]
Subtracting \(M_\infty\) gives the second and third terms of (1).

On the orthogonal complement, the geometric-series identity and the definition of \(\delta_Q\) give
\[
\left\|\sum_{m=0}^{L-1}Q^m(I-P)\right\|
\le \frac{2}{\delta_Q}.
\]
Applying this first to the initial term and then to each defect contribution gives the first and fourth terms of (1).

All terms on the right tend to zero under absolute summability, recovering the limiting theorem with an explicit finite-window error budget.

## Consequence for certificate design

A claimed finite-period cancellation tolerance should be compared with all four terms in (1). In particular, the invariant-axis tail and the weighted prefix moment are distinct obligations. A small unweighted residual sum alone does not provide a uniform O(1/N) rate unless its first weighted moment is also controlled.

If \(\sum_{j\ge0}(j+1)\|Pe_j\|<\infty\), the invariant-mode prefix term is O(1/N). Exponential defect tails give an O(1/N) total rate. Weaker algebraic tails can converge more slowly, as classified in the companion power-law note.

This is a finite-dimensional recurrence estimate. It constructs no Navier–Stokes profile and proves no blow-up.
