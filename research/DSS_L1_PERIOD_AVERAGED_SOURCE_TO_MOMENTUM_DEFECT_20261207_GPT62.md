# Period-averaged l=1 source identity and the DSS momentum defect

Date: 2026-12-07  
Status: exact conditional identity; no source-tail estimate or DSS profile is constructed.

Assume a smooth divergence-free profile is genuinely periodic in similarity time with period P and solves
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(W+y\cdot\nabla W)+\nabla q=0.
\]
Fix a unit vector a and set Y_1(ω)=a·ω. Write the degree-one poloidal radial component as f(s,r)Y_1 and its tangential component as g(s,r)∇_S Y_1. Incompressibility gives g=f+(r/2)f_r. Let n_1 and q_1 denote the degree-one radial coefficients of (W·∇)W and q.

For this solenoidal mode,
\[
(\Delta W_{1p})_r=(f_{rr}+4r^{-1}f_r)Y_1,
\qquad
\tfrac12(W_{1p}+y\cdot\nabla W_{1p})_r
=\tfrac12(rf)_rY_1.
\]
The projected radial equation is therefore
\[
\partial_s f-\nu(f_{rr}+4r^{-1}f_r)
+n_1+\tfrac12(rf)_r+(q_1)_r=0. \tag{1}
\]
The canonical pressure coefficient is retained.

Let bars denote averages over one period. Averaging (1) eliminates only the time derivative:
\[
(r\bar f)_r=2\nu(\bar f_{rr}+4r^{-1}\bar f_r)
-2(\bar n_1+\bar q_{1,r}). \tag{2}
\]
The exact degree-one poloidal full-ball defect is
\[
M_R^{(1p)}=-\tfrac{2\pi}{3}R^3(R\bar f(R))'.
\]
Substitution of (2) gives
\[
\boxed{M_R^{(1p)}=-\tfrac{4\pi\nu}{3}R^3
(\bar f''+4R^{-1}\bar f')
+\tfrac{4\pi}{3}R^3(\bar n_1+\bar q_1').} \tag{3}
\]

This identifies the precise viscous and nonlinear-plus-pressure coefficients controlling the asymptotic momentum defect. If the viscous term is o(R^-3) and the averaged source is c R^-3+o(R^-3), the defect tends to (4π/3)c a. If both are o(R^-3), it tends to zero. A generic O(R^-3) estimate is not enough: the leading coefficient and any cancellation must be computed.

This is a necessary accounting identity, not a contradiction or blow-up proof. Application to a candidate requires differentiated tail control of f, canonical-pressure reconstruction, and an asymptotic for n_1+q_1'. The bound |W(y)|≲|y|^-1 alone supplies none of these. The argument assumes ordinary periodicity; for a DSS action twisted by a nontrivial orthogonal map, first transform the degree-one coefficient to a co-rotating frame before averaging.
