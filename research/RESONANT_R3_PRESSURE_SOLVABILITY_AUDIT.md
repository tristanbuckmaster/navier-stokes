# DSS r^-3 coefficient: pressure solvability and logarithmic resonance audit

**Date:** 2026-12-05  
**Status:** exact conditional identities; far-field coefficient matching remains conditional  
**Target:** unforced three-dimensional Navier–Stokes backward discretely self-similar profile

## 1. Setup and conventions

Use the profile equation
\[
\partial_s W+\tfrac12 W+\tfrac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla q+\Delta W,\qquad \nabla\cdot W=0.
\]
For this audit, assume a differentiated far-field expansion strong enough to match the indicated coefficients:
\[
W=r^{-1}A(\theta)+r^{-3}C(s,\theta)+o(r^{-3}),\qquad
q=r^{-2}Q(\theta)+o(r^{-2}),\quad \theta=y/r.
\]
All statements below that use this expansion are conditional on its existence, derivative remainders, and the required order bounds for nonlinear and pressure remainders.

Write the leading angular vector in spherical-frame form as
\[
A=f(\theta)\theta+X(\theta),\qquad X\cdot\theta=0.
\]
The degree -1 divergence condition is
\[
f+\operatorname{div}_{S^2}X=0.
\]

## 2. Vector spherical Laplacian

The unambiguous convention is to apply the scalar Laplace–Beltrami operator separately to the three Cartesian components of the vector-valued function A:
\[
\Delta(r^\alpha A)
=r^{\alpha-2}\left[\alpha(\alpha+1)A+
\Delta_{S^2}^{\rm cart}A\right].
\]
Consequently,
\[
\Delta(r^{-1}A)=r^{-3}\Delta_{S^2}^{\rm cart}A.
\]
This is not the scalar Laplacian applied independently to the spherical-basis coefficients; that operation would omit basis-variation terms.

For the spherical-frame decomposition A=f theta+X, the exact conversion is
\[
\Delta_{S^2}^{\rm cart}(f\theta+X)
=\left[(\Delta_{S^2}-2)f-2\operatorname{div}_{S^2}X\right]\theta
+2\nabla_{S^2}f+
(\Delta_{S^2}^{\nabla}-I)X,
\]
where \(\Delta^\nabla_{S^2}=\nabla^a\nabla_a\) is the rough Laplacian on tangent vector fields (negative spectrum convention). Under the leading divergence constraint, the radial component simplifies to \(\Delta_{S^2}f\).

If
\[
X=\nabla_{S^2}\psi+\theta\times\nabla_{S^2}\chi,\qquad
f=-\Delta_{S^2}\psi,
\]
then
\[
\Delta_{S^2}^{\rm cart}A
=-(\Delta_{S^2}^{\,2}\psi)\theta
-\nabla_{S^2}\Delta_{S^2}\psi
+\theta\times\nabla_{S^2}\Delta_{S^2}\chi.
\]
For a scalar spherical harmonic Y_lm with L_l=l(l+1), and coefficients psi_lm, chi_lm, this becomes
\[
-L_l^2\psi_{lm}Y_{lm}\theta
+L_l\psi_{lm}\nabla_{S^2}Y_{lm}
-L_l\chi_{lm}\theta\times\nabla_{S^2}Y_{lm}.
\]
These formulas are exact differential identities.

## 3. Pressure Poisson equation and angular projections

Set
\[
S_A(\theta)=r^4\,\partial_i a_j\,\partial_j a_i,\qquad
a(y)=r^{-1}A(\theta).
\]
Taking the divergence of the profile equation gives
\[
\Delta q=-\partial_i W_j\,\partial_j W_i.
\]
For q=r^-2 Q,
\[
\Delta q=r^{-4}(2+\Delta_{S^2})Q,
\qquad
(\Delta_{S^2}+2)Q=-S_A.
\]
Let S_lm and Q_lm denote the coefficients in an orthonormal scalar spherical-harmonic basis. Since Delta_S Y_lm=-L_l Y_lm,
\[
Q_{lm}=\frac{S_{lm}}{L_l-2},\qquad l\ne1.
\]
In particular,
\[
Q_{00}=-\tfrac12 S_{00},\qquad
Q_{2m}=\tfrac14 S_{2m}.
\]
The degree-one equation is resonant: it requires S_1m=0, and it does not determine Q_1m.

### 3.1 Degree-one compatibility identity

For an exactly homogeneous, divergence-free a=r^-1 A,
\[
N=(a\cdot\nabla)a,\qquad
N_i=\partial_j(a_j a_i),\qquad
\partial_iN_i=\partial_i a_j\,\partial_j a_i.
\]
Thus the pressure source is div N. On the annulus 1<r<R, homogeneity gives N=r^-3 N_A. The divergence theorem yields
\[
\int_{1<|y|<R}N_i\,dy
=\int_{\partial\{1<|y|<R\}}a_i(a\cdot n)\,dS=0,
\]
because the outer and inner boundary fluxes have the same scale-invariant value. Hence
\[
\int_{S^2}(N_A)_i\,d\omega=0.
\]
For h(y)=b dot y, another integration by parts gives
\[
\int_{1<|y|<R}h\,\operatorname{div}N\,dy
=\int_{\partial\{1<|y|<R\}}h\,N\cdot n\,dS
-\int_{1<|y|<R}b\cdot N\,dy=0.
\]
The boundary terms cancel by homogeneity, and the volume term vanishes by the preceding identity. The left side is
\[
(\log R)\int_{S^2}(b\cdot\theta)S_A(\theta)\,d\omega.
\]
Therefore
\[
\boxed{\Pi_1 S_A=0.}
\]
This removes the degree-one Poisson solvability obstruction for an exact homogeneous divergence-free leading field.

