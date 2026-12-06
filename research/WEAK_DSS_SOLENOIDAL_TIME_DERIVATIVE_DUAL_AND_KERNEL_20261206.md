# Weak DSS: direct solenoidal time-derivative estimate and its local kernel

**Date:** 2026-12-06  
**Publication:** committed directly to `main` (2026-12-06); this note is a follow-on to the separate review branch.  
**Status:** conditional functional estimate directly from the formal weak predicate; compactness bridge remains open.

## 1. Test-space definition

Fix (R>0). Let
[
\mathcal V_R=\overline{\{\psi\in C_c^\infty(B_R;\mathbb R^3):
\nabla\cdot\psi=0\}}^{\,H^2_0(B_R)}.
]
The corresponding dual norm is
[
\|F\|_{\mathcal V_R'}=
\sup_{\psi\in\mathcal V_R,\ \|\psi\|_{H^2_0}\le1}
|\langle F,\psi\rangle|.
]
This is a solenoidal dual norm, not the full vector (H^{-2}(B_R)) norm.

## 2. Time derivative estimate from the exact weak integrand

Assume the formal predicate's weak identity and its uniform bounds
[
\sup_s\|W(s)\|_6\le M_6,\qquad
\sup_s\|G(s)\|_2\le M_G.
]
For any (eta\in C_c^\infty(I)) and (psi\in C_c^\infty(B_R)) with (
abla\cdot\psi=0), take
(phi(s,y)=\eta(s)\psi(y)) in the exact space-time weak identity. The definition
[
- W\cdot\partial_s\phi-W\cdot\phi
-\tfrac12 W\cdot\nabla\phi
+G:\nabla\phi-\sum_i W_iW\cdot\partial_i\phi
]
then gives the scalar distributional identity
[
\frac{d}{ds}\int_{B_R}W(s,y)\cdot\psi(y)\,dy
= -\mathcal A_s(\psi),
]
where
[
\mathcal A_s(\psi)=
-\int W\cdot\psi
-\tfrac12\int W\cdot(y\cdot\nabla)\psi
+\int G:\nabla\psi
-\sum_i\int W_i W\cdot\partial_i\psi.
]
All integrals are over (B_R).

Since (H^2(B_R)\hookrightarrow W^{1,6}(B_R)\hookrightarrow W^{1,2}(B_R)), finite measure and Hölder give
[
|\mathcal A_s(\psi)|
\le C_R\big(M_6+M_6^2+M_G\big)
\|\psi\|_{H^2_0(B_R)}.
]
In particular, (W\) has a distributional time derivative bounded in (L^\infty(I;\mathcal V_R')), with
[
\|\partial_sW\|_{L^\infty(I;\mathcal V_R')}
\le C_R(M_6+M_6^2+M_G).
\tag{2.1}
]
No pressure is introduced. The second-derivative field (H) is not needed for this estimate; the weak gradient (G) suffices.

The extension from smooth solenoidal tests to (mathcal V_R) follows by density and the displayed uniform bound. The distributional time identity is established directly by separated tests (eta(s)\psi(y)); it does not require selecting a common exceptional-time set for every spatial test.

## 3. Why this is not yet a local Aubin–Lions theorem

The embedding
[
H^1(B_R;\mathbb R^3)\Subset L^2(B_R;\mathbb R^3)
]
is compact, but the map from local (L^2) fields into (mathcal V_R') is not injective on arbitrary divergence-free fields. For example, a nonzero constant vector field on (B_R) is divergence-free and pairs to zero with every compactly supported divergence-free test:
[
\int_{B_R}c\cdot\psi=0.
]
Indeed such a test has zero spatial mean (componentwise, by integration by parts/curl representation). More generally, local gradient/harmonic components lie in the annihilator of solenoidal tests.

Therefore one cannot apply the standard Aubin–Lions theorem to
(H^1(B_R)\Subset L^2(B_R)\hookrightarrow\mathcal V_R')
as though the last arrow were injective. The local solenoidal derivative estimate controls only the quotient seen by solenoidal tests.

## 4. Required completion routes

A valid compactness argument must add one of:

1. A global pressure/de Rham reconstruction plus a gauge and harmonic-gradient exclusion, yielding a full local negative-Sobolev bound.
2. A solenoidal compactness theorem with a correctly defined quotient space and an additional control of the invisible harmonic component.
3. A nested-ball localization using a bounded divergence correction (e.g. Bogovskiĭ) and explicit control of the resulting boundary/annular terms.

Any such result must be uniform over the actual Galerkin sequence. A fixed-cylinder nontriviality witness remains necessary to prevent spatial escape.

## 5. Scope

Equation (2.1) is a genuine consequence of the formal pressure-free weak predicate, under its stated (L^6) and gradient bounds. It is stronger than merely assuming a time derivative bound in a compactness package, but weaker than the full (H^{-2}) estimate required by the naïve local Aubin–Lions triple.

It proves neither existence of a nonzero weak DSS profile nor a blow-up theorem. The next decisive task is to prove one of the three compactness bridges in Section 4, including its kernel treatment and uniform approximation passage.
