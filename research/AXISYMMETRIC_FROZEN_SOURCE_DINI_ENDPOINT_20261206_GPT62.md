# Frozen-source cancellation at the critical 5D Duhamel endpoint

**Date:** 2026-12-06
**Status:** conditional endpoint lemma; no Navier–Stokes regularity or blow-up theorem claimed.

## 1. Problem

For the 5D lifted axisymmetric equation, the source has the form
\[
\partial_t\eta+V\cdot\nabla_5\eta
=\nu\Delta_5\eta+\partial_z F,
\qquad F=\xi^2.
\]
The critical Lorentz heat estimate is
\[
\|\nabla e^{\nu\tau\Delta_5}G\|_{L^{5,1}}
\le C(\nu\tau)^{-1}\|G\|_{L^{5/2,1}}.
\]
Absolute integration in \(\tau\) loses a logarithm. This only shows failure of that majorant, not failure of the PDE estimate.

## 2. Freeze the source before estimating

For a fixed evaluation time \(t>0\), consider the source-only Duhamel operator
\[
D_F(t)=\int_0^t \partial_z e^{\nu\tau\Delta_5}F(t-\tau)\,d\tau.
\]
Split
\[
F(t-\tau)=F(t)+[F(t-\tau)-F(t)].
\]
The frozen contribution has an exact semigroup primitive:
\[
\begin{aligned}
D_{\rm fr}(t)
&=\int_0^t\partial_z e^{\nu\tau\Delta_5}F(t)\,d\tau\\
&=+\nu^{-1}\partial_z(-\Delta_5)^{-1}
(1-e^{\nu t\Delta_5})F(t).
\end{aligned}
\]
The sign follows from \(\Delta_5=-(-\Delta_5)\). Since the Riesz potential \(\partial_z(-\Delta_5)^{-1}\) is an order-one potential, the Lorentz potential estimate gives
\[
\|D_{\rm fr}(t)\|_{L^{5,1}}
\le C\nu^{-1}\|F(t)\|_{L^{5/2,1}},
\]
provided the usual homogeneous-space/low-frequency hypotheses for the potential operator hold. The heat factor is bounded on the relevant Lorentz space and commutes with the potential.

For the difference contribution, the critical heat estimate gives
\[
\|D_{\rm diff}(t)\|_{L^{5,1}}
\le C\nu^{-1}\int_0^t
\frac{\|F(t-\tau)-F(t)\|_{L^{5/2,1}}}{\tau}\,d\tau.
\]

Consequently, a sufficient endpoint condition is the temporal Dini modulus
\[
\int_0^t\frac{\omega_t(\tau)}{\tau}\,d\tau<\infty,
\qquad
\omega_t(\tau)=\|F(t-\tau)-F(t)\|_{L^{5/2,1}}.
\]
This permits logarithmic moduli weaker than every positive power law. For example, a bound
\[
\omega_t(\tau)\le
\frac{M}{[\log(eT/\tau)]^{1+\epsilon}},
\quad 0<\tau\le t\le T,
\]
gives an integral bounded by \(M/\epsilon\), since the substitution
\(r=\log(eT/\tau)\) yields
\[
\int_0^t\frac{d\tau}
{\tau[\log(eT/\tau)]^{1+\epsilon}}
=\frac{[\log(eT/t)]^{-\epsilon}}{\epsilon}
\le\frac1\epsilon.
\]
The exponent 1 is sharp for this scalar Dini test: the modulus \(1/\log(eT/\tau)\) gives a divergent logarithmic integral.

## 3. What is proved and what is not

**Proved conditionally:** the frozen-source identity and the source-only endpoint bound under the stated Lorentz potential, heat-semigroup, and Dini hypotheses.

**Not proved:** that a Navier–Stokes solution supplies the Dini modulus for \(F=\xi^2\), uniformly near a candidate singular time.

**Not proved:** a bound for the full transport-diffusion equation. Duhamel with the free heat semigroup does not absorb \(V\cdot\nabla\eta\). A complete application must treat transport, commutators, pressure, and boundary/decay terms without losing the endpoint.

**Not a blow-up result:** this is an endpoint-closure mechanism to test, not a construction or regularity theorem.

## 4. Decisive next steps

1. Derive a time modulus for \(\xi^2\) in \(L^{5/2,1}\) from the actual coupled axisymmetric equations, if possible.
2. Check whether the transport term can be incorporated by a non-autonomous evolution family with a comparable frozen-source primitive.
3. Track constants in \(\nu\); the estimate is not uniform as \(\nu\downarrow0\).
4. Test the hypothesis against concentration profiles and known energy-class bounds. Do not infer it from continuity in a weaker norm.
5. If the Dini modulus cannot be obtained, identify a concrete PDE-compatible counterexample or a sharper cancellation structure.

## 5. Research classification

- Exact algebraic semigroup identity: **proved**.
- Lorentz-space frozen-source estimate: **conditional on standard potential-space hypotheses**.
- Dini remainder estimate: **conditional and explicit**.
- Derivation of the Dini modulus from Navier–Stokes: **open**.
- Full nonlinear endpoint closure: **open**.
