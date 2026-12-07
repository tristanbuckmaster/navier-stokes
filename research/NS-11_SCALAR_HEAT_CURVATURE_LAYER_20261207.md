# A scalar heat comparator has finite integrated curvature and an initial layer

**Task:** NS-11-SCALAR-HEAT-CURVATURE-LAYER-20261207.  
**Date:** 2026-12-07 UTC.  
**Base:** `903e4f3dd8eb8c1be951042b284f319ad0b97edf`.  
**Evidence:** R1 analytic scalar heat result with exact symbolic controls.
This is not a coupled Navier--Stokes trajectory or a blow-up construction.

## 1. Result

Fix positive viscosity `nu>0` and a fixed terminal time `T>0`. For integers
`k>=2`, solve the scalar heat equation on `R^5` from

\[
\eta_k(0,X)=e^{-|X|^2/2}\left(1+\frac{\cos(kz)}k\right),
\qquad X=(y,z)\in\mathbb R^4\times\mathbb R.
\]

Use the normalized curvature from the centered receiver [1]:

\[
Z_k=\int\eta_k^4,\quad
I_k=Z_k^{-1}\int\eta_k^2|\nabla\eta_k|^2,
\]
\[
W_k=12|\nabla\eta_k|^2+8\eta_k\Delta_5\eta_k+12I_k\eta_k^2,
\qquad H_k=Z_k^{-1}\int W_k^2.
\tag{1}
\]

The initial values satisfy `H_k(0)/k^2 -> 32` by [2], but

\[
\boxed{
\lim_{k\to\infty}\int_0^T H_k(t)\,dt
=\frac{125}{\nu}\left(1-\frac1{1+2\nu T}\right)+\frac{16}{\nu}.
}
\tag{2}
\]

In particular the integrals are uniformly bounded in k. The last term is
a positive contribution concentrated near the initial time; it does not
disappear when the high-frequency perturbation decays. More precisely,
for every real continuous `g` on `[0,T]`,

\[
\lim_{k\to\infty}\int_0^T g(t)H_k(t)\,dt
=\int_0^T g(t)\frac{250}{(1+2\nu t)^2}\,dt
+\frac{16}{\nu}g(0).
\tag{3}
\]

Thus the curvature measures converge weakly to a Gaussian contribution
plus `(16/nu) delta_0`. This demonstrates, in an explicit linear comparator,
why the instantaneous obstruction in [2] does not by itself preclude a
time-integrated budget. It supplies no such budget for the nonlinear
Navier--Stokes system. The limits keep both nu and T fixed; they are not
uniform statements as `nu` or `T` tends to zero.

## 2. Exact heat evolution and normalized measure

Set

\[
a=1+2\nu t,\quad \tau=\frac{t}{a},\quad
E=e^{-\nu k^2\tau},\quad q=\frac{k}{a},\quad
\psi_a=a^{-5/2}e^{-|X|^2/(2a)},\quad
b=1+\frac E k\cos(qz).
\]

The exact solution is

\[
\boxed{\eta_k(t,X)=\psi_a(X)b(t,z).}
\tag{4}
\]

One can obtain (4) by convolving the Gaussian times `exp(i k z)` with
the heat kernel. It is also verified directly: `psi_a` solves the heat
equation, while

\[
b_t=\nu b_{zz}-\frac{2\nu z}{a}b_z,
\quad b_z=-\frac E a\sin(qz),\quad
b_{zz}=-\frac{kE}{a^2}\cos(qz).
\tag{5}
\]

Every eta_k is smooth, strictly positive and rapidly decaying at every
finite time. Let `E_a` denote expectation against the probability density
`psi_a^4 / integral psi_a^4`. Its five coordinates are independent
centered Gaussians with variance `a/4`. Write

\[
B_k(t)=\mathbb E_a[b^4],\qquad
Z_k=(\pi/2)^{5/2}a^{-15/2} B_k.
\tag{6}
\]

On `[0,T]`, put `A=1+2nu T`. Since `0<E<=1`, `k>=2`, and `1<=a<=A`,

\[
\frac12\le b\le\frac32,\quad
\frac1{16}\le B_k\le\frac{81}{16},\quad
|B_k-1|\le\frac{27}{2k},\quad
|B_k^{-1}-1|\le\frac{216}{k}.
\tag{7}
\]

