# Rotation-twisted DSS degree-minus-one angular moment identities

**Date:** 2026-12-07 UTC  
**Status:** exact necessary identities for a smooth degree-minus-one far-field coefficient satisfying the DSS angular equation; not a global profile or blow-up construction.

## 1. Angular equation with similarity-time dependence

Use backward similarity variables \(s=-\log(T-t)\), \(y=x/\sqrt{T-t}\), and
\[
u(x,t)=(T-t)^{-1/2}U(y,s),\qquad
p(x,t)=(T-t)^{-1}P(y,s).
\]
For an exterior degree-minus-one leading mode
\[
U(r,\theta,s)=r^{-1}A(\theta,s),\qquad
P(r,\theta,s)=r^{-2}q(\theta,s),
\]
write \(A=a\theta+B\), \(B\cdot\theta=0\). The similarity dilation term annihilates this homogeneity, and the exact leading angular equation is
\[
\partial_s A+D_BA-aA-2q\theta+\nabla_Sq
=\nu\Delta_SA,\qquad \operatorname{div}_S B=0. \tag{1}
\]
This is an exact equation for an exact homogeneous exterior mode. For an asymptotic expansion it is only the leading equation after all differentiated remainder terms have been shown to be lower order.

## 2. Vector moment evolution

Define
\[
m(s)=\int_{S^2}A(\theta,s)\,dS,\qquad
c(s)=\int_{S^2}a(\theta,s)A(\theta,s)\,dS.
\]
Integrate (1) componentwise. The identities
\[
\int D_BA=0,\qquad
\int\nabla_Sq=2\int q\theta,\qquad
\int\Delta_SA=0
\]
give the exact relation
\[
\boxed{m'(s)=c(s).} \tag{2}
\]
Thus the stationary cancellation \(\int aA=0\) is not generally valid phase by phase for a time-dependent DSS tail. The correct replacement is that the integrated convective vector flux is the similarity-time derivative of the angular vector mean.

## 3. Scalar pressure-mean evolution

Take the dot product of (1) with \(\theta\) and integrate. As in the stationary calculation,
\[
\int\theta\cdot D_BA=-\int|B|^2,\quad
\theta\cdot(aA)=a^2,\quad
\theta\cdot\nabla_Sq=0,\quad
\int\theta\cdot\Delta_SA=-2\int a.
\]
The time derivative contributes \(\frac{d}{ds}\int a\). Therefore
\[
\boxed{
\int_{S^2}q\,dS
=\nu\int_{S^2}a\,dS
+\frac12\frac{d}{ds}\int_{S^2}a\,dS
-\frac12\int_{S^2}|A|^2\,dS.
} \tag{3}
\]
For a stationary angular mode, (3) reduces to the stationary pressure-mean identity.

## 4. Rotation-twisted discrete self-similarity

Suppose
\[
A(\theta,s+P)=R A(R^{-1}\theta,s),
\]
where \(R\in SO(3)\) is a fixed orthogonal rotation. Then
\[
m(s+P)=R\,m(s).
\]
Integrating (2) over one period yields
\[
\boxed{\int_s^{s+P}c(\tau)\,d\tau=(R-I)m(s).} \tag{4}
\]
Over \(N\) periods,
\[
\boxed{\int_s^{s+NP}c(\tau)\,d\tau=(R^N-I)m(s).} \tag{5}
\]
Since \(R\) is orthogonal, the right side is uniformly bounded by \(2|m(s)|\). Hence the long-time Cesàro mean of \(c\) vanishes:
\[
\boxed{
\lim_{N\to\infty}\frac1{NP}
\int_s^{s+NP}c(\tau)\,d\tau=0.
} \tag{6}
\]
This conclusion does not require \(R\) to have finite order. It is stronger than claiming a zero integral over one DSS period, which is generally false unless \((R-I)m(s)=0\).

The scalar quantities \(\int a\), \(\int q\), and \(\int|A|^2\) are invariant under the rotation twist and are \(P\)-periodic. Integrating (3) over one period therefore gives
\[
\boxed{
\frac1P\int_s^{s+P}\int_{S^2}q\,dS\,d\tau
=
\frac{\nu}{P}\int_s^{s+P}\int_{S^2}a\,dS\,d\tau
-\frac1{2P}\int_s^{s+P}\int_{S^2}|A|^2\,dS\,d\tau.
} \tag{7}
\]
The total derivative in (3) drops out because the scalar radial mean is periodic.

## 5. Interpretation

Equations (2)–(7) correct a common shortcut in rotation-twisted DSS arguments:

- A twisted profile is not necessarily periodic as a vector field in a fixed frame.
- Its vector mean transforms by \(R\), not necessarily by the identity.
- The convective vector moment need not vanish over one period.
- Its long-time Cesàro mean does vanish, because it is a telescoping difference of bounded rotated means.
- The scalar pressure-mean identity does average over one period without a monodromy correction.

These facts are useful for any proposed pressure-dipole or stress-flux matching argument. They do not themselves establish convergence of the actual profile's far-field expansion or of its stress trace.

## 6. Verification

`check_dss_rotation_twisted_degree_minus_one_moments.py` uses exact rational arithmetic to test the telescoping identity and the orthogonal bound \(\|(R^N-I)m\|^2\leq4\|m\|^2\) for a nontrivial rational rotation and 40 period counts. This validates the finite-dimensional monodromy algebra only; the angular PDE identities above are established by the displayed integrations by parts, not by this script.

## 7. Proof boundary and next tasks

**Proved:** the angular moment identities (2)–(7), conditional on the exact smooth homogeneous angular equation and the stated rotation-twisted DSS relation.

**Not proved:** existence of such a coefficient for a global profile; validity of the leading equation for a merely asymptotic tail; stress-flux convergence; smooth core matching; or finite-time blow-up.

Next:
1. Derive the same identities with explicit remainder terms for \(U=r^{-1}A+E\).
2. Find the weakest weighted trace hypotheses that make the remainder contributions vanish.
3. Insert the monodromy-correct vector mean into the full-ball momentum-defect identity.
4. Compare the resulting long-time mean with the Landau pressure-viscous force coefficient.
