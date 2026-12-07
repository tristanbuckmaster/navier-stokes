# Exact operator norm for the twisted DSS Fourier tail

Date: 2026-12-07  
Task: NS-87  
Evidence: R1 exact Hilbert-space operator norm and asymptotic constant; finite-mode floating-point regression.

## Theorem

Use the notation of NS-85/86. Let \(0<\theta\leq\pi\), \(s\geq0\), and \(N\geq1\). On the transverse co-rotating Fourier coefficients define
\[
\|F\|_{\dot H^s_\perp}^2
=\sum_{n\ne0}|n|^{2s}\|P_\perp\widehat F_n\|^2.
\]
Let \(T_NF=\sum_{|n|>N}M_nP_\perp\widehat F_n\). The exact operator norm from this homogeneous Hilbert space to the tail's summed mode norm is
\[
\boxed{\quad
\|T_N\|^2
=8\sin^2(\theta/2)
\sum_{n=N+1}^{\infty}
\frac{n^{-2s}}{(2\pi n-\theta)^2}.
\quad} \tag{1}
\]
Here the target norm is \(\sum_{|n|>N}\|M_nP_\perp\widehat F_n\|\).

## Proof

For each nonzero integer \(n\), the two circular polarizations diagonalize \(M_n\). The largest singular value on the transverse plane is
\[
\sigma_n=\frac{2\sin(\theta/2)}{2\pi|n|-\theta}.
\]
For a coefficient sequence, the triangle inequality and Cauchy--Schwarz give
\[
\sum_{|n|>N}\|M_nP_\perp\widehat F_n\|
\le
\left(\sum_{|n|>N}\sigma_n^2|n|^{-2s}\right)^{1/2}
\|F\|_{\dot H^s_\perp}.
\]
The constant is sharp: choose, on a finite symmetric block, each coefficient in a maximizing circular singular direction with magnitude proportional to \(\sigma_n|n|^{-2s}\). This gives equality in Cauchy--Schwarz on that block. Increasing the block endpoint monotonically recovers the infinite series. Since both signs of \(n\) contribute equally, substituting \(\sigma_n\) gives (1).

The exact constant is finite for every \(s\geq0\). It is a Hurwitz-zeta-type series and is strictly smaller than the elementary NS-86 integral-comparison constant.

## Sharp large-N asymptotic

Since
\[
\frac{1}{(2\pi n-\theta)^2}
=\frac{1}{4\pi^2n^2}\left(1+O_\theta(n^{-1})\right),
\]
and
\[
\sum_{n>N}n^{-2s-2}
=\frac{N^{-2s-1}}{2s+1}\left(1+O_s(N^{-1})\right),
\]
equation (1) yields
\[
\boxed{\quad
\|T_N\|=
\frac{\sqrt2\sin(\theta/2)}{\pi\sqrt{2s+1}}
N^{-s-1/2}\left(1+O_{s,\theta}(N^{-1})\right).
\quad} \tag{2}
\]
Thus NS-86's power \(N^{-s-1/2}\) is sharp, and its universal integral-comparison prefactor is conservative by an asymptotic factor of two. Formula (1) supplies the exact finite-N coefficient for a certificate budget.

## Consequence and proof boundary

For a candidate twisted DSS source with a phase-uniform \(\dot H^s\) bound, (1) gives the best possible operator-norm truncation error for its laboratory-frame transverse mean. This can reduce the number of retained Fourier modes in a validated finite-dimensional calculation.

This does **not** supply the missing phase-uniform Sobolev bound for the actual nonlinear-plus-pressure source. It does not construct a DSS profile, close the momentum identity, produce smooth finite-energy initial data, or prove unforced blow-up. The PDE source-regularity node remains open.

Validation: check_ns87_exact_twisted_dss_tail_operator_norm.py compares the exact singular-value formula with finite-block extremizers and checks the asymptotic coefficient numerically. It is not interval arithmetic or a PDE computation.
