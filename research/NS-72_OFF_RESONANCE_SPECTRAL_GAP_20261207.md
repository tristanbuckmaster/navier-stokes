# NS-72 — Sharp off-resonance spectral gap after parity-compatible cancellation

**Date:** 2026-12-07 UTC  
**Classification:** exact angular Poisson resolvent estimate; conditional on vanishing of the resonant projection; not a Navier–Stokes profile or blow-up result.

## Setup

For integer \(n\ge2\), let
\[
\mathcal L_n=-\Delta_{\mathbb S^2}-n(n-1),
\qquad
\mu_{n,L}=L(L+1)-n(n-1).
\]
Consider the parity sector opposite to \((-1)^n\), namely \(L\equiv n-1\pmod2\), which is the only sector that can contain the radial resonance \(L=n-1\). Assume the degree-\(n-1\) component of the source vanishes, and restrict the inverse to its orthogonal complement.

## Theorem: exact gap

For \(n=2\), the smallest nonzero absolute eigenvalue in this sector is
\[
g_2=|\mu_{2,3}|=10.
\]
For every \(n\ge3\), it is
\[
g_n=\min_{L\equiv n-1\ (2),\ L\ne n-1}|\mu_{n,L}|=4n-6,
\]
attained at \(L=n-3\). The upper nearest mode \(L=n+1\) has eigenvalue \(4n+2\).

Therefore, for every spectral Sobolev index \(s\ge0\),
\[
\|\mathcal L_n^{-1}\|_{H^s\to H^s}
\le g_n^{-1},
\]
and this constant is sharp.

## Proof

The eigenvalue \(L(L+1)-n(n-1)\) is strictly increasing in \(L\). On the lower side of the excluded root, the nearest admissible degree is \(n-3\) when \(n\ge3\), giving
\[
n(n-1)-(n-3)(n-2)=4n-6.
\]
On the upper side the nearest admissible degree is \(n+1\), giving
\[
(n+1)(n+2)-n(n-1)=4n+2.
\]
The lower value is smaller. When \(n=2\), no nonnegative lower-side degree of the required odd parity lies below the root; the first remaining degree is \(L=3\), giving 10. The spectral Sobolev weights cancel in the same-space operator norm, so the reciprocal gap is exact and attained by the nearest surviving eigenspace.

## Consequence

If a geometric identity, rather than the NS-67 parity hypothesis, kills the resonant degree in the resonance-compatible parity sector, the remaining pressure inversion has a stronger gap than the generic same-parity estimate. This can improve constants in a pressure-tail estimate, but only after the resonant coefficient is independently shown to vanish.

## Scope

The estimate does not make the resonant coefficient vanish, establish a profile expansion, solve the momentum equation, control the pressure harmonic part, or prove blow-up. It is an angular resolvent lemma conditional on the missing resonant projection.

## Exact regression

Run `python3 -B research/test_ns72_off_resonance_gap.py`.

