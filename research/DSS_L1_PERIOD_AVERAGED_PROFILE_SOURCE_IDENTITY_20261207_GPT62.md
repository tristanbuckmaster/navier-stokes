# Period-averaged l=1 poloidal profile equation and the momentum-defect source coefficient

Date: 2026-12-07
Status: exact conditional mode identity; source asymptotics not yet established for the claimed profile.

## 1. Projection and profile equation

Assume an ordinary \(P\)-periodic smooth divergence-free profile solves
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\frac{W+y\cdot\nabla W}{2}+\nabla q=0.
\]
For a fixed unit vector \(a\), project the radial component onto \(Y_1(\omega)=a\cdot\omega\). Write the degree-one poloidal component as
\[
W_{1p}=f(s,r)(a\cdot\omega)\omega
+g(s,r)\nabla_S(a\cdot\omega),
\quad
g=f+\frac r2\partial_rf,
\]
where the last equality is the divergence-free constraint.

Let \(n_1(s,r)\) and \(q_1(s,r)\) denote the scalar \(Y_1\) coefficients of the radial projections of \((W\cdot\nabla)W\) and \(q\), respectively. The radial vector-Laplacian identity for this solenoidal \(l=1\) mode is
\[
(\Delta W_{1p})_r=
\left(\partial_r^2f+\frac4r\partial_rf\right)Y_1.
\]
The radial similarity drift is
\[
\frac12(W_{1p}+y\cdot\nabla W_{1p})_r
=\frac12(f+r\partial_rf)Y_1
=\frac12\partial_r(rf)Y_1.
\]
Thus the exact projected radial equation is
\[
\partial_sf-\nu\left(f_{rr}+\frac4r f_r\right)
+n_1+\frac12(rf)_r+(q_1)_r=0.
\]

## 2. Period average

For \(P\)-periodic coefficients, define
\[
\bar f(r)=P^{-1}\int_0^P f(s,r)\,ds,
\quad
\bar n_1(r)=P^{-1}\int_0^P n_1(s,r)\,ds,
\quad
\bar q_1(r)=P^{-1}\int_0^P q_1(s,r)\,ds.
\]
The time derivative averages to zero, giving
\[
\boxed{(r\bar f)'=
2\nu\left(\bar f''+\frac4r\bar f'\right)
-2(\bar n_1+\bar q_1').}
\tag{1}
\]
This is the radial-mode source identity. The pressure term is retained; it cannot be discarded or replaced by a local estimate without a canonical-pressure argument.

## 3. Exact connection to the full-ball defect

The degree-one poloidal full-ball defect is
\[
\bar M_R^{(1p)}=-\frac{2\pi}{3}R^3(R\bar f(R))'a.
\]
Using (1),
\[
\boxed{
\bar M_R^{(1p)}
=-\frac{4\pi\nu}{3}R^3
\left(\bar f''+\frac4R\bar f'\right)a
+\frac{4\pi}{3}R^3(\bar n_1+\bar q_1')a.
}
\tag{2}
\]
The equation therefore identifies the exact source coefficient that must be controlled to close the momentum trace gate.

## 4. Conditional asymptotic consequences

Assume differentiated tail control
\[
\bar f=O(r^{-1-\delta}),\quad
\bar f'=O(r^{-2-\delta}),\quad
\bar f''=O(r^{-3-\delta}),\qquad \delta>0.
\]
Then the viscous term in (1) is \(O(r^{-3-\delta})\).

If, in addition,
\[
\bar n_1+\bar q_1'=O(r^{-3-\epsilon})
\quad\text{for some }\epsilon>0,
\]
then (1) implies
\[
(R\bar f(R))'=O(R^{-3-\min\{\delta,\epsilon\}}),
\quad
\bar M_R^{(1p)}=O(R^{-\min\{\delta,\epsilon\}})\to0.
\]

At the borderline, if
\[
\bar n_1+\bar q_1'=c\,r^{-3}+o(r^{-3})
\quad\text{and}\quad \delta>0,
\]
then
\[
\bar M_R^{(1p)}\longrightarrow\frac{4\pi}{3}c\,a.
\]
A nonzero \(r^{-3}\) source coefficient therefore leaves a nonzero constant momentum defect. Slower source decay can produce growth. This is why the \(r^{-3}\) pressure/nonlinear coefficient must be computed rather than hidden in an \(O(r^{-3})\) estimate.

## 5. Limitations

- The derivation assumes ordinary periodicity in \(s\). A profile periodic up to a spatial orthogonal action requires transforming the \(l=1\) coefficient into a co-rotating frame before averaging.
- The actual decay of \(\bar n_1+\bar q_1'\) has not been established here.
- The canonical pressure and its possible harmonic \(l=1\) tail must be audited explicitly.
- This is a mode identity and conditional asymptotic criterion, not a profile construction or blow-up proof.

## 6. Next falsifiable task

Compute the period-averaged \(r^{-3}\) coefficient of the projected nonlinear-plus-pressure source for the candidate tail. Either prove it vanishes (or is cancelled by the viscous coefficient) under the certificate hypotheses, or exhibit admissible tail data for which it is nonzero. This decides whether the full-ball defect tends to zero, a constant, or grows.
