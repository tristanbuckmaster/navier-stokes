# Borderline homogeneous pressure-tail dipole: exact angular cutoff functional

**Date:** 2026-12-07
**Status:** exact conditional identity for a homogeneous symmetric stress tail; not a Navier–Stokes profile or blow-up result.

## Setup

Let
\[
T_{ij}(x)=r^{-2}A_{ij}(\omega),\qquad r=|x|,\quad \omega=x/r,
\]
on the annulus containing the transition of a radial cutoff. Assume \(A(\omega)\) is bounded, measurable and symmetric. Let \(\chi\) be smooth, equal to one near zero and zero for sufficiently large argument. For a fixed component \(k\), put
\[
p_{R,k}(x)=x_k\chi(r/R).
\]
The cutoff dipole functional is
\[
I_{R,k}=\int_{\mathbb R^3}T_{ij}(x)\,\partial_i\partial_jp_{R,k}(x)\,dx,
\]
where only the cutoff annulus is used (the Hessian vanishes where \(\chi\) is constant).

## Exact identity

Writing \(\rho=r/R\), direct differentiation gives
\[
\partial_i\partial_jp_{R,k}
=R^{-1}\left[
\delta_{ik}\chi'\omega_j+\delta_{jk}\chi'\omega_i
+\rho\omega_k\chi''\omega_i\omega_j
+\omega_k\chi'(\delta_{ij}-\omega_i\omega_j)
\right].
\]
The factors \(r^{-2}\), \(R^{-1}\), and the volume element \(r^2dr\,d\omega\) cancel their scale powers. Symmetry of \(A\) therefore yields
\[
I_{R,k}=\int_{S^2}\int_0^\infty
\left[
2\chi'(\rho)A_{kj}(\omega)\omega_j
+\rho\chi''(\rho)\omega_k A_{ij}(\omega)\omega_i\omega_j
+\chi'(\rho)\omega_k(\operatorname{tr}A-A_{ij}\omega_i\omega_j)
\right]d\rho\,d\omega.
\]
Since \(\chi'\) is compactly supported and \(\rho\chi'\) vanishes at both endpoints,
\[
\int_0^\infty\chi'(\rho)d\rho=-1,
\qquad
\int_0^\infty\rho\chi''(\rho)d\rho=1.
\]
Consequently
\[
\boxed{
I_{R,k}=\int_{S^2}
\left[-2A_{kj}(\omega)\omega_j
+\omega_k\left(2A_{ij}(\omega)\omega_i\omega_j-\operatorname{tr}A(\omega)\right)
\right]d\omega.
}
\]
This is independent of both \(R\) and the detailed radial cutoff profile. It is generally an order-one boundary functional, not an automatically vanishing error.

## Consequences and falsifiable tests

1. If \(A(-\omega)=A(\omega)\) almost everywhere, the integrand is odd and \(I_{R,k}=0\). In particular, an antipodally even leading stress has exact dipole cancellation.
2. For general \(A\), only its antipodally odd part contributes. The displayed three-component angular functional is the exact obstruction that must be tested.
3. For a leading velocity \(W\sim r^{-1}a(\omega)\), set \(A=a\otimes a\). Do not assume \(A\) is antipodally even unless the candidate profile supplies the needed parity.
4. The result concerns the homogeneous leading stress on the cutoff annulus. A remainder \(o(r^{-2})\) requires its own quantitative estimate; it is not controlled by this identity alone.
5. This is a cutoff dipole pairing, not the complete nonlocal pressure estimate. The canonical Riesz pressure, core contribution, other multipoles, and rotating-Floquet endpoint defect remain separate obligations.

## Navier–Stokes relevance

The calculation sharpens the borderline \(W\otimes W=O(r^{-2})\) issue: radial cutoff dependence is not the obstruction at leading homogeneous order. The obstruction is a specific angular moment of the odd part of the stress. A candidate DSS profile can now be tested against this explicit functional before attempting a pressure-multipole limit.

No profile existence, pressure-tail decay, regularity, or blow-up theorem follows from this identity.

## Specialization to a divergence-free leading velocity

Write a degree-(-1) leading velocity as
\[
W(r,\omega)=r^{-1}a(\omega),\qquad
a=a_r\omega+a_T,\quad a_T\cdot\omega=0.
\]
The leading divergence constraint is
\[
a_r+\operatorname{div}_{S^2}a_T=0.
\]
For \(A=a\otimes a\), one has \(A\omega=a_ra\), \(A_{ij}\omega_i\omega_j=a_r^2\), and \(\operatorname{tr}A=|a|^2\). The angular integrand simplifies pointwise:
\[
-2a_ra+\omega(2a_r^2-|a|^2)
=-2a_ra_T-|a_T|^2\omega.
\]
Therefore
\[
\boxed{I=-\int_{S^2}(2a_ra_T+|a_T|^2\omega)\,d\omega.}
\]
This is a profile-level diagnostic. For pure tangential swirl (\(a_r=0\)), only the first angular moment of \(|a_T|^2\) remains. Antipodally even tangential energy makes that moment vanish; general tangential fields need not have this parity. The divergence constraint alone has not been shown here to force cancellation.

## Exact symmetry cancellation for the actual candidate class

The generic example above does not have the symmetries of the Alpöge–Buckmaster profile. The paper states that the approximate profile is invariant under the rotation by \(2\pi/19\) about \(y_3\) and by \(\pi\) about \(y_1\), and that Theorem 7.1 preserves these symmetries for the exact profile (Remark 7.3; manuscript lines 197–200 in the inspected PDF).

Let \(\mathcal I(A)\) be the vector in the exact cutoff identity. Its definition is rotation-covariant: for \(A_Q(\omega)=Q A(Q^{-1}\omega)Q^T\), change of variables gives \(\mathcal I(A_Q)=Q\mathcal I(A)\). If A is invariant under Q, then \(\mathcal I(A)\) is a fixed vector of Q.

The fixed subspace of the nontrivial rotation by \(2\pi/19\) around \(e_3\) is \(\operatorname{span}(e_3)\). The fixed subspace of the half-turn around \(e_1\), \(\operatorname{diag}(1,-1,-1)\), is \(\operatorname{span}(e_1)\). Their intersection is zero. Therefore the actual profile's leading stress, which inherits both symmetries, satisfies \(\mathcal I(A)=0\) exactly.

**Disposition:** the explicit example proves incompressibility alone does not force dipole cancellation, but the two certified spatial symmetries do force it for the candidate profile. The order-one leading dipole is therefore removed in this symmetry class. The next task is to bound the first nonzero remainder/multipole and the canonical Riesz pressure, including phase dependence; this identity is not a complete pressure estimate.
