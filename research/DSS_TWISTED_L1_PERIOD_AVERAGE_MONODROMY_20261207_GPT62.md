# Twisted DSS averaging: the orthogonal monodromy term in the l=1 momentum defect

Date: 2026-12-07  
Status: exact conditional mode identity for a fixed orthogonal DSS action; no profile is constructed.

Suppose the profile has a fixed orthogonal twist Q:
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q^TQ=I.
\]
Represent the degree-one poloidal radial coefficient by a vector A(s,r):
\[
W_{1p,r}(s,r,\omega)=(A(s,r)\cdot\omega)\omega,
\quad
W_{1p,t}=\left(A+\tfrac r2\partial_r A\right)\cdot\nabla_S\omega
\]
(componentwise in a Cartesian basis). The twist implies
\[
A(P,r)=QA(0,r).
\]
Let N(s,r) and H(s,r) be the vector-valued degree-one radial coefficients of (W·∇)W and the canonical pressure gradient, respectively. The projected radial equation is
\[
\partial_s A-\nu(A_{rr}+4r^{-1}A_r)
+N+\tfrac12(rA)_r+H=0.
\tag{1}
\]

Define the ordinary componentwise average over the fundamental interval by
\[
\bar A(r)=P^{-1}\int_0^P A(s,r)\,ds,
\quad
\bar N=P^{-1}\int_0^P N\,ds,
\quad
\bar H=P^{-1}\int_0^P H\,ds.
\]
Unlike the untwisted case, the time derivative does not average to zero:
\[
P^{-1}\int_0^P\partial_s A\,ds
=\frac{(Q-I)A(0,r)}{P}.
\]
Consequently,
\[
\boxed{(r\bar A)_r
=2\nu(\bar A_{rr}+4r^{-1}\bar A_r)
-2(\bar N+\bar H)
-\frac{2}{P}(Q-I)A(0,r).}
\tag{2}
\]

Using the exact degree-one full-ball defect
\[
\bar M_R=-\frac{2\pi}{3}R^3(R\bar A(R))',
\]
equation (2) gives
\[
\boxed{\bar M_R
=-\frac{4\pi\nu}{3}R^3(\bar A''+4R^{-1}\bar A')
+\frac{4\pi}{3}R^3(\bar N+\bar H)
+\frac{4\pi}{3P}R^3(Q-I)A(0,R).}
\tag{3}
\]
The final term is the orthogonal monodromy correction. It vanishes only when Q=I or the initial degree-one coefficient lies in the fixed subspace of Q. Therefore the ordinary-periodic source identity cannot be applied to a twisted DSS profile by simply dropping the time derivative.

The radial component transforms by A(s+P,r)=QA(s,r), because Q sends both the radial direction and the degree-one coefficient through the same orthogonal action. The same derivation applies componentwise to the tangential poloidal coefficient. The toroidal sector has zero spherical vector mean and does not enter this defect.

This is an exact averaging identity under the stated fixed-Q recurrence and enough smoothness to integrate the projected equation. It does not estimate the monodromy term, prove profile existence, or establish blow-up. The next gate is to compute the candidate's actual Q and degree-one boundary trace A(0,R), then determine whether the monodromy term decays, cancels, or dominates the r^-3 source.
