# Residual-aware enstrophy identity for approximate DSS profiles

**Date:** 2026-12-05

**Status:** exact conditional identity and a posteriori necessary condition; not a profile construction or blow-up theorem.
**Target:** unforced 3D Navier–Stokes backward self-similar profile equation.

## 1. Why a residual-aware identity is needed

Numerical profile searches and computer-assisted constructions generally begin with an approximate profile. Testing only the pointwise residual can hide whether the approximation satisfies the integrated enstrophy balance: a small residual in a weak norm may still have a significant pairing with the high-frequency quantity \(-\Delta W\). This note records the exact residual term and the norm needed to control it.

Let
\[
\mathcal L(W,q)=\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q.
\]
Assume
\[
\mathcal L(W,q)=R,\qquad \nabla\cdot W=0,
\]
where \(R\) is the (velocity-equation) residual. Assume \(W,q,R\) are smooth, \(W\) is periodic in similarity time with period \(S\), and spatial decay is sufficient for the integrations by parts below. These are hypotheses for the identity.

## 2. Exact gradient-enstrophy identity with residual

Pair \(\mathcal L(W,q)=R\) with \(-\Delta W\) in spatial \(L^2\). The time, viscosity, pressure, and similarity-drift terms are exactly as in the zero-residual calculation. Define
\[
G(s)=\|\nabla W(s)\|_2^2,\quad
D(s)=\|\Delta W(s)\|_2^2,
\]
and
\[
N(W(s))=\int (W\cdot\nabla)W\cdot(-\Delta W)\,dy.
\]
Then
\[
\boxed{\tfrac12G'(s)+\nu D(s)+N(W(s))+\tfrac14G(s)
=\langle R(s),-\Delta W(s)\rangle.}
\]
The pressure term vanishes because \(\nabla\cdot\Delta W=0\). No solenoidal assumption on \(R\) is needed for this pairing, since \(-\Delta W\) is divergence-free.

Integrating over one similarity period cancels \(G'\) and gives
\[
\boxed{\operatorname{avg}_s N(W)
=-\nu\operatorname{avg}_sD-\tfrac14\operatorname{avg}_sG
+\operatorname{avg}_s\langle R,-\Delta W\rangle.}
\]
Here \(\operatorname{avg}_s F=S^{-1}\int_0^S F(s)\,ds\).

## 3. A posteriori residual bound

Cauchy–Schwarz in space-time yields
\[
\left|\operatorname{avg}_s\langle R,-\Delta W\rangle\right|
\leq \big(\operatorname{avg}_s\|R\|_2^2\big)^{1/2}
     \big(\operatorname{avg}_s\|\Delta W\|_2^2\big)^{1/2}.
\]
Writing \(\varepsilon_R=(\operatorname{avg}_s\|R\|_2^2)^{1/2}\) and
\(D_2=(\operatorname{avg}_s\|\Delta W\|_2^2)^{1/2}\), every such approximate periodic profile must satisfy
\[
\boxed{\operatorname{avg}_s[-N(W)]
\geq \nu D_2^2+\tfrac14\operatorname{avg}_sG-\varepsilon_R D_2.}
\]
This is useful only when the residual is measured in the stated \(L_s^2L_y^2\) norm (or a rigorously stronger norm that controls it). A pointwise residual sampled on a grid is not an outward-rounded bound for this quantity.

## 4. Pointwise-in-time diagnostic

At any similarity time \(s_*\) where \(G\) attains its maximum over a smooth period, \(G'(s_*)=0\). Hence
\[
\nu D(s_*)+\tfrac14G(s_*)+N(W(s_*))
=\langle R(s_*),-\Delta W(s_*)\rangle.
\]
If a rigorous bound \(\|R(s_*)\|_2\leq\varepsilon_*(s_*)\) is available, then
\[
\nu D(s_*)+\tfrac14G(s_*)
\leq |N(W(s_*))|+\varepsilon_*(s_*)D(s_*)^{1/2}.
\]
The period-averaged estimate is generally more robust because it does not require locating the exact maximum time numerically.

## 5. Certificate and numerical-search protocol

For a proposed approximate profile, report independently:

1. An outward-rounded enclosure of \(\varepsilon_R^2=S^{-1}\int_0^S\int|R|^2\,dy\,ds\).
2. An enclosure of \(S^{-1}\int_0^S\|\Delta W\|_2^2\,ds\).
3. Enclosures of the mean enstrophy and nonlinear stretching, computed both from the gradient-cubic and vorticity-stretching formulas.
4. The residual-pairing enclosure itself, compared against the Cauchy–Schwarz upper bound.
5. Period-closure and spatial-tail error bounds sufficient to justify the integrations by parts.

A residual measured only in \(L^2_sL^2_y\) is appropriate for the right-hand side only if the corresponding \(\Delta W\) norm is also controlled. If the certificate supplies a different residual norm, derive the embedding or dual pairing explicitly rather than silently substituting norms.

## 6. Scope limitations

This identity does not show that an exact periodic profile exists, that an approximate profile can be corrected to one, or that a profile generates a solution from smooth finite-energy initial data. It does not verify any unavailable certificate. It is an exact accounting identity and a falsifiable error budget for approximate-profile computations, not a proof of blow-up or global regularity.
