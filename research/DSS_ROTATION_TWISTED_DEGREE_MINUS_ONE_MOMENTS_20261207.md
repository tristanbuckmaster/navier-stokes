# Corrected rotation-twisted DSS moments for a degree-minus-one tail

**Date:** 2026-12-07 UTC  
**Status:** exact necessary identities for a smooth homogeneous degree-minus-one angular mode; not a global profile or blow-up construction.

## 1. Angular equation and solenoidal constraint

For
\[
U(r,\theta,s)=r^{-1}A(\theta,s),\qquad
P(r,\theta,s)=r^{-2}q(\theta,s),\qquad A=a\theta+B,
\]
the backward self-similar equation reduces, for an exact homogeneous mode, to
\[
\partial_s A+D_BA-aA-2q\theta+\nabla_Sq
=\nu\Delta_SA. \tag{1}
\]
Incompressibility is
\[
\boxed{\operatorname{div}_S B=-a,} \tag{2}
\]
not \(\operatorname{div}_SB=0\). In particular \(\int_{S^2}a=0\).

## 2. Conserved vector mean

Let \(m(s)=\int_{S^2}A(\theta,s)\,dS\). From (2),
\[
\int_{S^2}D_BA\,dS
=-\int_{S^2}A\,\operatorname{div}_SB\,dS
=\int_{S^2}aA\,dS.
\]
Thus \(\int(D_BA-aA)=0\). The pressure-gradient terms cancel after integration, and the componentwise spherical Laplacian has zero integral. Integrating (1) gives
\[
\boxed{m'(s)=0.} \tag{3}
\]
This does not imply that the convective stress moment \(\int aA\) vanishes. It only states that the integrated convective term \(D_BA-aA\) vanishes.

## 3. Pressure mean

Taking the dot product of (1) with \(\theta\) and integrating gives
\[
\int\theta\cdot D_BA
=\int a^2-\int|B|^2,
\]
because \(\operatorname{div}_SB=-a\). The \(a^2\) term cancels the radial part of \(-aA\); also \(\int a=0\), \(\theta\cdot\nabla_Sq=0\), and \(\int\theta\cdot\Delta_SA=-2\int a=0\). Therefore
\[
\boxed{\int_{S^2}q(\theta,s)\,dS
=-\frac12\int_{S^2}|B(\theta,s)|^2\,dS.} \tag{4}
\]
The pressure mean is phasewise nonpositive and fixed by the tangential velocity energy.

## 4. Rotation-twisted discrete self-similarity

Assume
\[
A(\theta,s+P)=R A(R^{-1}\theta,s),\qquad R\in SO(3).
\]
Then \(m(s+P)=Rm(s)\). Since (3) makes \(m(s)\) constant,
\[
\boxed{Rm=m.} \tag{5}
\]
Thus the angular vector mean must lie in the fixed subspace of the monodromy. For a nontrivial three-dimensional rotation it lies on the rotation axis. If the exact symmetry group contains rotations about two nonparallel axes, the vector mean must vanish.

The scalar pressure mean in (4) is rotation invariant and periodic in \(s\). There is no justified telescoping formula for \(\int aA\); that convective stress moment remains a separate quantity.

## 5. Force-matching implication

The degree-minus-one stationary stress flux is
\[
\mathcal F=\int_{S^2}(aA+q\theta+\nu A)\,dS.
\]
The corrected identities do not eliminate its convective term. They constrain the angular vector mean and the scalar pressure mean, while the full vector flux must still be matched to the regular core. A smooth entire unforced stationary profile requires zero full stress flux; a punctured Landau profile can carry a nonzero point-force defect.

## 6. Proof boundary

**Proved:** (2)–(5), conditional on the exact smooth homogeneous angular equation and the rotation-twisted symmetry.

**Not proved:** existence of a nonzero global profile; convergence of the stress flux for an asymptotic tail; smooth core matching; or finite-time blow-up.

For a merely asymptotic expansion \(U=r^{-1}A+E\), the leading angular equation and all integrated identities require differentiated remainder estimates. The energy-class information \(U\in L^6\), \(\nabla U\in L^2\) alone does not supply the required weighted stress trace.

Next:
1. Evaluate the corrected moments on the explicit Landau angular family.
2. Derive the phase-dependent remainder terms for \(U=r^{-1}A+E\).
3. Determine whether the actual symmetry group forces the conserved vector mean to vanish.
4. Compute the full vector stress flux, retaining all three channels.
