# Fourier identities and the missing coercive step in the strain hierarchy

**Date:** 2026-12-05  
**Status:** exact identities for divergence-free fields; no global Poincare inequality on R^3.

## 1. Exact homogeneous identities

Let W be a sufficiently regular divergence-free vector field on R^3 with the indicated derivatives in L2. In Fourier variables, xi dot W-hat(xi)=0. Hence

\[
|\xi\times\widehat W(\xi)|^2
=|\xi|^2|\widehat W(\xi)|^2.
\]

By Plancherel,

\[
\|\nabla\times W\|_2^2=\|\nabla W\|_2^2.
\]

Applying the same identity after one derivative gives

\[
\|\nabla(\nabla\times W)\|_2^2
=\|\Delta W\|_2^2.
\]

Consequently, for the similarity-periodic quantities used in the strain-excess hierarchy,

\[
B=\overline{\|\nabla W\|_2^2}
=\overline{\|\Omega\|_2^2},
\qquad
A=\overline{\|\Delta W\|_2^2}
=\overline{\|\nabla\Omega\|_2^2}.
\]

These are equalities, not inequalities, and require the divergence-free condition and enough decay/integrability to justify Plancherel.

## 2. Uniform-in-time bounds

With

\[
X_*=\sup_s\|\nabla W(s)\|_2,\qquad
Y_*=\sup_s\|\Delta W(s)\|_2,
\]

the definitions immediately imply

\[
B\le X_*^2,\qquad A\le Y_*^2.
\]

The direction matters: these upper bounds do not provide lower bounds on A or B in terms of X_* and Y_*. Reversing either inequality would be an invalid coercivity step.

## 3. Why there is no automatic Poincare closure on R^3

In Fourier variables, A/B is the ratio

\[
\frac{\int |\xi|^4|\widehat W(\xi)|^2\,d\xi}
     {\int |\xi|^2|\widehat W(\xi)|^2\,d\xi},
\]

when the denominator is nonzero. This is a gradient-energy-weighted mean of |\xi|^2. On R^3 there is no positive lower bound for |\xi| on the support of the Fourier transform. A field can concentrate its Fourier support arbitrarily close to zero while retaining finite homogeneous derivative norms. Therefore no scale-independent inequality A >= c B follows without an additional low-frequency, support, or inhomogeneous norm hypothesis.

A periodic box with its zero mode removed has a Poincare gap, but that is a different domain assumption and must not be imported into the whole-space problem.

## 4. Consequence for the moment hierarchy

The necessary estimate

\[
\frac{(\nu A)^m}{B^{m-1}}
\le C_m X_*^{(4-m)/2}Y_*^{3m/2},
\qquad 2\le m\le4,
\]

combined only with A<=Y_*^2 and B<=X_*^2 does not produce a contradiction: both substitutions are upper bounds on quantities appearing on opposite sides of a ratio. Any proposed elimination of A and B must state an additional justified estimate controlling the low-frequency content or relating A/B to an independently bounded scale.

This identifies a precise gap in attempts to turn the strain-excess hierarchy into a no-profile theorem. It does not rule out a sharper estimate using the profile equation, decay, modulation conditions, or a genuinely available low-frequency constraint.

## 5. Research next step

Derive the low-frequency behavior directly from the self-similar profile equation and its far-field asymptotics. Determine whether those equations imply a quantitative lower bound for A/B, or whether a sequence of admissible profiles can shift derivative energy toward zero frequency while preserving the required decay and nondegeneracy. Keep the whole-space and periodic cases separate.
