# Sobolev-improved Fourier tail for rotation-twisted DSS laboratory averages

Date: 2026-12-07
Task: NS-86
Evidence: R1 exact conditional Sobolev estimate; finite-mode floating-point regression.

## Theorem

Use the notation and hypotheses of NS-85. Let s>=0 and suppose the transverse co-rotating coefficient belongs to periodic H^s, with homogeneous Fourier seminorm
\[
\|\widetilde F_\perp\|_{\dot H^s_{\rm per}}^2
=\sum_{n\ne0}|n|^{2s}\|P_\perp\widehat F_n\|^2<\infty.
\]
For every integer N>=1,
\[
\sum_{|n|>N}\|M_nP_\perp\widehat F_n\|
\le {2\sin(\theta/2)\over\pi}
\left({2\over 1+2s}\right)^{1/2}
N^{-s-1/2}\|\widetilde F_\perp\|_{\dot H^s_{\rm per}}.
\tag{1}
\]
The axis contribution remains exactly P_parallel Fhat_0 and is not part of this transverse tail.

## Proof

For n!=0, NS-85 gives ||M_n P_perp|| <= 2 sin(theta/2)/(pi |n|). Therefore
\[
\begin{aligned}
\sum_{|n|>N}\|M_nP_\perp\widehat F_n\|
&\le {2\sin(\theta/2)\over\pi}
\sum_{|n|>N}|n|^{-1}\|P_\perp\widehat F_n\|\\
&\le {2\sin(\theta/2)\over\pi}
\left(\sum_{|n|>N}|n|^{-2-2s}\right)^{1/2}
\left(\sum_{|n|>N}|n|^{2s}\|P_\perp\widehat F_n\|^2\right)^{1/2}.
\end{aligned}
\]
Since x^(-2-2s) is decreasing and integrable for s>=0,
\[
\sum_{|n|>N}|n|^{-2-2s}
=2\sum_{n=N+1}^\infty n^{-2-2s}
\le 2\int_N^\infty x^{-2-2s}dx
={2\over1+2s}N^{-1-2s}.
\]
Combining gives (1). At s=0 this recovers the NS-85 L2 tail bound. Every additional half-derivative in the co-rotating variable improves the truncation rate by one half-power of N.

## Sharpness of the power

The exponent s+1/2 is the operator-norm rate for the map from the homogeneous H^s Fourier seminorm to the l1 norm of the multiplier tail. Indeed, for each N choose a finite block N<n<=2N and coefficients proportional to n^(-2s-1) in one circular polarization. The ratio of the output tail to the H^s seminorm is bounded below by a positive constant (depending on s and theta) times N^(-s-1/2), since |m_n^+| is comparable to n^-1 on that block. Thus no uniformly faster power of N follows from only this H^s hypothesis.

## Navier–Stokes implication and limits

If the actual degree-one nonlinear-plus-pressure source coefficient has a phase-uniform H^s bound, then its omitted laboratory-frame Fourier tail is uniformly O(N^(-s-1/2)). This supplies a quantitative finite-mode closure route for the NS-85 identity. It does not prove that the candidate DSS profile or its nonlinear/pressure source has the required H^s bound. Establishing that same-profile bound, uniformly in phase and with the canonical pressure included, remains the next PDE obligation.

This theorem is conditional Fourier analysis only: it does not construct a DSS profile, solve the Navier–Stokes equations, or prove blow-up.

Validation: `check_ns86_twisted_dss_sobolev_tail_20261207.py` checks finite sums and the predicted rate numerically. It is not interval arithmetic.
