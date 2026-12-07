# Universal angular form of the borderline DSS pressure dipole

**Date:** 2026-12-07  
**Status:** exact conditional identity for a homogeneous symmetric tensor tail; not a profile construction or blow-up result.

## Setup

Let \(A(\omega)\) be a bounded measurable symmetric matrix field on \(\mathbb S^2\), and let
\[
T_{ij}(x)=|x|^{-2}A_{ij}(x/|x|).
\]
Let \(\chi\in C^2([0,\infty))\) be radial, equal to one on \([0,1]\), zero on \([2,\infty)\), with \(\chi'(1)=\chi'(2)=0\). Set \(p_{R,k}(x)=x_k\chi(|x|/R)\).

The annular dipole functional is
\[
I_{R,k}=\int_{R\le |x|\le 2R}T_{ij}(x)\,\partial_i\partial_jp_{R,k}(x)\,dx.
\]

## Identity

Writing \(r=|x|/R\), \(\omega=x/|x|\), and using symmetry of \(A\), direct differentiation gives
\[
A_{ij}\partial_i\partial_j(y_k\chi(|y|))
=2\chi'(r)(A\omega)_k
+r\chi''(r)\omega_k(\omega^TA\omega)
+\chi'(r)\omega_k(\operatorname{tr}A-\omega^TA\omega).
\]
The radial integrals are
\[
\int_1^2\chi'(r)\,dr=-1,\qquad
\int_1^2r\chi''(r)\,dr
=[r\chi'(r)]_1^2-\int_1^2\chi'(r)\,dr=1.
\]
Consequently the homogeneous-tail contribution is independent of the admissible radial cutoff:
\[
\boxed{
I_{R,k}=J_k(A):=
\int_{\mathbb S^2}
[-2(A(\omega)\omega)_k
+2\omega_k\,\omega^TA(\omega)\omega
-\omega_k\operatorname{tr}A(\omega)]\,d\omega.
}
\]
The identity is exact for every \(R\) for the exactly homogeneous tensor.

## Remainder and limits

If instead
\[
T(x)=|x|^{-2}A(x/|x|)+o(|x|^{-2})
\]
with the little-o uniform on dyadic annuli, the remainder contributes \(o(1)\) to \(I_{R,k}\). Thus the displayed angular functional is the limiting annular dipole.

Pointwise decay without uniform annular control is insufficient for this conclusion. The angular functional itself need not vanish; its value must be computed for the actual leading coefficient. If it is nonzero, the cutoff-annulus term has a nonzero limiting contribution and cannot be discarded in a pressure multipole passage to the limit.

## Proof boundary

This result assumes a symmetric tensor tail with the stated homogeneous expansion. It does not establish that a candidate DSS profile has this expansion, determine its angular coefficient, prove pressure normalization, or construct a blow-up solution. Rotating/Floquet phase dependence must be retained in \(A(s,\omega)\) before any similarity-time averaging.

## Falsifiable next step

For a candidate profile, extract its leading symmetric tensor coefficient \(A(s,\omega)\), compute \(J_k(A(s,\cdot))\) phasewise, and only then apply the correct Floquet or Cesaro projection. Test the uniform annular remainder bound independently.
