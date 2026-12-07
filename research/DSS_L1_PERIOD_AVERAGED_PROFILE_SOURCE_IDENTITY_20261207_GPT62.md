# Period-averaged l=1 poloidal profile equation and momentum-defect source coefficient

Date: 2026-12-07
Status: exact conditional mode identity; source asymptotics not established for the claimed profile.

Assume an ordinary P-periodic smooth divergence-free profile solves
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\frac{W+y\cdot\nabla W}{2}+\nabla q=0.
\]
For a fixed unit vector a, project the radial component onto \(Y_1=a\cdot\omega\). Its degree-one poloidal component is
\[
W_{1p}=f(s,r)(a\cdot\omega)\omega+g(s,r)\nabla_S(a\cdot\omega),
\quad g=f+\frac r2 f_r,
\]
by incompressibility.

Let \(n_1\) and \(q_1\) be the scalar \(Y_1\) coefficients of the radial projections of \((W\cdot\nabla)W\) and \(q\). The radial vector-Laplacian identity is
\[
(\Delta W_{1p})_r=(f_{rr}+4f_r/r)Y_1,
\]
and the radial similarity drift is \(\tfrac12(rf)_rY_1\). Hence the exact projected equation is
\[
\partial_sf-\nu(f_{rr}+4f_r/r)+n_1+\tfrac12(rf)_r+(q_1)_r=0.
\]

For ordinary P-periodicity, period averaging gives
\[
\boxed{(r\bar f)'=2\nu(\bar f''+4\bar f'/r)-2(\bar n_1+\bar q_1').}
\tag{1}
\]
The pressure term is retained and must use the canonical-pressure normalization.

The degree-one poloidal full-ball defect is
\[
\bar M_R^{(1p)}=-\frac{2\pi}{3}R^3(R\bar f(R))'a.
\]
Using (1),
\[
\boxed{\bar M_R^{(1p)}
=-\frac{4\pi\nu}{3}R^3(\bar f''+4\bar f'/R)a
+\frac{4\pi}{3}R^3(\bar n_1+\bar q_1')a.}
\tag{2}
\]
This identifies the exact projected source coefficient needed to close the momentum trace gate.

Assume differentiated tail control
\[
\bar f=O(r^{-1-\delta}),\quad
\bar f'=O(r^{-2-\delta}),\quad
\bar f''=O(r^{-3-\delta}),\quad\delta>0.
\]
Then the viscous term in (1) is \(O(r^{-3-\delta})\). If
\(\bar n_1+\bar q_1'=O(r^{-3-\epsilon})\) for some \(\epsilon>0\), then
\[
(R\bar f(R))'=O(R^{-3-\min(\delta,\epsilon)}),\quad
\bar M_R^{(1p)}=O(R^{-\min(\delta,\epsilon)})\to0.
\]
If instead \(\bar n_1+\bar q_1'=c r^{-3}+o(r^{-3})\), then
\(\bar M_R^{(1p)}\to(4\pi/3)c\,a\). A nonzero borderline source leaves a constant defect; slower decay can produce growth.

This derivation assumes ordinary periodicity. A profile periodic up to an orthogonal action requires a co-rotating l=1 coefficient before averaging. The actual source decay has not been established, and the pressure's possible harmonic l=1 tail must be audited. This is a conditional mode identity, not a profile construction or blow-up proof.

Next task: compute the period-averaged r^-3 coefficient of the projected nonlinear-plus-pressure source for the candidate tail. Prove cancellation or exhibit admissible tail data for which it is nonzero.
