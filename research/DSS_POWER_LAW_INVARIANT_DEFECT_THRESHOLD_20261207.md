# Power-law threshold for accumulated DSS invariant-mode defects

Date: 2026-12-07  
Status: exact asymptotic classification for a finite-dimensional recurrence.

Let Q be orthogonal, P the projection onto Fix(Q), and consider
\[
b_{k+1}=Qb_k+e_k,\qquad e_k=(k+1)^{-p}v,
\]
where \(v\in\operatorname{Fix}(Q)\) is a fixed unit vector and \(p>0\). The invariant contribution to the N-term Cesaro mean, apart from \(Pb_0\), is
\[
D_N(p)=\sum_{n=1}^{N-1}\left(1-\frac nN\right)n^{-p}v.
\]

## Classification

1. If \(p>1\), dominated convergence gives
\[
D_N(p)\longrightarrow \left(\sum_{n=1}^{\infty}n^{-p}\right)v=\zeta(p)v.
\]
The limiting mean exists but is shifted from \(Pb_0\) by the total invariant defect.

2. If \(p=1\), the exact identity is
\[
D_N(1)=\left(H_{N-1}-\frac{N-1}{N}\right)v,
\]
which diverges logarithmically.

3. If \(0<p<1\), rewrite the sum as a Riemann sum:
\[
N^{p-1}D_N(p)
=\frac1N\sum_{n=1}^{N-1}
\left(1-\frac nN\right)\left(\frac nN\right)^{-p}v.
\]
The integrand is integrable on (0,1), and
\[
N^{p-1}D_N(p)\longrightarrow
\left(\int_0^1(1-x)x^{-p}\,dx\right)v
=\frac{v}{(1-p)(2-p)}.
\]
Thus the drift diverges at rate \(N^{1-p}/((1-p)(2-p))\).

## Consequence

For this aligned power-law family, the threshold \(p>1\) is sharp for finite limiting invariant-mode drift. Merely knowing that the defect decays to zero, or even that it decays at a power rate with exponent at most one, is insufficient. When \(p>1\), the residual does not disappear from the mean: its accumulated sum survives as a finite axial offset.

For a DSS profile, the audit must therefore estimate the weighted invariant defect itself. A finite-window small residual, a pointwise-in-period decay claim, or transverse Floquet cancellation cannot replace this estimate.

## Scope

This is a recurrence-level asymptotic result. It does not show that a Navier–Stokes DSS profile has such a defect sequence, construct a profile, or prove blow-up.
