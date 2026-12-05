# Resonant r^-3 coefficient: spherical operator and divergence audit

**Date:** 2026-12-05
**Status:** exact differential-operator identities; asymptotic coefficient matching remains conditional
**Scope:** independently audit the vector Laplacian, pressure gradient, and divergence constraint used in the discretely self-similar far-field calculation.

## 1. Convention

Write a vector field in Cartesian components as
\[
v(r,\theta)=r^\alpha A(\theta),\qquad A:S^2\to\mathbb R^3.
\]
The spherical Laplacian below is the scalar Laplace--Beltrami operator applied separately to the three **Cartesian components** of A. It is not the componentwise scalar Laplacian of the spherical-basis coefficients (which would omit basis-variation terms).

For each Cartesian component, the scalar polar-coordinate identity gives
\[
\Delta(r^\alpha A_i(\theta))
=r^{\alpha-2}\{\alpha(\alpha+1)A_i+\Delta_{S^2}A_i\}.
\]
Therefore
\[
\boxed{\Delta(r^\alpha A)
=r^{\alpha-2}\big[\alpha(\alpha+1)A+\Delta_{S^2}^{\rm cart}A\big].}
\]
At \(\alpha=-1\), the radial coefficient vanishes:
\[
\Delta(r^{-1}A)=r^{-3}\Delta_{S^2}^{\rm cart}A.
\]
This is the convention required in the r^-3 coefficient equation.

## 2. Divergence constraint

Decompose \(A=A_r\theta+A_T\), with \(A_T\cdot\theta=0\). The polar divergence formula is
\[
\nabla\cdot(r^\alpha A)
=r^{\alpha-1}\big[(\alpha+2)A_r+\operatorname{div}_{S^2}A_T\big].
\]
Thus:
- A degree -1 divergence-free leading coefficient obeys \(A_r+\operatorname{div}_{S^2}A_T=0\).
- A degree -3 correction obeys \(-C_r+\operatorname{div}_{S^2}C_T=0\).

The correction constraint is not the same as the leading constraint. Any coefficient-matching argument must impose the correct degree-dependent condition.

## 3. Pressure gradient

For \(q=r^{-2}Q(\theta)\),
\[
\nabla q=r^{-3}[-2Q\theta+\nabla_{S^2}Q],
\qquad
-\nabla q=r^{-3}[2Q\theta-\nabla_{S^2}Q].
\]
Here \(\nabla_{S^2}Q\) is tangential.

## 4. r^-3 profile coefficient

Use the unforced similarity profile equation
\[
\partial_sW+\tfrac12W+\tfrac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla q+\Delta W.
\]
Assume, only for this coefficient calculation, differentiated expansions
\[
W=r^{-1}A(\theta)+r^{-3}C(s,\theta)+o(r^{-3}),
\qquad q=r^{-2}Q(\theta)+o(r^{-2}),
\]
and assume all omitted nonlinear/pressure terms have the order needed for matching. Since the drift operator \(\tfrac12(I+y\cdot\nabla)\) acts on degree -1 by zero and on degree -3 by -1, matching the r^-3 coefficient gives
\[
(\partial_s-1)C+N_A
=2Q\theta-\nabla_{S^2}Q+\Delta_{S^2}^{\rm cart}A,
\]
where \(N_A=r^3(a\cdot\nabla)a\), \(a=r^{-1}A\). Equivalently,
\[
(\partial_s-1)C=F_A,
\quad F_A=2Q\theta-\nabla_{S^2}Q+
\Delta_{S^2}^{\rm cart}A-N_A.
\]
The correction must also satisfy \(-C_r+\operatorname{div}_{S^2}C_T=0\).

If \(F_A\) is independent of s, then
\[
C(s)=-F_A+e^sD.
\]
For a discretely twisted periodicity condition whose spatial action is an L2(S2)-isometry, the homogeneous factor \(e^sD\) cannot be periodic unless D=0. This selects the formal coefficient \(C=-F_A\), provided the assumed expansion and equivariance actually hold.

## 5. What this does and does not establish

**Established here:** the differential identities, signs, radial powers, and degree-specific divergence constraints follow exactly from polar-coordinate calculus.

**Not established:** existence of A, Q, or C; validity or differentiability of the far-field expansion; the nonlinear order estimate needed to isolate r^-3; global profile admissibility; or a Navier--Stokes blow-up theorem.

A logarithmic term cannot be declared necessary or excluded from this coefficient ODE alone. It would require a separate analysis of the full asymptotic expansion and any angular/pressure solvability conditions. In particular, a formal coefficient match is not a substitute for deriving the expansion from the actual profile hypotheses.

## 6. Regression identities

The companion script checks the radial homogeneity factors, pressure-gradient coefficient, drift eigenvalues, and divergence coefficients as exact rational identities. These are algebraic regression checks, not a numerical solution of the profile PDE.
