# Quantitative bound for the mixed-parity DSS degree-one defect

Date: 2026-12-07
Status: exact conditional estimate for a homogeneous inverse-radius tail; no candidate-profile norm is asserted.

## 1. Angular acceleration formula

Write the leading tail as \(W=r^{-1}A(\omega)\), with \(A=A_r\omega+A_T\), and split into antipodal even/odd parts \(A=A_++A_-\). The same-parity self-interactions have zero degree-one radial nonlinear-plus-pressure coefficient. Only the cross acceleration contributes:
\[
B_\times=-A_{+,r}A_- -A_{-,r}A_+ +\nabla^S_{A_{+,T}}A_-+\nabla^S_{A_{-,T}}A_+,
\]
where \(N_\times=r^{-3}B_\times\) and \(\nabla^S\) denotes the ambient derivative of the vector-valued angular field along a tangent direction on \(S^2\). This follows by splitting \((W\cdot\nabla)W\) into its radial derivative \(-A_rA\) and tangential derivative \(\nabla^S_{A_T}A\).

## 2. Defect estimate

The pressure-eliminated identity gives
\[
c_1=\frac{3}{8\pi}\int_{S^2}(3B_{\times,r}\omega+B_{\times,T})\,d\omega.
\]
Since \(|B_{\times,r}\omega|\le |B_\times|\) and \(|B_{\times,T}|\le|B_\times|\),
\[
|c_1|\le\frac{3}{2\pi}\int_{S^2}|B_\times|\,d\omega
=6\left\langle |B_\times|\right\rangle,
\]
where \(\langle f\rangle=(4\pi)^{-1}\int_{S^2}f\,d\omega\). The pointwise acceleration formula implies
\[
|B_\times|\le 2|A_+||A_-|+|A_+||\nabla_SA_-|+|A_-||\nabla_SA_+|.
\]
By Cauchy–Schwarz, with normalized spherical \(L^2\) norms,
\[
\boxed{
|c_1|\le 12\|A_+\|_2\|A_-\|_2
+6\|A_+\|_2\|\nabla_SA_-\|_2
+6\|A_-\|_2\|\nabla_SA_+\|_2.
}
\]
In particular,
\[
|c_1|\le24\|A_+\|_{H^1(S^2)}\|A_-\|_{H^1(S^2)},
\]
using the normalized \(H^1\) norm. The estimate is not claimed sharp. It shows quantitatively that a small parity sector in \(H^1\), with the other sector bounded, forces a small leading degree-one nonlinear-plus-pressure defect.

## 3. Use in certificate analysis

If the numerical DSS certificate yields outward-rounded enclosures for the even/odd angular components and their first derivatives, this estimate gives an inexpensive a priori bound before evaluating the full angular integral. It can be used as a screening test:

- if the bound is below the required defect tolerance, the leading mixed-parity contribution is certified small;
- if it is large, the exact pressure-eliminated integral must be evaluated;
- the bound says nothing about viscous terms, lower-order remainders, or instantaneous profile equations.

## 4. Exact scaling regression

The explicit l=1/l=2 cross witness has \(c_1=-12e_3/5\). Scaling one parity sector by \(\lambda\) scales the cross acceleration and coefficient linearly, giving \(c_1(\lambda)=-12\lambda e_3/5\). `check_dss_l1_mixed_parity_defect_bound.py` checks this bilinear scaling with exact rational values. This is an algebraic regression, not an evaluation of a numerical profile.