The third estimate is the mean-value bound on `b^4`; the last uses the
strict lower bound on B. These bounds are uniform in time, even inside
the initial layer.

## 3. A uniform remainder bound

Write `c=cos(qz)`, `s=sin(qz)`, and `R=|X|`. Direct differentiation gives

\[
\nabla\eta_k=-\psi_a\left(\frac b a X+\frac E a s\,e_z\right),
\]
\[
\Delta_5\eta_k=\psi_a\left[
\left(\frac{R^2}{a^2}-\frac5a\right)b
+\frac{2Ez}{a^2}s-\frac{kE}{a^2}c\right].
\tag{8}
\]

Using (7), the Gaussian second moment `E_a R^2=5a/4`, and
`|v+w|^2<=2|v|^2+2|w|^2`, the Fisher ratio has the explicit bound

\[
0\le I_k\le C_I(A):=72+\frac{405}{2}A.
\tag{9}
\]

For example the numerator divided by `integral psi_a^4` is at most
`(81/8) E_a R^2+9/2`, and `B_k^-1<=16` gives (9).

Substitution in (1) yields an exact decomposition

\[
\frac{W_k}{\psi_a^2}=L_k+\mathcal R_k,
\qquad L_k=-\frac{8kE}{a^2}c,
\tag{10}
\]

with

\[
\begin{aligned}
\mathcal R_k={}&
\left(\frac{20R^2}{a^2}-\frac{40}{a}\right)b^2
+\frac{40Ez}{a^2}bs
+\frac{12E^2}{a^2}s^2-\frac{8E^2}{a^2}c^2
+12I_k b^2.
\end{aligned}
\tag{11}
\]

In particular

\[
|\mathcal R_k|\le75R^2+140+27C_I(A).
\tag{12}
\]

The inequality `60|z|<=30R^2+30` bounds the mixed term. Because
`E_a R^4=35a^2/16<=35A^2/16`, (12) implies

\[
\sup_{k\ge2,\,0\le t\le T}
\mathbb E_a[\mathcal R_k^2]\le C_R(A)^2<\infty.
\tag{13}
\]

This is an actual norm estimate; no sampled average or formal deletion
of oscillatory terms is used. Formula (1) is now

\[
H_k=B_k^{-1}\mathbb E_a[L_k^2+2L_k\mathcal R_k+\mathcal R_k^2].
\tag{14}
\]

For each fixed `t>0`, E decays exponentially in k^2. Thus `I_k` tends
to `5/(4a)` and `mathcal R_k` tends to

\[
\mathcal R_0=\frac{20R^2}{a^2}-\frac{25}{a}.
\]

Gaussian moments give `E_a mathcal R_0^2=250/a^2`. The domination in
(7),(12),(13), with Gaussian variance in the compact interval `[1/4,A/4]`,
therefore proves

\[
\int_0^T B_k^{-1}\mathbb E_a[\mathcal R_k^2]\,dt
\longrightarrow\int_0^T\frac{250}{a^2}\,dt
=\frac{125}{\nu}(1-A^{-1}).
\tag{15}
\]

The exceptional endpoint t=0 has zero Lebesgue measure. The same dominated
convergence holds after multiplication by any bounded continuous g.

For the cross term, Cauchy--Schwarz and (7),(13) give

\[
\left|\int_0^T\frac{2\mathbb E_a[L_k\mathcal R_k]}{B_k}\,dt\right|
\le256C_R(A)\int_0^T\frac{kE}{a^2}\,dt
\le\frac{256C_R(A)}{\nu k}\longrightarrow0.
\tag{16}
\]

Here `d tau=dt/a^2` evaluates the last integral exactly. The bound also
holds with absolute values inside the time integral, so it applies to
bounded weights g as well.

## 4. Exact initial-layer mass

The Gaussian characteristic function gives

\[
\mathbb E_a[c^2]=\frac12\left(1+e^{-k^2/(2a)}\right).
\]

Consequently the integral of the first term in (14) differs by a quantity
tending to zero from

