# Solenoidal negative-norm derivative estimate and its compactness kernel

**Date:** 2026-12-07  
**Status:** Conditional analytic estimate plus a rigorous obstruction to a tempting compactness inference. This is not a profile-existence or blow-up theorem.

## 1. Setting

On a bounded ball \(B\subset\mathbb R^3\) and bounded time interval \(I\), suppose a divergence-free field satisfies, distributionally against compactly supported divergence-free tests,
\[
\partial_s W+\tfrac12W+\tfrac12(y\cdot\nabla)W
+\operatorname{div}(W\otimes W)=\nu\Delta W-\nabla P,
\qquad \operatorname{div}W=0,
\]
and \(\|W\|_{L^\infty(I;H^1(B))}\le M\).

Let
\[
V_B=\{\phi\in H^2_0(B;\mathbb R^3):\operatorname{div}\phi=0\}.
\]
Then
\[
\|\partial_sW\|_{L^\infty(I;V_B')}
\le C(B,\nu)(M+M^2).
\]

Indeed, pressure vanishes in this dual pairing. The linear terms are bounded by \(CM\|\phi\|_{H^2}\). For the drift use
\[
(y\cdot\nabla)W=\operatorname{div}(y\otimes W)-3W.
\]
For the quadratic term,
\[
|\langle\operatorname{div}(W\otimes W),\phi\rangle|
\le \|W\|_4^2\|\nabla\phi\|_2
\le C_BM^2\|\phi\|_{H^2},
\]
using \(H^1(B)\hookrightarrow L^6(B)\) and interpolation. Finally,
\[
|\langle\Delta W,\phi\rangle|
\le \|\nabla W\|_2\|\nabla\phi\|_2
\le M\|\phi\|_{H^2}.
\]

This is a pressure-free estimate for the derivative **only in the solenoidal dual** \(V_B'\). It is not a full vector-valued \(H^{-2}(B)\) estimate.

## 2. Kernel obstruction: no full-velocity Aubin–Lions conclusion

The space \(V_B\) annihilates gradient fields. In particular, for any scalar function \(c(s)\),
\[
W_n(s,y)=c_n(s)e_1
\]
is divergence-free and uniformly bounded in \(L^\infty_sH^1_y(B)\) when \(\|c_n\|_\infty\) is bounded, but
\[
\|\partial_sW_n\|_{V_B'}=0
\]
for every \(c_n\). For \(\phi\in V_B\),
\[
\int_B e_1\cdot\phi
=\int_B\operatorname{div}(y_1\phi)=0.
\]
Taking \(I=(0,2\pi)\) and \(c_n(s)=\sin(ns)\), the sequence has no strongly convergent subsequence in \(L^2(I;L^2(B))\): distinct sine modes are orthogonal and each has squared time norm \(\pi\). This sequence is a compactness counterexample, not a solution of the similarity PDE.

Therefore the solenoidal-dual derivative bound plus a uniform spatial \(H^1\) bound does **not** imply strong local \(L^2\) compactness of the full velocity. It leaves the time variation of the harmonic-gradient component uncontrolled.

## 3. Correct proof obligation for a DSS profile construction

A valid full-velocity compactness argument must add one of:

1. a full \(L^2_sH^{-2}_{\rm loc}\) bound for \(\partial_sW_n\), derived using a local pressure decomposition that controls its harmonic part and fixes the gauge;
2. independent time-compactness estimates for the harmonic-gradient component in a local Hodge decomposition; or
3. a quotient-state formulation controlling the solenoidal component, together with a separate argument that the limit is nonzero in the physical velocity space.

A nontriviality witness must be attached to the component whose compactness is actually proved. A global nonzero norm alone does not supply a fixed-cylinder witness, and a solenoidal projection witness does not automatically imply a nonzero full velocity limit.

## 4. Consequence

The pressure-free solenoidal-dual estimate is valid and useful, but it does not close the profile compactness step. The explicit oscillatory kernel example falsifies the direct Aubin–Lions inference unless the pressure/harmonic-gradient sector is separately controlled.

Outstanding: formalize the estimate and kernel decomposition in Lean; derive a pressure/harmonic-component bound for the actual weak similarity equation; add a jointly verified local witness to the Galerkin/certificate data; prove existence of a qualifying nontrivial profile. No blow-up theorem is claimed.
