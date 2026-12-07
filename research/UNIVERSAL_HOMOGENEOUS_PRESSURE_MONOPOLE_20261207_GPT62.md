# Universal homogeneous pressure monopole for divergence-free degree -1 fields

**Date:** 2026-12-07
**Status:** exact conditional identity for smooth divergence-free homogeneous degree -1 vector fields on R^3\{0}. This is not a global profile existence result or a blow-up theorem.

## Theorem

Let
\[
W(r,\omega)=r^{-1}\{a_r(\omega)\omega+a_T(\omega)\},
\qquad a_T\cdot\omega=0,
\]
be smooth on S² and divergence-free. Then
\[
a_r+\operatorname{div}_{S^2}a_T=0.
\]
Let the pressure source be
\[
-\Delta p=\partial_i\partial_j(W_iW_j)
=\nabla\cdot((W\cdot\nabla)W)=r^{-4}S(\omega),
\]
and seek a homogeneous particular pressure p=r^-2 b(ω). The degree-zero spherical-harmonic coefficient is
\[
\boxed{
b_0=-\frac{1}{8\pi}\int_{S^2}|a_T(\omega)|^2\,d\omega.
}
\]
Thus b_0 is strictly negative for every nonzero smooth divergence-free degree -1 field. Indeed, if a_T=0, incompressibility forces a_r=0 as well.

This identity is fully three-dimensional and does not require axisymmetry, D19 symmetry, or a poloidal/toroidal mode truncation.

## Proof

The radial component of the convective acceleration is
\[
(W\cdot\nabla)W\cdot\omega
=r^{-3}C_r,
\qquad
C_r=-a_r^2+a_T\cdot\nabla_{S^2}a_r-|a_T|^2.
\]
Integrate over the sphere. Surface integration by parts and incompressibility give
\[
\begin{aligned}
\int_{S^2}a_T\cdot\nabla_{S^2}a_r
&=-\int_{S^2}a_r\operatorname{div}_{S^2}a_T\\
&=\int_{S^2}a_r^2.
\end{aligned}
\]
The radial terms cancel exactly, leaving
\[
\boxed{\int_{S^2}C_r=-\int_{S^2}|a_T|^2.}
\]

Write the full convective acceleration as
\[
(W\cdot\nabla)W=r^{-3}(C_r\omega+C_T).
\]
Its divergence is
\[
S(\omega)=-C_r+\operatorname{div}_{S^2}C_T.
\]
The integral of the surface divergence is zero, so
\[
\frac1{4\pi}\int_{S^2}S
=\frac1{4\pi}\int_{S^2}|a_T|^2.
\]
For p=r^-2b, the degree-zero mode of
\[
(-\Delta_{S^2}-2)b=S
\]
is -2b_0=S_0. Therefore
\[
b_0=-\frac12S_0
=-\frac1{8\pi}\int_{S^2}|a_T|^2.
\]

## Relation to the axisymmetric formula

For an axisymmetric field,
\[
a_T=a_\theta e_\theta+a_\phi e_\phi,
\qquad d\omega=2\pi d\mu,
\]
so the universal formula reduces to
\[
b_0=-\frac14\int_{-1}^1(a_\theta^2+a_\phi^2)d\mu,
\]
which is exactly the full axisymmetric monopole identity derived separately.

## Research significance

1. The negative homogeneous pressure monopole is not a peculiarity of pure swirl or axisymmetric profiles.
2. Meridional, toroidal, and non-axisymmetric components cannot cancel it in the degree-zero projection; the entire tangential angular energy contributes with one sign.
3. D19 symmetry does not remove this mode because degree zero is invariant.
4. For any candidate with a smooth degree -1 leading tail, this fixes the leading homogeneous particular-pressure monopole directly from its tangential angular energy.
5. Whether this coefficient is compatible with the candidate's global pressure class depends on the canonical Riesz-pressure matching and radial remainder estimates. A nonzero r^-2 pressure term is not, by itself, a contradiction or a blow-up result.

## Limits

The theorem concerns the homogeneous leading field on the punctured space and its homogeneous particular pressure. It does not prove that a DSS profile has such an expansion, that the coefficient matches the canonical whole-space Riesz pressure, or that the profile exists. It is not a finite-energy initial datum and does not establish finite-time blow-up.

## Exact regression

Run `python3 -B research/check_universal_homogeneous_pressure_monopole_20261207.py`. The checker uses exact multivariate polynomial arithmetic and exact sphere moments for several non-axisymmetric spherical-harmonic potentials. It verifies the integrated radial-acceleration cancellation against the tangential-energy integral without floating-point quadrature.
