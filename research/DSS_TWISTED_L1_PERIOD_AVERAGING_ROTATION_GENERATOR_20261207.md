# Rotation-twisted DSS degree-one averaging: the missing generator term

Date: 2026-12-07
Status: exact conditional coefficient identity; no DSS profile construction and no blow-up theorem.

## 1. Setup

Consider the similarity-profile equation
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(W+y\cdot\nabla W)+\nabla q=0,
\qquad \nabla\cdot W=0.
\]
Assume a rotation-twisted period relation
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in SO(3),
\]
and choose a real skew-symmetric logarithm \(\Omega\) with
\(Q=e^{P\Omega}\). This logarithm assumption is explicit; it is not automatic for every parametrization of a twisted orbit.

For the degree-one poloidal radial coefficient, use a vector
\(F(s,r)\in\mathbb R^3\):
\[
W_{1p,r}(s,r,\omega)=F(s,r)\cdot\omega,
\]
with tangential coefficient determined by incompressibility,
\[
G(s,r)=F(s,r)+\tfrac r2\partial_rF(s,r).
\]
The twist gives
\[
F(s+P,r)=QF(s,r).
\]

Define the co-rotating coefficient
\[
\widetilde F(s,r)=e^{-s\Omega}F(s,r).
\]
Then \(\widetilde F(s+P,r)=\widetilde F(s,r)\), and
\[
e^{-s\Omega}\partial_sF
=\partial_s\widetilde F+\Omega\widetilde F. \tag{1}
\]

The same transformation is applied to the degree-one coefficients of the nonlinear term and pressure gradient. Write these as \(\widetilde N_1\) and \(\partial_r\widetilde q_1\), respectively.

## 2. Exact projected equation

The degree-one poloidal radial projection has the same radial operators as in the untwisted case:
\[
\partial_sF-\nu(F_{rr}+4r^{-1}F_r)
+N_1+\tfrac12(rF)_r+\partial_r q_1=0. \tag{2}
\]
Here all coefficients are vector-valued in the degree-one representation. The pressure coefficient is retained.

Conjugating (2) by \(e^{-s\Omega}\), which is independent of \(r\), gives
\[
\partial_s\widetilde F+\Omega\widetilde F
-\nu(\widetilde F_{rr}+4r^{-1}\widetilde F_r)
+\widetilde N_1
+\tfrac12(r\widetilde F)_r
+\partial_r\widetilde q_1=0. \tag{3}
\]

Averaging over one period eliminates only
\(\overline{\partial_s\widetilde F}=0\). Thus
\[
\boxed{
\Omega\overline{\widetilde F}
-\nu(\overline{\widetilde F}_{rr}
+4r^{-1}\overline{\widetilde F}_r)
+\overline{\widetilde N}_1
+\tfrac12(r\overline{\widetilde F})_r
+\partial_r\overline{\widetilde q}_1=0.
} \tag{4}
\]
Equivalently,
\[
\boxed{
(r\overline{\widetilde F})_r
=2\nu(\overline{\widetilde F}_{rr}
+4r^{-1}\overline{\widetilde F}_r)
-2(\overline{\widetilde N}_1
+\partial_r\overline{\widetilde q}_1
+\Omega\overline{\widetilde F}).
} \tag{5}
\]

The rotation-generator contribution has the same coefficient and sign as the other terms in (3); it is not a pressure gauge term and cannot be discarded.

## 3. Momentum-defect consequence

For the degree-one poloidal full-ball defect, with the same normalization as the untwisted calculation,
\[
\overline{\widetilde M}^{(1p)}_R
=-\frac{2\pi}{3}R^3
(R\overline{\widetilde F}(R))_r.
\]
Substitution of (5) yields
\[
\boxed{
\overline{\widetilde M}^{(1p)}_R
=-\frac{4\pi\nu}{3}R^3
(\overline{\widetilde F}_{rr}
+4R^{-1}\overline{\widetilde F}_r)
+\frac{4\pi}{3}R^3
(\overline{\widetilde N}_1
+\partial_r\overline{\widetilde q}_1
+\Omega\overline{\widetilde F}).
} \tag{6}
\]
Thus the borderline \(R^{-3}\) coefficient includes the rotation term
\(\Omega\overline{\widetilde F}\). Omitting it can change the limiting defect.

## 4. Consistency checks and limits

- If \(Q=I\) and the chosen logarithm is \(\Omega=0\), (4)–(6) reduce to the ordinary-periodic identities.
- If \(\Omega\ne0\), skew-symmetry implies
  \(v\cdot\Omega v=0\), but this does **not** imply
  \(\Omega v=0\). The vector contribution can be nonzero even though its scalar pairing with the same vector vanishes.
- A nontrivial rotation fixes its axis. A constant vector invariant under \(Q\) lies on that axis; this does not force the entire degree-one coefficient to vanish.
- If no single real logarithm is selected, the same calculation can be formulated using a Floquet frame on one period, with its connection term retained.

## 5. Proof boundary

**Proved:** the co-rotating derivative identity (1), the transformed projected equation (3), the period average (4), and the momentum-defect substitution (6), conditional on the stated smoothness, mode projection, twist law, and logarithm.

**Not proved:** existence of a twisted DSS profile, decay of its nonlinear or pressure coefficients, convergence of the defect as \(R\to\infty\), compatibility with a smooth finite-energy core, or finite-time blow-up.

The next decisive task is to estimate the combined coefficient
\[
\overline{\widetilde N}_1
+\partial_r\overline{\widetilde q}_1
+\Omega\overline{\widetilde F}
\]
at order \(r^{-3}\) for a candidate profile, with canonical pressure normalization and differentiated tail bounds. No cancellation should be assumed.
