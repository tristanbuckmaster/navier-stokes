# NS-10-S13 — Frozen-source graph bound for Duhamel commutator persistence

- Date: 2026-12-06
- Parent: NS-10-S12 diffusive-time Duhamel persistence criterion
- Evidence: R1 — abstract evolution-family lemma
- Scope: alternative sufficient bound; no Navier–Stokes trajectory estimate or blow-up theorem

## Motivation

NS-10-S12 controls the evolution defect by a graph-norm bound on the evolved source, \(\|L(s)U(s,\tau)K(\tau)\|\le M\). If the evolution family is quasi-contractive and the frozen source \(K(\tau)\) has a simpler graph bound, the backward variation-of-constants identity gives a second route.

## Theorem

Let \(H\) be a Hilbert space, \(U(t,s)\) an evolution family on \(0\le s\le t\le T\), and \(L(s)\) its generator. Assume:

1. \(U(t,s)\) is strongly continuous and \(\|U(t,s)\|_{H\to H}\le e^{\omega(t-s)}\), for fixed \(\omega\in\mathbb R\).
2. A common invariant generator domain makes the backward identity \(U(t,\tau)x-x=\int_\tau^t U(t,s)L(s)x\,ds\) valid for every frozen vector \(x=K(\tau)\).
3. \(K:[0,T]\to H\) is absolutely continuous, with \(\|K'(\tau)\|_H\le N\) a.e.
4. The frozen-source graph bound holds: \(\sup_{0\le\tau\le s\le T}\|L(s)K(\tau)\|_H\le M_0\).

For \(C(t)=\int_0^t U(t,\tau)K(\tau)\,d\tau\), define
\[
\Phi_\omega(t)=
\begin{cases}
(e^{\omega t}-1-\omega t)/\omega^2,&\omega\ne0,\\
t^2/2,&\omega=0.
\end{cases}
\]
Then
\[
\boxed{\|C(t)-tK(0)\|_H\le M_0\Phi_\omega(t)+Nt^2/2.}
\]
Consequently, if \(M_0\Phi_\omega(t)+Nt^2/2\le t\|K(0)\|_H/2\), then \(\|C(t)\|_H\ge t\|K(0)\|_H/2\).

## Proof

Split
\[
C(t)-tK(0)=\int_0^t[U(t,\tau)K(\tau)-K(\tau)]\,d\tau
+\int_0^t[K(\tau)-K(0)]\,d\tau.
\]
Absolute continuity bounds the second term by \(Nt^2/2\). For each frozen \(K(\tau)\), the backward evolution identity and quasi-contraction give
\[
\|U(t,\tau)K(\tau)-K(\tau)\|
\le M_0\int_\tau^t e^{\omega(t-s)}\,ds.
\]
Integrating in \(\tau\) and exchanging integration order gives
\[
M_0\int_0^t s e^{\omega(t-s)}\,ds=M_0\Phi_\omega(t).
\]
The \(\omega=0\) value follows by continuity. The lower bound follows from the reverse triangle inequality.

## Relation to S12 and diffusive scaling

For \(\omega=0\), the remainder is exactly \((M_0+N)t^2/2\). Thus the S12 persistence condition is recovered with \(M_0\) replacing the propagated-source graph bound \(M\), provided the frozen-source domain and contraction hypotheses hold.

At \(t_{\rm diff}=\varepsilon^2/\nu\), a sufficient half-impulse condition is
\[
M_{0,\varepsilon}+N_\varepsilon
\le \nu\|K_\varepsilon(0)\|_2\varepsilon^{-2}.
\]
If the S11 lower bound \(\|K_\varepsilon(0)\|_2\ge k_*\varepsilon^{-9/2}\) is independently established, this becomes \(M_{0,\varepsilon}+N_\varepsilon\le\nu k_*\varepsilon^{-13/2}\). The exponent is unchanged; the potential gain is a more accessible graph quantity, not a stronger scaling claim.

For \(\omega>0\), \(\Phi_\omega(t)\ge t^2/2\), so growth of the propagator makes the budget stricter. The quasi-contractive factor must not be discarded. The frozen-source and S12 propagated-source bounds are not ordered in general; compute both when possible and use the smaller valid remainder estimate.

## Open PDE obligation

This is an alternative abstract criterion only. It does not show that the axisymmetric Navier–Stokes drift generator is quasi-contractive in the selected Hilbert space, that frozen sources lie in a common domain, or that \(M_{0,\varepsilon}\) and \(N_\varepsilon\) satisfy the critical budget. Establishing those PDE-specific estimates remains the decisive NS-10 obligation.

## Validation

The companion exact-rational regression checks the contractive constant, Taylor coefficients of \(\Phi_\omega\), positivity and the diffusive exponent identity. It validates algebra only; it does not certify an evolution family or a Navier–Stokes trajectory.
