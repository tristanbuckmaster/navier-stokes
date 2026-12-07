# Hilbert-space Cesàro limit under conditionally convergent co-rotating defects

Date: 2026-12-07  
Task: NS-90 (master-chat continuation of the DSS recurrence audit).  
Evidence: R1 analytic Hilbert-space theorem with exact-rational finite-dimensional regression.

## 1. Setup

Let \(\mathcal H\) be a real or complex Hilbert space, let \(U:\mathcal H\to\mathcal H\) be unitary, and consider
\[
b_{k+1}=Ub_k+e_k,\qquad k\geq0.
\]
Let \(P\) be the orthogonal projection onto \(\operatorname{Fix}(U)=\ker(I-U)\). Define the defects in the co-rotating frame by
\[
d_k=U^{-(k+1)}e_k.
\]

Assume the vector series
\[
\sum_{k=0}^{\infty}d_k
\]
converges in Hilbert norm to \(d_\infty\). **Absolute convergence is not required.** Set
\[
c_\infty=b_0+d_\infty,\qquad
r_k=\sum_{j=k}^{\infty}d_j.
\]
Thus \(r_k\to0\) in norm.

## 2. Hilbert-space Cesàro theorem

Under these assumptions,
\[
\boxed{
\lim_{N\to\infty}\frac1N\sum_{k=0}^{N-1}b_k
=P c_\infty
=P b_0+\sum_{j=0}^{\infty}P e_j.
}
\tag{1}
\]
The projected series on the right converges because \(P U^{-(j+1)}=P\).

### Proof

Use the co-rotating state \(c_k=U^{-k}b_k\). The recurrence gives
\[
c_{k+1}=c_k+U^{-(k+1)}e_k=c_k+d_k.
\]
Hence \(c_k=b_0+\sum_{j<k}d_j=c_\infty-r_k\), and therefore
\[
b_k=U^k c_\infty-U^k r_k.
\]
Averaging,
\[
M_N=C_N(U)c_\infty-\frac1N\sum_{k=0}^{N-1}U^k r_k,
\qquad C_N(U)=\frac1N\sum_{k=0}^{N-1}U^k.
\]
The von Neumann mean ergodic theorem gives \(C_N(U)x\to Px\) for every \(x\in\mathcal H\). Also, unitarity gives
\[
\left\|\frac1N\sum_{k<N}U^k r_k\right\|
\leq\frac1N\sum_{k<N}\|r_k\|\longrightarrow0
\]
by Cesàro convergence of the null sequence \(\|r_k\|\). This proves the first equality. Since \(P U^{-m}=P\) for every integer \(m\), applying \(P\) to \(c_\infty=b_0+\sum d_j\) proves the second.

## 3. Finite-window tail certificate

The same decomposition gives, for every \(N\geq1\),
\[
\boxed{
\|M_N-Pc_\infty\|
\leq
\|(C_N(U)-P)c_\infty\|
+\frac1N\sum_{k=0}^{N-1}\|r_k\|.
}
\tag{2}
\]
This separates the unitary mean-ergodic error from the average co-rotating tail. It is valid in infinite-dimensional Hilbert space and does not require a spectral gap.

If \(\mathcal H\) is finite-dimensional and
\[
\delta_U=\inf_{\substack{x\perp\operatorname{Fix}(U)\\\|x\|=1}}\|(I-U)x\|>0
\]
(the complementary subspace is nonzero), then the geometric-series identity gives
\[
\|(C_N(U)-P)c_\infty\|
\leq\frac{2}{N\delta_U}\|(I-P)c_\infty\|.
\]
If the fixed complement is zero, this term is zero. A certificate for (2) must bound the infinite co-rotating tails \(r_k\); a finite list of small residuals alone does not prove their convergence.

## 4. Relation to the absolute-summability result

If \(\sum_k\|e_k\|<\infty\), then \(\sum_k\|d_k\|<\infty\) by unitarity, so the present theorem recovers the finite-dimensional summable-defect theorem in PR #1520. The new hypothesis is strictly weaker: it permits conditional cancellation of the transformed defects.

## 5. Strictness example

Let \(Q\) be the rational quarter-turn on the first two coordinates of \(\mathbb R^3\), fixing \(v=e_3\). Take
\[
e_k=\frac{(-1)^k}{k+1}v.
\]
Then \(d_k=Q^{-(k+1)}e_k=(-1)^k v/(k+1)\), so the co-rotating series converges to \((\log2)v\) by the alternating-series test, while
\[
\sum_k\|e_k\|=\sum_{n=1}^{\infty}\frac1n=\infty.
\]
The Cesàro limit is \(P b_0+(\log2)v\): a finite, nonzero axial offset survives despite non-absolute summability.

For a transverse vector \(w=e_1\), instead take
\[
e_k=\frac{(-1)^k}{k+1}Q^{k+1}w.
\]
Then \(d_k=(-1)^k w/(k+1)\) again converges conditionally, but \(Pw=0\), so the limiting fixed component is just \(Pb_0\). This exhibits phase cancellation in a nontrivial rotation.

These examples complement PRs #1532 and #1533: positive aligned \(1/(k+1)^p\) defects have the previously established \(p>1\) threshold, whereas sign/phase cancellation can yield a convergent co-rotating series even when the absolute defect sum diverges.

## 6. Navier–Stokes relevance and limits

For a DSS profile with a fixed unitary twist on a coefficient Hilbert space, (1) supplies a sufficient condition for existence of the repeated-period Cesàro coefficient: prove norm convergence of the co-rotating residual series. Estimate (2) identifies the corresponding finite-window certificate target. In an infinite-dimensional profile space, the mean-ergodic term may have no uniform rate without additional spectral information.

The decisive PDE obligation remains open: derive the actual nonlinear, transport and pressure coefficient defects from a candidate Navier–Stokes profile and prove convergence of their co-rotating series (or a suitable tail bound). This result constructs no DSS profile, no Navier–Stokes solution and no finite-time blow-up.
