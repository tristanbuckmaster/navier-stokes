# NS-07-S29 — Curl-based certificate for the projected Bogovskii phase derivative

**Date:** 2026-12-07  
**Parent:** NS-07  
**Evidence level:** R1 Fourier identity and executable checker  
**Branch:** `research/NS-07-S29-curl-certificate-for-projected-phase-derivative-20261207`

## Objective

Turn the S28 leading coefficient
[
\phi(s)=\|\mathbb P\partial_s\widetilde b(s)\|_{L^2(\mathbb R^3)}
]
into a local, certifiable quantity. Directly computing the nonlocal Leray projection is unnecessary: its norm is exactly the homogeneous (H^{-1}) norm of the curl.

## Exact identity

For (F\in L^2(\mathbb R^3;\mathbb R^3)), the Fourier symbol of the Leray projector is
[
\widehat{\mathbb P F}(\xi)
=\left(I-\frac{\xi\otimes\xi}{|\xi|^2}\right)\widehat F(\xi).
]
Using
[
|\xi\times\widehat F|^2
=|\xi|^2|\widehat F|^2-|\xi\cdot\widehat F|^2,
]
we obtain
[
\boxed{
\|\mathbb P F\|_2
=\|\nabla\times F\|_{\dot H^{-1}}.
}
]
Therefore
[
\boxed{
\phi(s)=
\|\partial_s(\nabla\times\widetilde b(s))\|_{\dot H^{-1}}.
}
]
The leading Bogovskii term vanishes after pressure projection exactly when the curl of the rescaled corrector is phase-independent (in the distributional sense). A phase-dependent divergence defect is not by itself an obstruction; the phase-dependent *curl* is the decisive quantity.

## Local dual-witness lower bound

For any compactly supported vector test field
(\psi\in\dot H^1(\mathbb R^3;\mathbb R^3)),
[
\begin{aligned}
\|\mathbb P F\|_2
&=\|\nabla\times F\|_{\dot H^{-1}}\\
&\ge
\frac{|\langle\nabla\times F,\psi\rangle|}
{\|\nabla\psi\|_2}
=
\frac{|\int F\cdot(\nabla\times\psi)\,dx|}
{\|\nabla\psi\|_2}.
\end{aligned}
]
Thus one rigorously evaluated nonzero pairing gives a positive lower bound for the leading coefficient without constructing the full Leray projection.

For (F=\partial_s\widetilde b(s)), a certificate can choose a fixed test field (\psi) and prove
[
\left|\int_{A_1}
\partial_s\widetilde b(s,z)\cdot
(\nabla\times\psi(z))\,dz\right|
\ge c_0>0
]
on a nontrivial phase interval. This implies
(\phi(s)\ge c_0/\|\nabla\psi\|_2) there. If the phase is periodic, repeating such an interval forces positive phase mean and the logarithmic divergence identified in S28.

Conversely, to certify the pressure-only case, prove
[
\nabla\times\partial_s\widetilde b(s)=0
]
for all phases, or prove the equivalent vanishing of all dual pairings.

## Fourier-mode validation

For a nonzero Fourier wavevector (k), the identity reduces to
[
\left|F-\frac{k(k\cdot F)}{|k|^2}\right|^2
=\frac{|k\times F|^2}{|k|^2}.
]
The checker verifies this identity, the gradient and solenoidal limiting cases, and the dual-witness inequality. It is a validation of the algebraic certificate method, not a computation of the candidate profile's actual (\widetilde b).

## Certificate workflow for the candidate DSS profile

1. Extract the phase-dependent leading angular tail (A(s,\omega)) from the profile/certificate.
2. Apply the *same fixed* unit-annulus cutoff and Bogovskii right inverse used in S18 to obtain (\widetilde b(s,z)).
3. Differentiate in phase and compute (\partial_s(\nabla\times\widetilde b)).
4. Either certify that this curl vanishes, or find a compactly supported dual witness with a strictly positive interval lower bound.
5. Feed the resulting (\phi(s)) bound into the S28 residual dichotomy.

If the Bogovskii gauge is changed by adding a divergence-free field, redo this calculation for the changed gauge. The certificate must correspond to the actual S18 construction.

## Scope

This identity does not determine whether the actual candidate has zero or nonzero projected phase derivative. It provides a rigorous, local route to deciding that question and avoids an unnecessary nonlocal Leray-projection computation.
