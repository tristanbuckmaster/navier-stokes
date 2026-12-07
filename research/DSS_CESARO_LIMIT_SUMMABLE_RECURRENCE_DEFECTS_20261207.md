# Cesaro limit under summable DSS recurrence defects

Date: 2026-12-07  
Status: exact conditional finite-dimensional lemma; application to a Navier–Stokes profile requires a proved summable recurrence defect in the chosen coefficient norm.

## 1. Setup

Let Q be an orthogonal operator on a finite-dimensional Euclidean space and let
\[
b_{k+1}=Qb_k+e_k,\qquad k\geq0.
\]
Write P for the orthogonal projection onto Fix(Q)=ker(I-Q). Assume
\[
\sum_{k=0}^{\infty}\|e_k\|<\infty.
\]
Then the Cesaro averages satisfy the exact limit
\[
\boxed{\lim_{N\to\infty}\frac1N\sum_{k=0}^{N-1}b_k
=Pb_0+\sum_{j=0}^{\infty}Pe_j.}
\tag{1}
\]

Thus summable recurrence defects do not merely perturb the transverse Floquet average: their total invariant projection changes the limiting mean.

## 2. Proof

Iteration gives
\[
b_k=Q^kb_0+\sum_{j=0}^{k-1}Q^{k-1-j}e_j.
\]
Average from k=0 to N-1 and exchange the finite sums:
\[
\frac1N\sum_{k=0}^{N-1}b_k
=C_N(Q)b_0+
\sum_{j=0}^{N-2}\frac1N\sum_{m=0}^{N-2-j}Q^m e_j,
\]
where \(C_N(Q)=N^{-1}\sum_{m=0}^{N-1}Q^m\).
For each fixed j, the inner term equals
\[
\frac{N-1-j}{N}\,C_{N-1-j}(Q)e_j
\longrightarrow Pe_j
\]
by the orthogonal Cesaro projection theorem. Also
\(\|C_M(Q)\|\leq1\), so the norm of the j-th summand is at most \(\|e_j\|\). Summability permits dominated convergence for the series (extend each summand by zero for j>=N-1). The initial term tends to Pb0. This proves (1).

## 3. Consequences for three-dimensional rotations

For a proper rotation Q with axis e, P is projection onto span(e). Hence
\[
\lim_{N\to\infty}\frac1N\sum_{k<N}b_k
=\left(e\cdot b_0+\sum_{j\geq0}e\cdot e_j\right)e.
\]
The transverse mean vanishes, but the axial mean is not necessarily the initial axial coefficient: the accumulated axial recurrence defect survives.

If Q has no fixed vector, P=0 and the Cesaro mean tends to zero under summable defects. This does not imply b_k tends to zero; it is only a statement about the average.

## 4. Relevance and proof obligations for DSS profiles

For a degree-one coefficient satisfying an exact orthogonal DSS law, e_k=0 and the familiar fixed-subspace projection is recovered. For approximate numerical recurrence, (1) is applicable only after the per-period defects have been defined in one consistent co-rotating frame and their norms have a summable bound.

A finite list of small residuals does not establish summability over infinitely many periods. Nor does a small pointwise PDE residual automatically bound the recurrence defect of a projected profile coefficient. The profile evolution, sampling/solver error, and mode projection must be connected by a proved stability estimate.

The identity supplies a sharp audit target: compute the invariant component of every recurrence defect. A transverse-only cancellation argument that omits the accumulated axial defect is incomplete.

## 5. Scope

This is a finite-dimensional lemma. It constructs no DSS profile, establishes no Navier–Stokes solution, and proves no blow-up. Its value is to make approximate recurrence claims quantitatively falsifiable and to prevent an invalid passage from exact Floquet averaging to noisy finite-window data.
