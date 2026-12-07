# NS-74 — C19-invariant first pressure resonance from anisotropic cross-stress

**Date:** 2026-12-07
**Parent:** NS-69 annular stress-moment compatibility (PR #1397, merge commit 012f1f77a55b8f901a8f9fae56beef5509a3774c)
**Evidence:** R1 exact symmetry/moment identity and compactly supported construction; R2 exact-rational regression.
**Scope:** An admissible DSS cross-stress model, not an exact Navier–Stokes profile or blow-up solution.

## 1. The first non-automatic C19 pressure mode

Let (R_{19}) be rotation by (2\pi/19) about the (x_3)-axis. The degree-two zonal solid harmonic
\[
P_2(x)=x_3^2-\frac12(x_1^2+x_2^2)
\]
satisfies
\[
\Delta P_2=0,\qquad P_2(Rx)=P_2(x)
\]
for every rotation (R) about the (x_3)-axis. In particular, the ((\ell,m)=(2,0)) pressure mode lies in the fixed space of the candidate's 19-fold rotation and its half-turn about the same axis.

Its Hessian is
\[
\nabla^2P_2=\operatorname{diag}(-1,-1,2).
\]
For an annular stress coefficient (T), the degree-two moment is therefore
\[
M_{20}(T)=\int_A T:\nabla^2P_2\,dx
=2\int_A T_{33}\,dx-\int_A(T_{11}+T_{22})\,dx.
\]

If the integrated stress matrix (S=\int_A T\,dx) is invariant under (R_{19}), then
\[
S=\operatorname{diag}(A_h,A_h,A_v),
\qquad M_{20}=2(A_v-A_h).
\]
The rotational symmetry forces equality of the two horizontal entries and removes horizontal/vertical cross entries. It does **not** force (A_v=A_h). Thus C19 symmetry alone does not close the first non-automatic pressure resonance.

Degrees zero and one have zero harmonic Hessian and are automatically compatible under the boundary covariance in NS-69. Degree two is the first invariant mode at which a genuine anisotropic stress-moment condition appears.

## 2. Pressure solvability consequence

Write the degree-two pressure coefficient as
\[
p_{20}(r,\omega)=r^{-3}Q_{20}(s)Y_{20}(\omega),
\qquad s=\log r,
\]
and let (H_{20}(s)=e^{5s}F_{20}(e^s)), where (F=\partial_i\partial_jT_{ij}) is the pressure Poisson source. The radial equation is
\[
Q_{20}''-5Q_{20}'=-H_{20}.
\]
A periodic (Q_{20}) requires
\[
\int_0^P H_{20}(s)\,ds=0.
\]
By the annular integration-by-parts identity of NS-69, this mean is the degree-two stress moment, up to the fixed nonzero normalization of (Y_{20}), when the annular boundary term vanishes (as it does for the compactly supported witness below) or cancels under the stated DSS covariance.

If the mean is nonzero, every solution contains a secular term
\[
Q_{20}(s)=\frac{\overline H_{20}}5s+\widetilde Q_{20}(s),
\]
where \(\widetilde Q_{20}\) is periodic after solving the zero-mean equation. In physical radius this is an (r^{-3}\log r\,Y_{20}\) pressure contribution. It rules out the *pure periodic pressure coefficient*; it does not by itself rule out an enlarged logarithmic-resonance ansatz.

## 3. C19-equivariant divergence-free cross-stress witness

Choose nonzero even \(\eta\in C_c^\infty((-1,1))\) and a nonconstant \(\chi\in C_c^\infty([0,1))\). Let (a,b>0) and (z_0) be such that the cylinder
\[
0\leq \rho=\sqrt{x_1^2+x_2^2}<a,
\qquad |x_3-z_0|<b
\]
lies strictly inside the fundamental annulus (A_0=\{1<|x|<e\}). For example, (z_0=2) and (a=b=1/10) suffice. Define
\[
\psi(x)=\chi\!\left(\frac{x_1^2+x_2^2}{a^2}\right)
\eta\!\left(\frac{x_3-z_0}{b}\right),
\qquad
U=(\partial_2\psi,-\partial_1\psi,0).
\]
Then
\[
\nabla\cdot U=\partial_1\partial_2\psi-
\partial_2\partial_1\psi=0.
\]
The field is smooth, compactly supported in (A_0), and axisymmetric. Under any rotation (R) about the (x_3)-axis, (U(Rx)=RU(x)); its stress (U\otimes U) is therefore covariant under C19 and the half-turn.

Now regard (U) as the common annular value of two terms in a formal far-field expansion: a leading Navier–Stokes-scale field (u_0) and a degree-minus-two correction (u_1). Extend them annulus by annulus with
\[
u_0(e^P Rx)=e^{-P}R u_0(x),\qquad
u_1(e^P Rx)=e^{-2P}R u_1(x),
\]
where (P=1) and (R=R_{19}). Both fields remain divergence-free and smooth on the punctured space because their supports stay away from the annular boundaries. Their cross-stress coefficient
\[
T_1=u_0\otimes u_1+u_1\otimes u_0
\]
obeys
\[
T_1(e^P Rx)=e^{-3P}R T_1(x)R^\top.
\]
This is exactly the resonant stress homogeneity \(- (\ell+1)=-3\) for \(\ell=2\); its double divergence has homogeneity \(-5=-(\ell+3)\).

On the fundamental annulus (u_0=u_1=U), so (T_1=2U\otimes U). Since (U_3=0),
\[
T_1:\nabla^2P_2=-2(|U_1|^2+|U_2|^2)=-2|\nabla_{x_1,x_2}\psi|^2.
\]
Consequently,
\[
M_{20}(T_1)=-2\int_{A_0}|U|^2\,dx<0.
\]
The integral can be evaluated exactly in terms of positive one-dimensional factors:
\[
I_\chi=\int_0^1 t|\chi'(t)|^2\,dt>0,
\qquad
I_\eta=\int_{-1}^1|\eta(s)|^2\,ds>0,
\]
\[
\int_{A_0}|U|^2\,dx=4\pi b I_\chi I_\eta,
\qquad
\boxed{M_{20}(T_1)=-8\pi b I_\chi I_\eta<0.}
\]
The boundary term in NS-69 vanishes because the witness is supported away from both boundary spheres. Thus its C19-invariant degree-two zero-Floquet pressure source has a nonzero mean, and no purely periodic (Q_{20}) solves the pressure ODE for this model.

## 4. Interpretation for the blow-up programme

This construction strengthens NS-69 in a symmetry class relevant to the proposed 19-fold profile:

- It uses the first non-automatic harmonic degree, \(\ell=2\), not a degree-three mode outside the C19 fixed subspace.
- Its stress is invariant under every rotation about the symmetry axis, hence under C19 and the half-turn.
- It uses a cross term between a degree-minus-one leading field and a degree-minus-two correction, giving the exact degree-minus-three stress required by the \(\ell=2\) resonance.
- It proves that incompressibility, C19 symmetry and the resonant scaling do not by themselves force the moment to vanish.

**Important limitation:** the tiled fields are an auxiliary asymptotic model, not a Navier–Stokes solution. The construction does not show that the Alpöge–Buckmaster profile has a degree-minus-two correction or a nonzero (M_{20}). Other profile terms, time-Floquet components, pressure normalization and core/outer matching may change the actual coefficient.

The concrete candidate-profile obligation is now sharper: extract the C19-invariant degree-two stress coefficient and certify
\[
A_v-A_h=0
\]
at the relevant asymptotic order, or account rigorously for the resulting logarithmic pressure resonance. If this moment vanishes, continue to the next invariant resonant order.

## 5. Validation and next steps

The accompanying checker verifies the harmonic/Hessian, the C19 fixed-mode structure, the stream-function divergence identity, the anisotropic stress contraction, the exact radial integral coefficient, and the \(\ell=2\) resonance exponents using rational arithmetic.

This is an exact compatibility obstruction for an admissible model cross-stress. It is not a profile construction, a global nonexistence theorem, or a finite-time blow-up proof.
