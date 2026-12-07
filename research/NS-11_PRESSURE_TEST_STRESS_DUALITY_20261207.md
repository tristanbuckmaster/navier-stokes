# NS-11: bound the quartic pressure channel by energy and its test shape

Date: 2026-12-07 UTC. Task: `NS-11-PRESSURE-DUAL-20261207-0557`.
Base: `85373c911de6fbb10792f95026923fd7cfb31323`.
Evidence: R1 exact pressure duality and conditional actual-solution bound,
with independent normalization/kernel review and exact regressions.
No observer-shape propagation estimate or Navier--Stokes blow-up proof.

## 1. Result

For an actual smooth axisymmetric unforced Navier--Stokes trajectory,
write `eta=u^theta/r`, `Pi=p_r/r`, and the quartic Q5 source

\[
P=\langle\Pi-\eta^2\rangle_4,\qquad
Z=\int_{\mathbb R^5}\eta^4.
\]

Assume the pressure and spatial hypotheses below. Define the scalar
**physical three-dimensional** test shape

\[
F_\eta(x)=(2+r\partial_r)(\eta(r,z)^4),\qquad
G_\eta=(R_iR_jF_\eta)_{i,j=1}^3.
\tag{1}
\]

Here `R_iR_j` has Fourier multiplier `-xi_i xi_j/|xi|^2`.
Then the exact identity is

\[
\boxed{\langle\Pi\rangle_4
=-\frac\pi Z\int_{\mathbb R^3}pF_\eta
=-\frac\pi Z\int_{\mathbb R^3}u^TG_\eta u.}
\tag{2}
\]

Consequently the initial kinetic energy, together with a bound on the
test tensor, controls the actual weighted pressure channel. In reduced
normalization put

\[
e(t)=\frac{E(t)}{2\pi}
=\frac12\int_0^\infty\int_{\mathbb R}r|u|^2\,dz\,dr,
\qquad z(t)=\frac{Z(t)}{2\pi^2}
=\int_0^\infty\int_{\mathbb R}r^3\eta^4\,dz\,dr.
\tag{3}
\]

If `e(t)<=e_0`, `z(t)>=z_*>0`, `|eta|<=M`, and
`||G_eta||_(Linfinity operator)<=B`, then

\[
\boxed{|\langle\Pi\rangle_4|\le\frac{2e_0B}{z_*},\qquad
P\ge-\frac{2e_0B}{z_*}-M^2.}
\tag{4}
\]

The energy law supplies `e(t)<=e(0)` on an unforced smooth finite-energy
trajectory. The shape tensor belongs to the same evolving swirl; an
initial shape bound is not a time-uniform one.

An explicit sufficient tensor bound uses any radius `R>0` and certified
physical-space norms

\[
\|F_\eta\|_\infty\le A_0,\quad
\operatorname{Lip}_{\mathbb R^3}(F_\eta)\le A_1,\quad
\int r|F_\eta|\,dr\,dz\le A_{-3}.
\]

It is

\[
\boxed{B=\frac{A_0}{3}+2A_1R+\frac{A_{-3}}{R^3}.}
\tag{5}
\]

Thus (4)--(5) replace an independent pressure-envelope hypothesis by
conserved energy and explicit norms of one test shape. They do not
bound that shape from energy alone or supply a positive pressure credit.

## 2. Domain, regularity, and the actual pressure convention

Work on full `R^3`, with axisymmetric velocity smooth through `r=0`.
The lift of `eta=u^theta/r` must be smooth at the axis. A sufficient
spatial class is `u in H^3(R^3)`, divergence-free and axisymmetric, and
a Schwartz swirl lift on `R^5`. These assumptions are imposed at the
time of the identity; for a time-cell application all stated bounds
must hold throughout that cell. A Schwartz lift is convenient, not a
claim about generic positive-time Navier--Stokes spatial tails.

More generally it suffices that the pressure pairings in (2) are
defined, integration by parts against
`V=(x_1 eta^4,x_2 eta^4,0)` has vanishing boundary terms, `Z>0`,
and `F_eta` is bounded, globally Lipschitz, and integrable on physical
`R^3`. For example these conditions hold under appropriate decay of
`eta` and its first two physical derivatives. They do not follow just
from finite energy, the sign of `eta`, or a Hessian `L^2` bound.

Use the canonical whole-space pressure

\[
p=\sum_{i,j}R_iR_j(u_i u_j),\qquad
-\Delta p=\partial_i\partial_j(u_i u_j).
\tag{6}
\]

