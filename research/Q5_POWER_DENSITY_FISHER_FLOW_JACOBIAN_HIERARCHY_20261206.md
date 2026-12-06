# Q5 power-density hierarchy under one Fisher-corrected flow

**Date:** 2026-12-06 UTC  
**Target:** unify the p=1 circulation clock and p=4 quartic clock through a common Lagrangian flow.  
**Status:** exact transport/Jacobian identities; no blow-up conclusion.

## 1. The common Fisher-corrected drift

Set
\[
f=\log\eta,\qquad
\widetilde U=U-\nu\nabla_5f,
\qquad \operatorname{div}_5U=2A.
\]
The swirl equation
\[
D_tf+2A=\nu(\Delta_5f+|\nabla_5f|^2)
\]
is equivalent to
\[
\boxed{\partial_t\eta+
\operatorname{div}_5(\widetilde U\eta)=0.}
\]
Indeed, \(\nu\Delta_5\eta=\nu\operatorname{div}_5(\eta\nabla_5f)\).
Thus every positive power of \(\eta\) is transported by the same drift.

## 2. Exact normalized p-density equation

For any \(p>0\), define
\[
Z_p=\int\eta^p\,d\mu_5,\qquad
\rho_p=\eta^p/Z_p,\qquad
d_p=\operatorname{div}_5\widetilde U
=2A-\nu\Delta_5f.
\]
Then
\[
\boxed{
\partial_t\rho_p+
\operatorname{div}_5(\widetilde U\rho_p)
=-(p-1)(d_p-\langle d_p\rangle_p)\rho_p.
}
\]
The normalized power density is transported without reaction at \(p=1\);
for other p the only reaction is the centered divergence of the common
Fisher-corrected drift.

Integration by parts gives
\[
\langle\Delta_5f\rangle_p=-p\langle H\rangle_p,
\qquad H=|\nabla_5f|^2,
\]
and hence
\[
\boxed{
\frac{Z_p'}{Z_p}
=-(p-1)(2\langle A\rangle_p
+p\nu\langle H\rangle_p).
}
\]
The same result follows from the original diffusive equation.

## 3. Connection to the Qp reaction and the Fisher partial lift

The normalized diffusive equation has reaction
\[
Q_p=2(p-1)(A-\langle A\rangle_p)
+p(p-1)\nu(H-\langle H\rangle_p).
\]
Define \(R_p=d_p-\langle d_p\rangle_p\). Since
\[
\frac{\operatorname{div}_5(\rho_p\nabla_5f)}{\rho_p}
=\Delta_5f+pH,
\]
one obtains the exact decomposition
\[
\boxed{
Q_p\rho_p
=(p-1)\nu\operatorname{div}_5(\rho_p\nabla_5f)
+(p-1)R_p\rho_p.
}
\]
Combining \(\nu\Delta_5\rho_p
=p\nu\operatorname{div}_5(\rho_p\nabla_5f)\)
with this identity recovers the common-drift transport equation in
Section 2.

Special cases:
- \(p=1\): \(Q_1=0\), \(\partial_t\rho_1+\operatorname{div}_5(\widetilde U\rho_1)=0\), and \(Z_1\) is conserved.
- \(p=2\): \(Q_2=2(A-\langle A\rangle_2)+2\nu(H-\langle H\rangle_2)\).
- \(p=4\): \(Q_4=6(A-\langle A\rangle_4)+12\nu(H-\langle H\rangle_4)\), and the partial lift in the Q4 entropy receiver is exactly the p=4 case.

With \(d\mu_5=2\pi^2r^3drdz\), \(\eta=u^\theta/r\), and
\(d\mu_3=2\pi r\,drdz\),
\[
Z_1=\int\eta\,d\mu_5
=\pi\int r u^\theta\,d\mu_3.
\]
Thus p=1 transport conservation is precisely the circulation/angular-momentum
receipt used by the Q5 program.

## 4. Lagrangian Jacobian formula

Let \(X(t,a)\) solve
\[
\partial_tX(t,a)=\widetilde U(t,X(t,a)),\qquad X(0,a)=a,
\]
and let \(\mathscr D(t,a)=\det D_aX(t,a)\). Along the flow,
\[
\frac{d}{dt}\eta(t,X(t,a))
=-\eta(t,X(t,a))d_p(t,X(t,a)),
\qquad
\partial_t\mathscr D=\mathscr D\,d_p(t,X).
\]
Therefore
\[
\eta(t,X(t,a))\mathscr D(t,a)=\eta_0(a),
\]
and
\[
\boxed{
Z_p(t)=\int\eta_0(a)^p\mathscr D(t,a)^{1-p}\,d\mu_5(a).
}
\]
For p=1 this reduces to conservation of \(Z_1\); for p=4,
\(Z_4\) is the initial quartic weight averaged against the inverse-cube
Jacobian. This gives a direct Lagrangian interpretation of the quartic
compression clock.

## 5. Remaining research question

The common drift \(\widetilde U=U-\nu\nabla\log\eta\) depends on the
solution. The Jacobian formula is valid on intervals where its flow is
smooth and invertible. The next blow-up-relevant question is whether the
weighted inverse-cube Jacobian can be controlled or forced to grow using
the Q5 strain, pressure, and circulation identities. No such estimate is
proved here.
