# Degree -1 angular stress-flux identity on S^2

**Task:** NS-90-S3 — **Base commit:** 9a26de176d02084333c592380456c6b23a6eb36d
**Status:** exact conditional identity for smooth homogeneous exterior fields; no blow-up theorem.

## 1. Setup and sign convention

Let n=x/|x|, r=|x|, and let
\[
U(x)=r^{-1}A(n),\qquad P(x)=r^{-2}q(n),\qquad
A(n)=a(n)n+b(n),\quad b(n)\cdot n=0.
\]
Assume A and q are smooth on S^2 and U is divergence-free. The spherical divergence constraint is
\[
a+\operatorname{div}_{S^2}b=0.
\]
Use the steady equation convention
\[
(U\cdot\nabla)U+\nabla P=\nu\Delta U.
\]
Then \(\operatorname{div}\mathsf T=0\) away from the origin for
\[
\mathsf T=U\otimes U+PI-\nu(\nabla U+\nabla U^T).
\]

## 2. Exact traction formula

For a tangent vector v on S^2, define D_S A(v)=D_v A. Differentiating U=r^-1 A(n) gives
\[
\nabla U=r^{-2}(D_SA\,P_T-A\otimes n),\quad P_T=I-n\otimes n.
\]
The identities
\[
(\nabla U)n=-r^{-2}A,\qquad
(\nabla U)^Tn=r^{-2}(\nabla_Sa-b-an)
\]
follow by testing the transpose against tangent vectors and using
\(D_v(A\cdot n)=D_va\) and \(D_vn=v\). Hence
\[
-\nu(\nabla U+\nabla U^T)n
=\nu r^{-2}(2b+2an-\nabla_Sa).
\]
The nonlinear and pressure traction is
\[
(U\otimes U+PI)n=r^{-2}(aA+qn).
\]

The vector-valued spherical integration-by-parts identity is
\[
\int_{S^2}\nabla_Sa\,d\omega=2\int_{S^2}a n\,d\omega.
\]
Indeed, for each constant vector c, c·grad_S a is the pairing of grad_S a with the tangent projection of c; that projection has spherical divergence -2c·n. Integrating by parts gives the identity componentwise.

Therefore the radius-independent stress flux is exactly
\[
\boxed{
\mathcal F=\int_{|x|=r}\mathsf Tn\,dS
=\int_{S^2}\big(aA+qn+2\nu b\big)\,d\omega.
}
\tag{1}
\]
All powers of r cancel. Moreover, div_S b=-a implies componentwise \(\int_{S^2}b_i=\int_{S^2}b\cdot\nabla_S n_i=-\int_{S^2}n_i\operatorname{div}_Sb=\int_{S^2}a n_i\). Thus \(\int A=2\int b\), and (1) is exactly equivalent after integration to the nonsymmetric-stress formula \(\mathcal F=\int_{S^2}(aA+qn+\nu A)\,d\omega\). This reconciles the symmetric Newtonian stress used here with the equally valid conservative tensor \(U\otimes U+PI-\nu\nabla U\). The formula is valid for any smooth degree -1 divergence-free exterior field; it does not require axisymmetry or a particular DSS phase.

## 3. Consequences for matching

For a globally smooth *steady* force-free extension satisfying the same steady momentum equation in the interior, the full stress flux through the matching sphere is zero by the divergence theorem. To infer \(\mathcal F=0\) for an *asymptotic leading tail*, one must additionally prove that the stress-flux contribution of the remainder tends to zero on the matching spheres. Without that remainder estimate, only the full-field flux vanishes; the leading homogeneous coefficient may have a nonzero flux balanced by subleading terms. For an exact homogeneous exterior field, a nonzero \(\mathcal F\) is precisely the point-force defect in its distributional extension across the origin. Equation (1) separates the tail flux into:
- convective contribution \(\int aA\);
- pressure contribution \(\int qn\);
- viscous contribution \(2\nu\int b\).

This gives an explicit angular solvability condition for the zero-force matching problem. It improves the earlier statement “zero total stress flux” by identifying the exact angular moments that must cancel.

It does **not** show that A=0: pressure and nonlinear moments may cancel the viscous moment. Nor does it classify all zero-flux angular solutions or establish a global profile.

## 4. Exact regression fixture

Take a fixed c in R^3, set \(a(n)=c\cdot n\), \(b=\tfrac12\nabla_Sa=\tfrac12(c-an)\), and \(A=an+b\). Since \(\Delta_{S^2}a=-2a\), this is divergence-free. Using \(\int n_i n_j=\tfrac{4\pi}{3}\delta_{ij}\):
\[
\int b\,d\omega=\tfrac{4\pi}{3}c,\quad
\int an\,d\omega=\tfrac{4\pi}{3}c,\quad
\int\nabla_Sa\,d\omega=\tfrac{8\pi}{3}c.
\]
The direct integrated viscous traction is
\[
\nu\int(2b+2an-\nabla_Sa)\,d\omega
=\tfrac{8\pi\nu}{3}c
=2\nu\int b\,d\omega,
\]
as required. The accompanying exact-rational checker verifies the coefficient identity.

## 5. Scope and next obligations

- **Established here:** the spherical divergence constraint, traction decomposition, and exact flux formula (1).
- **Validated:** exact l=1 regression fixture by rational coefficient arithmetic.
- **Not established:** existence/nonexistence of nontrivial zero-flux angular solutions, matching to a smooth interior, phase-uniform DSS limits, or finite-time blow-up.
- **Next:** combine (1) with the angular steady profile system and classify its zero-flux kernel modulo pressure gauge and rotational symmetries. For DSS profiles, derive a uniform-in-phase remainder estimate before passing any R-to-infinity limit through a similarity-time average.

Evidence label: **R1** (derived identity) plus exact algebraic regression; not R2 independent review.
