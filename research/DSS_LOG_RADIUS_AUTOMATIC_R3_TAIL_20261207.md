# Automatic log-radius DSS tail from the smooth profile envelope

**Date:** 2026-12-07
**Classification:** conditional analytic theorem from the smooth periodic-profile hypotheses; not a profile construction or blow-up theorem.

## 1. Hypotheses and exact profile equation

Assume a smooth unforced 3D Navier–Stokes similarity profile satisfies
\[
\partial_sW+\tfrac12(W+y\cdot\nabla W)+(W\cdot\nabla)W
+\nabla q-\nu\Delta W=0,\qquad \nabla\cdot W=0,
\]
and, uniformly in s and y,
\[
|W|\le C(1+r)^{-1},\quad
|\nabla W|\le C(1+r)^{-2},\quad
|D^2W|\le C(1+r)^{-3},\quad
|\nabla q|\le C(1+r)^{-3}.
\]
Assume DSS monodromy
\[
W(s+P,y)=R\,W(s,R^{-1}y),\qquad P>0,
\]
where R is an orthogonal spatial isometry. These are the pointwise smooth-profile envelope and recurrence hypotheses represented by PeriodicSimilarityProfileExists in lean/Challenge.lean (the Lean profile equation fixes viscosity to one; the displayed argument allows fixed nu>0).

They are not the hypotheses of WeakPeriodicSimilarityProfileExists: that weak predicate gives uniform L6 velocity and L2 gradient bounds and only period-integrated L2 control of second derivatives. The smooth-profile bridge (paper Proposition 7.11) remains a separate obligation.

## 2. Logarithmic-radius transport identity

For r>1, tau=log r, and omega in S2, set
\[
F(s,\tau,\omega)=rW(s,r\omega).
\]
Then
\[
y\cdot\nabla W=r^{-1}(\partial_\tau F-F),
\]
so the linear similarity drift simplifies exactly:
\[
r[\partial_sW+\tfrac12(W+y\cdot\nabla W)]
=\partial_sF+\tfrac12\partial_\tau F.
\]
The nonlinear, viscous, and pressure-gradient terms each obey
\[
r|(W\cdot\nabla)W|+r\nu|\Delta W|+r|\nabla q|
\le C_\nu r^{-2}.
\]
Consequently
\[
\partial_sF+\tfrac12\partial_\tau F=E(s,\tau,\omega),
\qquad |E|\le C_\nu e^{-2\tau}.
\]

## 3. Characteristic convergence and DSS monodromy

Put xi=tau-s/2 and G(s,xi,omega)=F(s,xi+s/2,omega). Then
\[
\partial_sG=E(s,\xi+s/2,\omega).
\]
For 0<=s<=P,
\[
|G(s,\xi)-G(0,\xi)|
\le C_\nu e^{-2\xi}\int_0^s e^{-\sigma}\,d\sigma
\le C_\nu e^{-2\xi}.
\]
Define V(xi,omega)=F(0,xi,omega). It follows that
\[
F(s,\tau,\omega)=V(\tau-s/2,\omega)+O(e^{-2\tau})
\]
uniformly over one period.

The DSS recurrence gives
\[
F(P,\tau,\omega)=R F(0,\tau,R^{-1}\omega).
\]
Combining this with the characteristic estimate yields
\[
(TV)(\tau,\omega)-V(\tau,\omega)=O(e^{-2\tau}),
\qquad (TV)(\tau,\omega):=R V(\tau+P/2,R^{-1}\omega).
\]
The operator T is an isometry in the uniform angular norm and in L2(S2). Iterating,
\[
\|T^{n+1}V-T^nV\|_\infty
\le C_\nu e^{-2\tau}e^{-nP}.
\]
Thus T^nV is uniformly Cauchy as n tends to infinity. Its limit V_infinity satisfies TV_infinity=V_infinity, and
\[
|V(\tau,\omega)-V_\infty(\tau,\omega)|
\le \frac{C_\nu}{1-e^{-P}}e^{-2\tau}.
\]

Therefore
\[
W(s,r\omega)=r^{-1}V_\infty(\log r-s/2,\omega)+O(r^{-3})
\]
uniformly in s over a DSS period and in omega. In the untwisted case R=I, V_infinity is periodic in log radius with period P/2. In the twisted case it obeys the corresponding combined log-shift/spatial-rotation invariance.

## 4. What this unlocks — and what it does not

This derives the leading log-periodic r^-1 tail and an O(r^-3) remainder from the smooth profile equation and its stated envelopes; it does not assume a two-term homogeneous expansion or leave an r^-2 coefficient free.

However, an O(r^-3) value remainder alone does not imply the differentiated bounds D^kR=O(r^-3-k). Those require differentiating the transport equation and using higher profile bounds, or a separate certificate. Therefore the companion canonical pressure-core moment theorem still requires its own differentiated-tail hypothesis.

This lemma does not produce a nonzero profile, verify the Appendix B interval certificate, prove Proposition 7.11, or establish physical-time blow-up. Its immediate value is to isolate exactly which smooth-profile estimates yield the leading tail and which additional derivative estimates are needed for the pressure multipole calculation.

## 5. Exact-rational checker scope

The companion checker validates the characteristic exponential integral, the geometric monodromy error sum, and the r^-1 times r^-2 = r^-3 remainder exponent using rational stand-ins for e^-P in (0,1). It does not verify the PDE estimates or the smooth-profile upgrade.