For `u in H^3`, one has `u in L^4`, so the stress and canonical pressure
are in `L^2`; the duality below can first be taken in `L^2`.
A time-dependent spatial constant may be added to pressure without
changing (2). A nonconstant harmonic pressure is not covered merely
because it solves the same Poisson equation.

The pressure convention agrees with the actual radial equation

\[
D_tA=-A^2+\eta^2-\Pi+\nu\Delta_5A,
\qquad A=u^r/r,\quad \Pi=p_r/r.
\tag{7}
\]

This is the sign used by the centered quartic receiver at the pinned
base. The norm estimate is insensitive to a sign change, but the
identity (2) and the Gaussian control below are not.

## 3. Proof of the physical/lifted duality

The physical vector test `V=(x_1 eta^4,x_2 eta^4,0)` is smooth at the
axis and has divergence `F_eta`. For an axisymmetric pressure,
`grad p dot V=r p_r eta^4`. Angular integration in physical space gives

\[
\int_{\mathbb R^3}\nabla p\cdot V
=2\pi\int r^2p_r\eta^4\,dr\,dz.
\]

The area of the unit three-sphere for the radial lift is `2pi^2`, so

\[
Z\langle\Pi\rangle_4
=2\pi^2\int r^2p_r\eta^4\,dr\,dz
=\pi\int_{\mathbb R^3}\nabla p\cdot V
=-\pi\int_{\mathbb R^3}pF_\eta.
\]

The vector-test proof avoids evaluating `p_r/r` at the axis. The
Schwartz test makes the distributional integration by parts immediate;
weaker classes require the boundary condition stated above.
Also `integral F_eta=integral div V=0`, proving pressure-gauge invariance
under spatial constants.

Each double Riesz transform is self-adjoint on real `L^2`, because
its Fourier multiplier is real and even. Substituting (6) therefore
gives

\[
\int pF_\eta
=\sum_{i,j}\int u_i u_j R_iR_jF_\eta
=\int u^TG_\eta u,
\]

proving (2). The matrix tensor includes both off-diagonal entries.
If `||G_eta||_op<=B`, then `|u^T G_eta u|<=B|u|^2`. Since
`integral |u|^2=2E=4pi e`, (2) gives
`|<Pi>_4|<=4pi^2 e B/Z=2eB/z`.
Finally `0<=<eta^2>_4<=M^2` proves (4).

A signed pointwise upper bound `lambda_max(G_eta)<=B` would suffice
for the lower pressure bound alone. Formula (5) deliberately bounds
the absolute operator norm and generally discards such favorable
geometry. It is a sufficient input interface, not an optimal pressure
estimate.

## 4. The kernel split, including the local distributional term

Let `N(x)=1/(4pi|x|)`, so `-Delta N=delta_0`. The double Riesz kernel
is its distributional Hessian:

\[
\partial_i\partial_jN
=\operatorname{pv}\frac{3x_ix_j-|x|^2\delta_{ij}}{4\pi|x|^5}
-\frac{\delta_{ij}}3\delta_0.
\tag{8}
\]

One obtains the last term by integrating twice by parts outside a
ball and taking its radius to zero. The angular identity
`integral_S2 n_i n_j=4pi delta_ij/3` gives its coefficient. As a
separate sign check, the off-origin matrix has zero trace and the
trace of (8) is `Delta N=-delta_0`. Omitting the local term would
contradict that identity.

For `n=x/|x|`, the matrix `3nn^T-I` has eigenvalues `2,-1,-1`.
Thus the off-origin kernel has operator norm `1/(2pi|x|^3)` and
zero spherical average. For any fixed `R>0`, subtract `F(x)` in the
inner principal-value ball. The inner integral is absolutely bounded by

\[
\int_{|y|<R}\frac{|F(x-y)-F(x)|}{2\pi|y|^3}\,dy
\le2\operatorname{Lip}(F)R.
\]

The outer integral is bounded by

\[
\frac{\|F\|_{L^1(\mathbb R^3)}}{2\pi R^3}
=\frac{\int r|F|\,dr\,dz}{R^3}.
\]

The local term in (8) contributes `||F||_infinity/3`, proving (5).
Lipschitz regularity makes the inner subtraction integrable; `L^1`
makes the outer part integrable. An `L^infinity` bound alone does not
justify this argument or bound a Riesz transform in `L^infinity`.