### 3.2 What the pressure normalization does not permit us to assume

The local Poisson equation leaves Q_1m as a harmonic dipole mode r^-2 Y_1m. This is not the additive-constant gauge freedom of pressure. It is not legitimate to set Q_1m=0 from the Poisson equation alone.

For the whole-space problem, the canonical pressure prescription is
\[
q=\mathcal R_i\mathcal R_j(W_iW_j),
\]
with R_i having Fourier multiplier i xi_i/|xi|. This global prescription fixes the harmonic dipole coefficient. The far-field calculation must evaluate or otherwise control that coefficient; it may not be discarded without justification. The degree-two coefficient, by contrast, is fixed locally by Q_2m=S_2m/4.

As a sign check, the pressure-force contribution for one harmonic is
\[
G_{lm}=2Q_{lm}Y_{lm}\theta-Q_{lm}\nabla_{S^2}Y_{lm},
\]
and
\[
\operatorname{div}(r^{-3}G_{lm})
=r^{-4}(L_l-2)Q_{lm}Y_{lm}.
\]
It vanishes for l=1 and equals r^-4 S_2 for l=2.

## 4. The r^-3 coefficient and its divergence constraint

Define
\[
N_A=r^3(a\cdot\nabla)a,\qquad
F_A=2Q\theta-\nabla_{S^2}Q+
\Delta_{S^2}^{\rm cart}A-N_A.
\]
Matching the r^-3 terms gives
\[
(\partial_s-1)C=F_A.
\]
The degree -3 divergence formula is
\[
\nabla\cdot(r^{-3}C)
=r^{-4}\left(\operatorname{div}_{S^2}C_T-C_r\right),
\]
so the correction must satisfy
\[
\boxed{\operatorname{div}_{S^2}C_T-C_r=0.}
\]
This differs from the leading degree -1 condition.

The pressure Poisson equation makes r^-3 F_A divergence-free as well:
\[
\operatorname{div}_{S^2}(F_A)_T-(F_A)_r=0.
\]
For a degree-l vector spherical harmonic expansion
\[
F_{lm}=f_{lm}Y_{lm}\theta+
g_{lm}\nabla_{S^2}Y_{lm}+
h_{lm}\theta\times\nabla_{S^2}Y_{lm},
\]
this constraint is
\[
f_{lm}+L_l g_{lm}=0.
\]
Thus the degree-one and degree-two checks are f_1m+2g_1m=0 and f_2m+6g_2m=0. The toroidal coefficient h_lm is unconstrained by divergence.

## 5. Solvability and logarithmic terms

On P-periodic functions of s, the operator partial_s-1 has Fourier eigenvalues
\[
-1+\frac{2\pi i n}{P},\qquad n\in\mathbb Z,
\]
none of which is zero. Therefore every sufficiently regular periodic forcing F_A(s) has a unique periodic solution C. If F_A is independent of s, the general solution is
\[
C(s)=-F_A+e^sD.
\]
For twisted DSS periodicity with a spatial isometry U_R on L2(S2), the homogeneous coefficient would require U_R D=e^P D. Since U_R is an isometry and P>0, D=0. Thus C=-F_A in the s-independent case.

Now include a possible velocity term r^-3 log(r) L(s,theta). Its log coefficient in the profile equation is
\[
(\partial_s-1)L=0.
\]
The same twisted-periodicity argument forces L=0. Hence the r^-3 coefficient equation itself has no solvability obstruction and does not require an r^-3 log(r) velocity term.

There is a distinct pressure resonance: if Pi_1 S_A were nonzero, then
\[
\Delta(r^{-2}\log(r)Y_{1m})=-3r^{-4}Y_{1m}
\]
would require a logarithmic pressure term. The exact homogeneous divergence-free flux identity above gives Pi_1 S_A=0, so this pressure logarithm is not forced under those exact leading-field assumptions.

## 6. Scope and remaining gap

The differential identities, pressure harmonic denominators, degree-one compatibility identity, degree-dependent divergence constraints, and periodic coefficient-operator invertibility are rigorous under the stated exact homogeneous leading-field assumptions.

They do **not** prove that the actual Alpöge–Buckmaster profile has a differentiated expansion
\[
W=r^{-1}A+r^{-3}C+o(r^{-3})
\]
or a pressure expansion q=r^-2 Q+o(r^-2). A pointwise O(r^-1) bound, even accompanied by scale-compatible derivative bounds, does not by itself give a unique asymptotic coefficient or a polyhomogeneous expansion with differentiated remainders. Bounded oscillation of the rescaled field as a function of log(r) is not excluded by those bounds alone; ruling it out requires a separate PDE argument.

Accordingly, the conclusions about C and the absence of r^-3 log(r) terms remain conditional until the actual profile theorem/certificate supplies the required expansion and remainder estimates. The missing numerical certificate and its independent interval-arithmetic reproduction remain separate obligations. This audit is not a blow-up proof.

## 7. Next checks

1. Evaluate the degree-one harmonic pressure coefficient from the canonical Riesz-transform normalization for the candidate A.
2. Verify the profile theorem's actual weighted estimates imply the differentiated expansion, or identify the precise missing asymptotic hypothesis.
3. If a certificate becomes available, compute the degree-one and degree-two projections of S_A and F_A with rigorous enclosures.
4. Keep all claims conditional until the profile-to-smooth-data blow-up implication is independently verified.
