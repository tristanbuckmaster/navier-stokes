# Degree-minus-one angular moment identities: pressure mean and force channel

**Date:** 2026-12-07 UTC  
**Status:** exact necessary identities for a smooth homogeneous degree-minus-one exterior solution; not an existence result or a blow-up theorem.

## 1. Setting

Let, on \(\mathbb R^3\setminus\{0\}\),
\[
U(r,\theta)=r^{-1}A(\theta),\qquad
P(r,\theta)=r^{-2}q(\theta),
\]
where \(A=a\theta+B\), \(B\cdot\theta=0\), and \(A,q\) are smooth on \(S^2\). Assume the stationary unforced profile equation
\[
\frac12(U+y\cdot\nabla U)+(U\cdot\nabla)U+\nabla P=\nu\Delta U,
\qquad \nabla\cdot U=0.
\]
The degree-minus-one dilation term vanishes. The exact angular system is
\[
D_BA-aA-2q\theta+\nabla_Sq=\nu\Delta_SA,
\qquad \operatorname{div}_S B=0. \tag{1}
\]

All integrals below are over the unit sphere with its standard area measure.

## 2. Vector moment: the convective flux has zero spherical mean

Integrate (1) componentwise. Since \(\operatorname{div}_S B=0\),
\[
\int_{S^2}D_BA\,dS=0.
\]
For the embedded tangential gradient,
\[
\int_{S^2}\nabla_Sq\,dS=2\int_{S^2}q\theta\,dS,
\]
because \(\Delta_S\theta=-2\theta\). Also
\[
\int_{S^2}\Delta_SA\,dS=0
\]
componentwise. The pressure terms therefore cancel, leaving
\[
\boxed{\int_{S^2}a(\theta)A(\theta)\,dS=0.} \tag{2}
\]

This is a vector identity. It says that the degree-minus-one angular equation forces the net convective momentum flux to vanish. It does **not** say that the full stress flux vanishes.

For the stationary stress tensor
\[
\mathsf T=U\otimes U+PI-\nu\nabla U,
\]
with \((\nabla U)_{ij}=\partial_jU_i\), the exterior spherical flux is
\[
\mathcal F
=\int_{S^2}\big(aA+q\theta+\nu A\big)\,dS.
\]
Using (2),
\[
\boxed{\mathcal F=\int_{S^2}(q\theta+\nu A)\,dS.} \tag{3}
\]
Thus any nonzero Landau point-force defect in this homogeneous class is carried entirely by the pressure and viscous traction channels after angular integration; it cannot be attributed to a nonzero net convective vector flux.

## 3. Scalar moment: an exact formula for the mean pressure

Take the Euclidean dot product of (1) with \(\theta\), then integrate.

First,
\[
\theta\cdot D_BA
=B\cdot\nabla_S a-|B|^2,
\]
so its integral is \(-\int|B|^2\), using \(\operatorname{div}_SB=0\).

Next,
\[
\theta\cdot(aA)=a^2,\qquad
\theta\cdot\nabla_Sq=0.
\]
Finally, self-adjointness of \(\Delta_S\) and \(\Delta_S\theta=-2\theta\) give
\[
\int_{S^2}\theta\cdot\Delta_SA\,dS
=-2\int_{S^2}a\,dS.
\]
Consequently,
\[
-\int|B|^2-\int a^2-2\int q
=-2\nu\int a,
\]
and hence
\[
\boxed{
\int_{S^2}q\,dS
=\nu\int_{S^2}a\,dS
-\frac12\int_{S^2}|A|^2\,dS.
} \tag{4}
\]

The identity is insensitive to adding an admissible degree-minus-two harmonic pressure mode \(c\cdot\theta\), whose spherical mean is zero. It does depend on the pressure having the stated homogeneous degree and on the smooth angular integrations being justified.

## 4. Interpretation and use

Equations (2)–(4) add two independent global moment constraints to the pointwise angular system:

- (2) removes the integrated convective contribution from the degree-minus-one stress flux.
- (3) identifies the remaining point-force channel as pressure plus viscosity.
- (4) fixes the scalar mean of the homogeneous pressure from the radial velocity component and total angular amplitude.

These identities sharpen the global matching problem. A smooth entire unforced profile cannot carry a nonzero limiting stress flux through large spheres: its full stress flux must be zero. Therefore a candidate exterior angular mode must have its pressure-viscous flux canceled by the core and by any non-homogeneous correction. The identities do not show that this cancellation is impossible.

## 5. Proof boundary

**Proved:** (2), (3), and (4), conditional only on a smooth solution of the homogeneous angular system (1). The proof uses integration by parts on the compact sphere and the eigenvalue identity \(\Delta_S\theta=-2\theta\).

**Not proved:** existence of a nonzero global profile; compatibility of a Landau tail with a smooth core; existence of a DSS solution; finite-time blow-up; or global regularity.

## 6. Next decisive checks

1. Evaluate (2)–(4) directly on the explicit Landau angular family, with one fixed pressure and force normalization, to confirm the pressure-viscous decomposition of its point-force coefficient.
2. Derive the corresponding phase-averaged identities for rotation-twisted DSS profiles; retain the time derivative and the action of the monodromy.
3. Prove convergence of the actual profile's stress flux to the homogeneous angular flux. The energy-class bounds \(U\in L^6\), \(\nabla U\in L^2\) alone do not supply this trace convergence.
4. Match the resulting flux against the regular core, rather than trying to exclude the angular Landau mode in isolation.
5. Keep all conclusions conditional until the profile, pressure normalization, and remainder estimates are verified.

