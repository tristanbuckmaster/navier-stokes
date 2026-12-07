# NS-07-S36 — Parity reduction of the degree-one DSS pressure resonance

**Date:** 2026-12-07
**Parent:** NS-07
**Evidence level:** R1 exact angular differentiation and parity theorem / R2 exact-rational regression
**Related:** NS-07-S35 degree-one pressure Floquet resonance

## Objective

Turn the S35 phase-averaged degree-one pressure coefficient into a direct symmetry test on the leading DSS velocity profile. Show that a profile with definite central parity has no degree-one pressure source at all; for a mixed-parity profile, only the even/odd cross-interaction contributes.

## 1. Exact angular derivative formula

Let
\[
W(s,r,\omega)=r^{-1}A(\phi,\omega),\qquad
\phi=s-2\log r,
\]
where \(A\) is a smooth Cartesian vector field on the sphere, periodic in \(\phi\). Define the tangential derivative
\[
\nabla^S_i A_j=(\delta_{ik}-\omega_i\omega_k)\partial_{\omega_k}A_j,
\]
where the expression is independent of the chosen smooth extension off the sphere. Differentiating at fixed \(s\) gives
\[
\partial_i W_j=r^{-2}D_{ij}[A],
\qquad
D_{ij}[A]=\nabla^S_iA_j-\omega_i(A_j+2\partial_\phi A_j).
\tag{1}
\]
Thus the leading pressure Poisson source is
\[
f=\partial_iW_j\partial_jW_i
=r^{-4}F(\phi,\omega),
\qquad
F=\sum_{i,j}D_{ij}[A]D_{ji}[A]
=\operatorname{tr}(D[A]^2).
\tag{2}
\]
The divergence-free condition is exactly
\[
\operatorname{tr}D[A]=0.
\]
The degree-one coefficient from S35 is therefore
\[
b(\phi)=\frac{3}{4\pi}\int_{S^2}
\omega\,\operatorname{tr}(D[A]^2)\,d\omega.
\tag{3}
\]

## 2. Definite parity eliminates the logarithmic pressure mode

Decompose the angular profile under the antipodal map:
\[
A_e(\phi,\omega)=\tfrac12(A(\phi,\omega)+A(\phi,-\omega)),
\]
\[
A_o(\phi,\omega)=\tfrac12(A(\phi,\omega)-A(\phi,-\omega)).
\]
Then \(A_e\) is even and \(A_o\) is odd in \(\omega\). From (1):

- \(D[A_e](\phi,-\omega)=-D[A_e](\phi,\omega)\);
- \(D[A_o](\phi,-\omega)=D[A_o](\phi,\omega)\).

Consequently, \(\operatorname{tr}(D[A_e]^2)\) and \(\operatorname{tr}(D[A_o]^2)\) are even scalar functions of \(\omega\), while the mixed term is odd. Since the degree-one projection integrates \(\omega\) times the scalar source, the even terms contribute zero.

In particular, if \(A\) has definite parity (either \(A=A_e\) or \(A=A_o\)), then
\[
\boxed{b(\phi)=0\quad\text{for every phase }\phi.}
\tag{4}
\]
By S35, the leading \(r^{-2}\log r\) pressure term is absent without needing a phase-average cancellation.

For a mixed-parity profile, the entire degree-one source is the cross term:
\[
\boxed{
b(\phi)=\frac{3}{2\pi}\int_{S^2}
\omega\,\operatorname{tr}(D[A_e]D[A_o])\,d\omega.
}
\tag{5}
\]
Here we used cyclicity of trace to combine the two cross products. Thus the pressure logarithm measures a specific even/odd interaction, not either parity sector separately.

## 3. Certificate consequence

The S35 coefficient can now be evaluated in two stages:

1. Certify the even and odd parts of the leading profile \(A\), together with their phase and angular derivatives.
2. If both are present, certify the phase mean of the mixed integral in (5).

A symmetry certificate establishing definite parity is sufficient to remove the leading pressure logarithm pointwise in phase. If parity is mixed, the reduced bilinear integral is the only quantity that needs to be bounded for this obstruction.

This is particularly useful for axisymmetric candidate profiles: one should test the actual vector-field antipodal symmetry, not infer it merely from the scalar swirl amplitude or from axisymmetry.

## Scope

The formulas are exact under the stated smooth DSS tail representation. No parity assumption is made about the actual candidate. The result does not prove that its degree-one coefficient vanishes, does not close the Laplacian or nonlinear-stability obligations, and does not establish blow-up.
