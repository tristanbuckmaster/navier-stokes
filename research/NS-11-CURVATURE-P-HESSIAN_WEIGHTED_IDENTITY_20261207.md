# NS-11-CURVATURE-P-HESSIAN: a high-power weighted Hessian reduction

Date: 2026-12-07 UTC. Task: NS-11-CURVATURE-P-HESSIAN.  
Source base: 966f670d4a07e538b20a5cc96c2cd62b5f8c0d33.  
Evidence: R1 conditional analytic inequality; R2 independent exact integrations.  
Scope: reduction of a required same-trajectory debt estimate, not its closure.

## 1. Result

For the positive swirl quotient eta and observer power p>=9, the general-power
curvature receiver reduces to a mass, peak, and Hessian bound:
\[
\boxed{\frac{\operatorname{Var}_p(B_p)}{4(2p-1)}
 \le \frac{p^2}{2p-1}
 \frac{\nu^2\|\eta\|_\infty^{p-2}\|D^2\eta\|_2^2}{Z_p}.}
\tag{1}
\]
Here
\[
Z_p=\int_{\mathbb R^5}\eta^p>0,\qquad
B_p=-\nu[2p\eta\Delta\eta+p(p-1)|\nabla\eta|^2]/\eta^2.
\]
For p=365, the coefficient in (1) is exactly 133225/729.
This is a bound on the already divided **curvature debt**, not on raw
variance; it must not be divided by 2916 again.

Assume eta>0 is smooth and sufficiently decaying, eta belongs to H2 and Linfinity,
the weighted integrals below are finite, and the two displayed divergence
integrations have vanishing boundary terms. These are conditional analytic
hypotheses. In a PDE application they must hold on the same solution used
for the lifted moment identity. The inequality itself is dimension-independent
when all these assumptions hold; the intended lifted application is dimension five.

The reduction is useful because p=365 appears in recovered launch material,
whereas the previous Hessian receiver concerned p=4. The observer, normalizer,
and peak must remain consistent. No comparison of the two receivers follows
from their numerical coefficients alone.

## 2. Weighted integration-by-parts identity

The algebraic identity below holds for p>=4 under the stated assumptions.
Define
\[
\begin{aligned}
A&=\int\eta^{p-2}(\Delta\eta)^2,&
H&=\int\eta^{p-2}|D^2\eta|^2,\\
I&=\int\eta^{p-4}|\nabla\eta|^4,&
X&=\int\eta^{p-3}\Delta\eta\,|\nabla\eta|^2,\\
Y&=\int\eta^{p-3}D^2\eta(\nabla\eta,\nabla\eta).
\end{aligned}
\]
The symbol H here denotes a weighted Hessian integral, not the logarithmic
gradient observable used in the earlier general-power moment note.

Integrating the divergence of eta^(p-3)|grad eta|^2 grad eta gives
\[
0=(p-3)I+2Y+X.
\tag{2}
\]
For the second identity, set
\[
F=(\Delta\eta)\nabla\eta-D^2\eta\,\nabla\eta.
\]
In coordinates the third-derivative terms cancel and
\[
\operatorname{div}F=(\Delta\eta)^2-|D^2\eta|^2.
\]
Multiplying by eta^(p-2) and integrating by parts gives
\[
A-H=-(p-2)X+(p-2)Y.
\tag{3}
\]
Thus
\[
X=\frac{2(H-A)}{3(p-2)}-\frac{p-3}{3}I.
\tag{4}
\]

Now expand the nonnegative weighted curvature square
\[
J_p=\int\eta^{p-4}
 [2p\eta\Delta\eta+p(p-1)|\nabla\eta|^2]^2
=4p^2A+4p^2(p-1)X+p^2(p-1)^2 I.
\]
Substitution of (4) proves the exact formula
\[
\boxed{
J_p=\frac{4p^2(p-4)}{3(p-2)}A
+\frac{8p^2(p-1)}{3(p-2)}H
+\frac{p^2(p-1)(9-p)}3 I.}
\tag{5}
\]
This is a direct weighted identity, independently derived from the two
divergences; it is not obtained by replacing constants in the quartic formula.

At p=4, (5) reduces to 64H+80I, recovering the previous quartic identity.
At p=9 the I coefficient is **exactly zero**. For p>=9 the A/H
coefficients are nonnegative and the I coefficient is nonpositive.
It is therefore valid to drop the latter for an upper bound.
For 4<=p<9 this step is invalid; the checker does not extend (1) there.

## 3. From the weighted identity to the debt

