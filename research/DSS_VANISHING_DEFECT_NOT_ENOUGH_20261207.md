# Vanishing recurrence defects do not suffice for DSS Cesaro rigidity

Date: 2026-12-07  
Status: exact counterexample with rational finite-window verification.

## Statement

Consider the fixed-subspace component of the recurrence
\[
b_{k+1}=Qb_k+e_k,
\]
where Q is orthogonal and P is the orthogonal projection onto Fix(Q). Summability of \(\sum_k\|e_k\|\) is a sufficient hypothesis for the finite-dimensional Cesaro limit established in the companion note. It cannot simply be weakened to \(e_k\to0\).

## Counterexample

Take any unit vector \(v\in\operatorname{Fix}(Q)\), set \(b_0=0\), and choose
\[
e_k=\frac{1}{k+1}v.
\]
Then \(e_k\to0\), but the recurrence gives
\[
b_k=H_kv,\qquad H_k=\sum_{j=1}^k\frac1j.
\]
Consequently
\[
\frac1N\sum_{k=0}^{N-1}b_k
=\left(H_{N-1}-\frac{N-1}{N}\right)v,
\]
which diverges in norm like \((\log N)v\). Thus pointwise decay of per-period recurrence defects does not control accumulated drift in the invariant Floquet mode.

## Proof of the exact mean

Exchange the finite sums:
\[
\frac1N\sum_{k=0}^{N-1}H_k
=\frac1N\sum_{j=1}^{N-1}\frac{N-j}{j}
=H_{N-1}-\frac{N-1}{N}.
\]
Since \(H_{N-1}\to\infty\), the mean diverges.

The companion summable-defect theorem is therefore materially stronger than an assumption that the numerical recurrence residual merely tends to zero. A candidate profile audit must control the accumulated invariant-axis defect, not just the residual measured period by period.

## Quantitative proof obligation

For a general orthogonal Q, the invariant contribution to the Cesaro mean is exactly
\[
Pb_0+\frac1N\sum_{j=0}^{N-2}(N-1-j)Pe_j.
\]
A sufficient condition for convergence to \(Pb_0\) is that this weighted invariant-defect sum tends to zero. Absolute summability of \(Pe_j\) is one convenient sufficient condition, but not necessary. Any weaker replacement must directly control this weighted sum (or an equivalent primitive bound).

On \(\operatorname{Fix}(Q)^\perp\), if
\(\delta_Q=\sigma_{\min}((I-Q)|_{\operatorname{Fix}(Q)^\perp})>0\), the complementary contribution is bounded by
\[
\frac{2}{N\delta_Q}\sum_{j=0}^{N-2}\|(I-P)e_j\|.
\]
This identifies two distinct gates: weighted accumulation along the invariant subspace, and finite-window Floquet resolvent control on its orthogonal complement.

## Navier–Stokes relevance and scope

For a DSS profile with orthogonal twist, this rules out an invalid inference from small per-period coefficient residuals to long-period cancellation. The axial mode can accumulate a logarithmic drift even when every individual defect tends to zero. The candidate profile's actual defect sequence must be bounded in a norm that controls the weighted invariant sum.

This is a finite-dimensional obstruction lemma. It constructs no profile and proves no Navier–Stokes blow-up.
