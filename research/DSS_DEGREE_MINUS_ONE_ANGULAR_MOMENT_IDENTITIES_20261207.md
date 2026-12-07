# Corrected degree-minus-one angular moments: solenoidal constraint and pressure mean

**Date:** 2026-12-07 UTC  
**Status:** exact necessary identities for a smooth homogeneous degree-minus-one exterior mode; not an existence result or a blow-up theorem.

## 1. Setting and the essential solenoidal constraint

Let, on \(\mathbb R^3\setminus\{0\}\),
\[
U(r,\theta,s)=r^{-1}A(\theta,s),\qquad
P(r,\theta,s)=r^{-2}q(\theta,s),
\]
where \(A=a\theta+B\), \(B\cdot\theta=0\), and \(A,q\) are smooth on \(S^2\). The spherical divergence is
\[
\operatorname{div}U=r^{-2}(a+\operatorname{div}_S B).
\]
Therefore incompressibility requires
\[
\boxed{\operatorname{div}_S B=-a.} \tag{1}
\]
In particular, \(\int_{S^2}a\,dS=0\). The condition \(\operatorname{div}_S B=0\) is generally wrong when the radial component \(a\) is nonzero; it removes the poloidal sector and invalidates the identities that depend on it.

For the backward self-similar profile equation, the exact angular equation for an exact homogeneous degree-minus-one mode is
\[
\partial_s A+D_BA-aA-2q\theta+\nabla_Sq
=\nu\Delta_SA,\qquad \operatorname{div}_SB=-a. \tag{2}
\]
For a merely asymptotic tail this is only the leading equation after all differentiated remainder terms have been controlled.

## 2. Vector mean is conserved; convective flux is not forced to vanish

Define
\[
m(s)=\int_{S^2}A(\theta,s)\,dS.
\]
Using (1) and integration by parts,
\[
\int_{S^2}D_BA\,dS
=-\int_{S^2}A\,\operatorname{div}_SB\,dS
=\int_{S^2}aA\,dS.
\]
Thus the integrated nonlinear angular term cancels:
\[
\int_{S^2}(D_BA-aA)\,dS=0.
\]
Also
\[
\int_{S^2}\nabla_Sq\,dS=2\int_{S^2}q\theta\,dS,
\qquad
\int_{S^2}\Delta_SA\,dS=0.
\]
Integrating (2) componentwise therefore gives
\[
\boxed{m'(s)=0.} \tag{3}
\]

This is the correct vector moment law. It does **not** imply
\(\int aA=0\): rather, \(\int D_BA=\int aA\). The degree-minus-one convective stress flux may remain nonzero and must be retained in any force-matching calculation.

For the stationary stress tensor
\[
\mathsf T=U\otimes U+PI-\nu\nabla U,
\qquad (\nabla U)_{ij}=\partial_jU_i,
\]
the exterior spherical flux is
\[
\mathcal F
=\int_{S^2}\big(aA+q\theta+\nu A\big)\,dS. \tag{4}
\]
No term in (4) may be dropped using (3). For a smooth entire stationary solution, the full flux must vanish; for a punctured homogeneous solution it is the point-force defect.

## 3. Scalar pressure-mean identity

Take the Euclidean dot product of (2) with \(\theta\), then integrate. Since
\[
\theta\cdot D_BA=B\cdot\nabla_Sa-|B|^2,
\]
and \(\operatorname{div}_SB=-a\),
\[
\int_{S^2}\theta\cdot D_BA\,dS
=-\int a\,\operatorname{div}_SB-\int|B|^2
=\int a^2-\int|B|^2.
\]
The term \(-aA\cdot\theta=-a^2\) cancels the first contribution, leaving \(-\int|B|^2\). Moreover,
\[
\theta\cdot\nabla_Sq=0,\qquad
\int\theta\cdot\Delta_SA=-2\int a=0,
\]
and \(\int a=0\) also makes the integrated time derivative \(\frac{d}{ds}\int a\) vanish. Equation (2) therefore yields
\[
\boxed{
\int_{S^2}q(\theta,s)\,dS
=-\frac12\int_{S^2}|B(\theta,s)|^2\,dS.
} \tag{5}
\]
This holds phase by phase for an exact smooth homogeneous degree-minus-one angular solution, including a time-dependent one. The pressure mean is nonpositive and is fixed by the tangential velocity energy.

## 4. Rotation-twisted DSS consequence

Suppose
\[
A(\theta,s+P)=R A(R^{-1}\theta,s),
\]
where \(R\in SO(3)\). Then (3) says \(m(s)\) is constant, while the twist says \(m(s+P)=Rm(s)\). Hence
\[
\boxed{Rm=m.} \tag{6}
\]
For a nontrivial rotation in three dimensions, the constant angular vector mean must lie on its rotation axis. If the symmetry group contains rotations about two nonparallel axes, then \(m=0\).

The scalar pressure mean (5) is rotation invariant and is \(P\)-periodic. No telescoping identity for the convective moment \(\int aA\) follows from (3); it is not the derivative of \(m\).

## 5. Interpretation and proof boundary

**Proved:** (1), (3), (5), and (6), conditional on the exact smooth homogeneous angular equation and the stated rotation-twisted symmetry. The proof uses spherical divergence, integration by parts, and \(\Delta_S\theta=-2\theta\).

**Not proved:** existence of a nonzero angular solution; compatibility with a smooth global core; stress-flux convergence for a merely asymptotic tail; a DSS profile; or finite-time blow-up.

The full force-matching target remains (4). A global unforced profile must match its exterior convective, pressure, and viscous contributions to a zero full stress flux. The pressure-mean constraint (5) is an additional scalar restriction, but it does not determine the vector force coefficient.

## 6. Next decisive checks

1. Evaluate (3)–(5) on the explicit Landau angular family with a fixed pressure and force normalization.
2. Compute the vector stress flux (4) without discarding the convective term.
3. For an asymptotic tail \(U=r^{-1}A+E\), derive explicit remainder bounds sufficient to pass the stress trace to the limit.
4. Use the rotation-axis restriction (6) only when the exact group action on velocity and pressure has been verified.
5. Keep the stationary homogeneous identities separate from time-periodic or merely asymptotic DSS claims until the remainder and time-dependence estimates are proved.