The first two coefficients in (5) sum to 4p^2. Also
\[
A\le \|\eta\|_\infty^{p-2}\|\Delta\eta\|_2^2,\qquad
H\le \|\eta\|_\infty^{p-2}\|D^2\eta\|_2^2.
\]
For an H2 whole-space scalar function,
\[
\|\Delta\eta\|_2^2=\|D^2\eta\|_2^2.
\]
For example, Plancherel gives the same Fourier integrand on each side,
because sum_(i,j) xi_i^2 xi_j^2 = |xi|^4. Hence, for p>=9,
\[
J_p\le4p^2\|\eta\|_\infty^{p-2}\|D^2\eta\|_2^2.
\tag{6}
\]
The general-power covariance theorem gives
\[
\operatorname{Var}_p(B_p)
=\frac{\nu^2J_p}{Z_p}-\langle B_p\rangle_p^2
\le\frac{\nu^2J_p}{Z_p}.
\]
Divide (6) by 4(2p-1) and multiply by nu^2/Z_p to obtain (1).
The estimate does not claim an optimal constant after replacing weighted
integrals by unweighted norms.

For an entire interval, suppose a future same-solution argument supplies
\[
Z_p(t)\ge z_*>0,\qquad
\|\eta(t)\|_\infty\le M_*,\qquad
\int_s^T\|D^2\eta(t)\|_2^2dt\le K_*.
\]
Then the global integrated debt cap is
\[
\boxed{e=
 \frac{p^2}{2p-1}\frac{\nu^2 M_*^{p-2}K_*}{z_*}.}
\tag{7}
\]
It can be passed directly to the separated pressure/debt receiver.
No time-cell width is inserted and no variance denominator is applied twice.

Under eta_lambda(Y)=lambda^2 eta(lambda Y) in dimension five, the factors
in (1) scale as
Z_p by lambda^(2p-5), peak by lambda^2, and squared Hessian norm by lambda^3.
The debt consequently scales by lambda^4, as m_p^2 must.
Multiplying eta by a positive constant cancels between the numerator and Z_p.

## 4. Exact independent checks

The new module exposes:
- weighted_identity_coefficients(p);
- check_weighted_hessian_identity(p, A, H, I, J);
- high_power_hessian_debt_bound(p, nu, z_lower, peak_upper, Hessian_budget).

The analytic theorem permits real p>=9. The final exact-rational budget API
accepts integer p>=9 so the power of a rational peak remains rational.
The moment identity checker also accepts rational p>=4. Supplied moments
and norm caps are not thereby certified as spatial integrals or PDE data.

Run from the canonical repository root:
~~~sh
PYTHONPATH=research python3 -B -m unittest discover -s research -p 'test_q5_power_hessian_debt.py' -v
~~~

Six tests passed in 0.030 seconds in the local review environment.
They include two independently integrated families:

1. eta(x)=(1-x^2)^3 on [-1,1], zero outside. The test differentiates and
   multiplies polynomials directly, then integrates monomials exactly.
   For p=4,8,9,10,12 it evaluates A,H,I,J independently of (5).
   This C2 piecewise-polynomial test has positive interior and vanishing
   boundary fluxes; it is a finite integral diagnostic, not a positive
   whole-space PDE solution. The p>=9 norm bound is checked on its exact
   mass, maximum and unweighted Hessian integral.
2. An anisotropic five-dimensional Gaussian, using product Gaussian moments
   of the full Cartesian gradient and Hessian polynomials, at
   p=4,8,9,19/2,10,365. Its weighted A and H differ, so these controls do
   not collapse the two weighted coefficients into one. At p=9 they verify
   the exact cancellation of the quartic-gradient term.

Further checks cover the p=4 regression, p=9 sign boundary, p=365 constant,
amplitude and parabolic scaling, false moment certificates, invalid input,
and unchanged false PDE flags. Python tests verify the finite calculations;
Sections 2–3 supply the analytic proof and its assumptions.

## 5. Remaining actual-input obligation

This is the final analytic reduction in this session. It does not establish
any of z_*, M_*, K_*, the pressure/swirl signed masses, or its negative-part
cap along an actual solution. The p=365 seed and final observer selection
remain unreconciled, as recorded in NS-11-CURVATURE-P and the canonical
NS-11-S1 source audit. A Gaussian initial value is not a time budget.
The combined receiver still requires one fixed IVP, consistent observer
and horizon, justified normalizer/regularity bounds, and an accepted scalar
certificate. No singular solution or blow-up is constructed.

## Pinned dependencies

- NS-11-CURVATURE-P_OBSERVER_RECONCILIATION_20261207.md, PR #1548, reviewed
  head ee77566cd95ec5f429537d0fb70b4028a72ce735; general-power moment,
  covariance and actual-input audit.
- research/q5_power_curvature.py, Git blob
  3a6dedc75692c7ef0e6d8981d6869a926e06b2a9.
- NS-11-CURVATURE-HESSIAN reference for the quartic reduction; (5) above
  independently proves the weighted identity used here.
- research/signed_picone.py, Git blob
  0e800f22ceb5c033582cf45e6f5eae0008131025, exact rational parser only.

Canonical source tree:
https://github.com/MatthewUtzig/navier-stokes/tree/966f670d4a07e538b20a5cc96c2cd62b5f8c0d33/research