For positive `A_1,A_-3`, the best split radius within this particular
estimate satisfies `R^4=3A_-3/(2A_1)`. At that radius the two variable
terms sum to `(8/3)A_1 R`. The implementation accepts any exact positive
rational radius, allowing rigorous rational evaluation without assuming
that a rounded fourth root attains the optimum. Zero upper norms are
permitted as conservative arithmetic inputs; no realizability inference
is made from a set of norm bounds.

## 5. Independent Gaussian sign and normalization control

For the smooth finite-energy **initial field**

\[
\eta=e^{-\beta|x|^2},\quad
u=(-x_2,x_1,0)\eta,\qquad \beta>0,
\tag{9}
\]

the divergence is zero and the lift is positive. This is a kinematic
pressure evaluation at one time, not a claimed persistent pure-swirl
solution of Navier--Stokes.

Use the Fourier convention `fhat(xi)=integral exp(-i x dot xi) f(x) dx`.
Let `q=|xi|` and `q_perp^2=xi_1^2+xi_2^2`. Direct Gaussian
differentiation and the cancellation of the mixed quartic stress terms
give

\[
\widehat p
=-\left(\frac\pi{2\beta}\right)^{3/2}
\frac{q_\perp^2}{4\beta q^2}e^{-q^2/(8\beta)},
\quad
\widehat F_\eta
=\left(\frac\pi{4\beta}\right)^{3/2}
\frac{q_\perp^2}{8\beta}e^{-q^2/(16\beta)}.
\tag{10}
\]

Parseval, `integral_S2 sin^4(theta)=32pi/15`, and the Gaussian radial
second moment yield

\[
\int pF_\eta
=-\frac{\pi^{3/2}}{5\sqrt2\,3^{5/2}\beta^{5/2}},
\qquad Z=\frac{\pi^{5/2}}{32\beta^{5/2}}.
\]

Therefore

\[
\boxed{\langle\Pi\rangle_4=\frac45\left(\frac23\right)^{5/2},
\quad \langle\eta^2\rangle_4=\left(\frac23\right)^{5/2},
\quad P=-\frac15\left(\frac23\right)^{5/2}<0.}
\tag{11}
\]

The pressure average itself is positive in this example; the full
pressure/swirl source is negative. This distinguishes the two signs
and prevents treating a favorable pressure term alone as Q5 closure.
The coefficient is independent of the Gaussian width, as the direct
calculation shows. A separate agent reproduced (10)--(11) before
publication.

## 6. Implementation, scaling, and remaining estimates

`q5_pressure_test_duality.py` evaluates (5) and the directed lower source
bound (4). It uses exact rational inputs, rejects floats/bools and
negative norms or zero mass/radius, and keeps all input, trajectory,
pressure-gauge, solution-construction, and blow-up flags false. It is
not a field evaluator or a verified singular-integral quadrature.

Under physical NS scaling, `eta` has degree two and `F_eta` degree
eight. The tuple `(e,z,M,A_0,A_1,A_-3,R)` scales with degrees
`(-1,3,2,8,9,5,-1)`. Every term of (5) has degree eight, and the source
bound has degree four, matching `m'` and `m^2`. Physical three-dimensional
test norms must not be replaced by five-dimensional lifted norms.

```bash
python3 -B research/test_q5_pressure_test_duality.py
python3 -B -OO research/test_q5_pressure_test_duality.py
git diff --check
```

Seven tests check exact compact-polynomial radial integration by parts,
pressure-gauge cancellation, the matrix kernel eigenvalue bound and
local trace, finite-mode Riesz duality, Gaussian angular/stress factors,
directed source bounds, radius optimization, and physical scaling.
The finite Fourier regression is torus algebra only; the full-space
analytic proof is Sections 2--4. No numerical quadrature or simulated
trajectory is promoted to a certificate.

Dependencies at the pinned base are
`NS-11_CENTERED_CURVATURE_RECEIVER_20261207.md` for the source and
radial equation, and
`NS-11_PHYSICAL_ENSTROPHY_CURVATURE_BRIDGE_20261207.md` for the
physical/lifted normalization conventions. Formula (8) and its proof
are supplied here to make the kernel constants and pressure sign
independently checkable.

The next missing input is a same-trajectory bound on the evolving
test shape, together with a positive quartic-mass floor and compatible
curvature/stretching budgets. Formula (4) is a real consequence of
those inputs and the energy law; it is not a proof that their values
are small enough for Picone, that they persist until a putative singular
time, or that an actual smooth finite-energy solution blows up.
