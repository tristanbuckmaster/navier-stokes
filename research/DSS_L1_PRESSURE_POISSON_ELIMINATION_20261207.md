# Eliminate the canonical pressure from the degree-one DSS source coefficient

Date: 2026-12-07
Status: exact conditional spherical-harmonic identity; no candidate certificate or profile data are evaluated.

## 1. Homogeneous tail notation

Let \(W_{-1}=r^{-1}A(\omega)\), with \(A=A_r\omega+A_T\), \(A_T\cdot\omega=0\), and \(\operatorname{div}W_{-1}=0\). Set
\[
N=(W_{-1}\cdot\nabla)W_{-1}=\operatorname{div}(W_{-1}\otimes W_{-1})
=r^{-3}(B_r\omega+B_T).
\]
The canonical homogeneous pressure is \(q_{-2}=r^{-2}Q(\omega)\), and satisfies \(\Delta q_{-2}=-\operatorname{div}N\).

For a homogeneous vector field \(N=r^{-3}(B_r\omega+B_T)\), the spherical divergence formula gives
\[
r^4\operatorname{div}N=-B_r+\operatorname{div}_{S^2}B_T=:H.
\]
Consequently
\[
(\Delta_{S^2}-2)Q=-H.
\]

## 2. Only the pressure's l=1 component enters the l=1 radial source

Let \(H_1=h_1\cdot\omega\) be the orthogonal degree-one projection of \(H\). Since
\(\Delta_{S^2}(h_1\cdot\omega)=-2h_1\cdot\omega\), the degree-one pressure equation is
\[
-4Q_1=-H_1,\qquad Q_1=\frac14H_1.
\]
Define the vector projection map \(\mathcal P_1[f]=(3/(4\pi))\int_{S^2}f(\omega)\omega\,d\omega\). The combined radial nonlinear-plus-pressure source coefficient is
\[
c_1=\mathcal P_1[B_r-2Q]
=\mathcal P_1[B_r]-\frac12h_1.
\]
Now integrate the expression for \(H\):
\[
\begin{aligned}
h_1&=\mathcal P_1[-B_r+\operatorname{div}_{S^2}B_T]\\
&=\mathcal P_1[-B_r]-\frac{3}{4\pi}\int_{S^2}B_T\,d\omega.
\end{aligned}
\]
The integration-by-parts step uses \(\nabla_{S^2}\omega=P_T\) and \(B_T\) tangent. Substitution yields the pressure-eliminated identity
\[
\boxed{c_1=\frac{3}{8\pi}\int_{S^2}(3B_r\omega+B_T)\,d\omega.}
\]
Equivalently, the limiting full-ball defect under the hypotheses of the preceding l=1 mode note is
\[
\boxed{M_\infty=\frac{4\pi}{3}c_1
=\frac12\int_{S^2}(3B_r\omega+B_T)\,d\omega.}
\]
This replaces an explicit pressure solve by the nonlinear acceleration vector \(N\), while retaining all pressure effects through the identity. It does not permit dropping pressure from the PDE or from other modes.

## 3. Independent check against the direct angular formula

The previous angular formula gives
\[
c_1=\frac{3}{4\pi}\int_{S^2}[-|A_T|^2\omega-A_rA_T-2Q\omega]d\omega.
\]
The present identity follows by substituting \(B_r=-|A_T|^2+\operatorname{div}_{S^2}(A_rA_T)\), integrating by parts, and using the degree-one pressure equation. Thus the two expressions must agree whenever the stated homogeneous pressure and smoothness assumptions hold.

## 4. Exact rotational-tail witness

For \(A_r=0\), \(A_T=e_3\times\omega\), the canonical pressure has \(Q=(1-\omega_3^2)/2\). The combined radial source is \(-2(1-\omega_3^2)\), whose degree-one projection vanishes by antipodal parity. In the pressure-eliminated formula, the corresponding \(B_r\omega+B_T\) also has zero integral by the same parity. This checks the sign and normalization of the pressure elimination without asserting pointwise source cancellation.

## 5. Application gates

- The actual candidate must have an expansion with a homogeneous \(r^{-1}\) leading term and controlled differentiated remainder.
- Twisted DSS recurrence must be converted to a co-rotating frame before period averaging.
- The degree-one radial defect must include the leading nonlinear acceleration, pressure, viscous term, and all remainder contributions at order \(r^{-3}\).
- If the leading coefficient is computed from a numerical certificate, all angular integrals and tail errors need outward-rounded enclosures.

This is an exact conditional reduction of one angular coefficient. It is not a profile construction, a certificate verification, or a Navier–Stokes blow-up theorem.