\[
J_k(T)=32k^2\int_0^T a^{-4}e^{-2\nu k^2t/a}\,dt.
\tag{17}
\]

Indeed its absolute error is at most
`(216/k+16 exp(-k^2/(2A))) J_k(T)`, by (7).
The substitution `tau=t/a`, then `x=2nu k^2 tau`, gives

\[
J_k(T)=\frac{16}{\nu}
\int_0^{k^2(1-A^{-1})}(1-x/k^2)^2e^{-x}\,dx.
\tag{18}
\]

In particular `0<=J_k(T)<=16/nu`. On the integration domain,
`A^-1<=1-x/k^2<=1`; dominated convergence on the positive half-line
therefore yields `J_k(T)->16/nu` for fixed T>0. An exact finite-k formula is

\[
\boxed{
J_k(T)=\frac{16}{\nu}\left[
1-\frac2{k^2}+\frac2{k^4}
-e^{-k^2(1-A^{-1})}
\left(A^{-2}-\frac2{Ak^2}+\frac2{k^4}\right)\right].
}
\tag{19}
\]

For a continuous g, `t=tau/(1-2nu tau)` tends to zero at each fixed x
in (18). The same dominated convergence gives the weighted limit
`(16/nu)g(0)`. Equations (15),(16),(18) prove (2) and (3).

## 5. What this comparator does and does not establish

The data in [2] have bounded low-order physical norms and arbitrarily
large initial H. Their exact scalar heat evolution nevertheless has
bounded integrated H and a precisely quantified initial layer. It is
therefore necessary to distinguish an instantaneous curvature bound
from an integrated budget.

The scalar equation here is `eta_t=nu Delta_5 eta`. It omits the coupled
transport and strain terms `U dot grad eta` and `2A eta` in the actual
axisymmetric Navier--Stokes system. The calculation is not a solution or
a bound for those coupled equations. In particular it does not construct
pressure/swirl budgets or a same-trajectory Picone certificate.

There is a precise linear physical interpretation. The associated
three-dimensional field `w=(-x_2,x_1,0) eta_k(t,r,z)` is divergence-free
and solves the linear Stokes equation with zero pressure, because
`Delta_3 w=(-x_2,x_1,0) Delta_5 eta_k`. Its nonlinear acceleration is
`(w dot grad)w=(-x_1 eta_k^2,-x_2 eta_k^2,0)`. This has a generally
nonzero curl when `partial_z eta_k` is nonzero, as it is for these fields;
it cannot be absorbed into pressure while preserving zero meridional
velocity. The linear interpretation does not turn (4) into an NS solution.

Even this comparator does not make the initial layer free. If one merely
multiplies its curvature budget by the receiver coefficient `nu^2/28`,
the initial-layer contribution is `4nu/7`. That is an arithmetic cost in
the curvature-only bound, not a proof of an actual negative viscous term.
The convergence is weak as time measures, not L1 convergence to the
Gaussian curvature: the atom in (3) would be lost by the latter claim.

## 6. Exact validation

```sh
python3 -B research/check_q5_scalar_heat_curvature_layer.py
python3 -B -OO research/check_q5_scalar_heat_curvature_layer.py
git diff --check
```

The optional SymPy checker verifies the heat equation, full Cartesian
gradient/Laplacian, exact decomposition (10),(11), Gaussian normalization
and curvature, the primitive (19), and vanishing first and second time
moments of the initial-layer kernel. It also checks the three-dimensional
linear Stokes lift and its non-gradient nonlinear acceleration.
Nine checks pass in both normal and optimized Python. All computations
are symbolic or exact; no numerical asymptotic fit or production dependency
is introduced.
The analytic domination argument above supplies the uniform control that
symbolic pointwise limits alone would not establish.

Sources at the pinned repository base:

1. `research/NS-11_CENTERED_CURVATURE_RECEIVER_20261207.md`, PR #1551:
   definitions and the conditional curvature receiver.
2. `research/NS-11_CURVATURE_LOW_ORDER_OBSTRUCTION_20261207.md`, PR #1562,
   merge `903e4f3dd8eb8c1be951042b284f319ad0b97edf`: the initial family,
   `I_k(0)->7/4`, `H_k(0)/k^2->32`, and physical initial-data scope.
