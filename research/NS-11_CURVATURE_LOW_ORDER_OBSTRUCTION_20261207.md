# NS-11: low-order obstruction and a weighted Hessian target for curvature

Date: 2026-12-07 UTC. Task: `NS-11-CURVATURE-LOW-ORDER-20261207`.

Base: `ba8488cfae7cf407296b25528a0f7d79db1059d0`.
Evidence: R1 proved spatial statements with exact symbolic controls; no
same-trajectory estimate or blow-up theorem.

## 1. Result and dependencies

The curvature receiver now has a precise limitation: smooth, divergence-free,
finite-energy, axisymmetric pure-swirl initial velocities can have uniformly
bounded energy and enstrophy, bounded lifted quartic mass bounded away from
zero, and bounded lifted Fisher ratio, while their centered curvature tends
to infinity. The example below has exactly fixed energy after multiplication
by a scalar and satisfies `H_k/k^2 -> 32`.

The obstruction concerns an instantaneous upper bound on the curvature
receiver. It does not obstruct every time-integrated estimate or prove that
the actual viscous covariance is large. In fact the example has zero initial
meridional strain, so its initial viscous covariance vanishes.

The concurrent positive Hessian identity is already in
`NS-11-CURVATURE-HESSIAN_POSITIVE_NORM_RECEIVER_20261207.md`, introduced at
`60548bfb6f9e42f1d2274ea91698da28b4687508`. It is reused here, not claimed
as a new identity. The new weighted inequality in Section 3 reduces its
two positive moments to one weighted Hessian moment, without replacing that
moment by an unweighted Sobolev norm.

Other dependencies at the stated base are:

- `NS-11_CENTERED_CURVATURE_RECEIVER_20261207.md`, merged by PR #1551 at
  `05a46ad3aa8c991742006fda0529161370c42d1b`;
- `NS-11-CURVATURE_WHOLE_VISCOUS_VARIANCE_DEBT_20261207.md`, merged by
  PR #1536 at `a43073d9473473ad1b50ecf9db5f526ab5ce14c4`.

The two curvature notes use equivalent conventions: the present normalized
curvature `H` satisfies `Var_4(B)=nu^2 H`. The positive Hessian note instead
uses its letter `H` for an **unnormalized weighted Hessian integral**. We
call that integral `Q` below to avoid identifying different quantities.

## 2. Definitions and scope

Let real, nonzero `eta` be Schwartz on `R^d`. Write

\[
Z=\int\eta^4,\qquad I=\frac1Z\int\eta^2|\nabla\eta|^2,
\]

\[
W=12|\nabla\eta|^2+8\eta\Delta\eta+12I\eta^2,
\qquad H=\frac1Z\int W^2.
\tag{1}
\]

These definitions make sense at zeros of `eta` and for sign-changing fields.
All derivatives in (1) are full Euclidean derivatives in the stated
dimension. Decay makes every integration by parts below legitimate. A
weaker function class is possible only if all displayed integrals and
boundary terms are justified separately.

Set

\[
J=\int|\nabla\eta|^4,\qquad
Q=\int\eta^2|D^2\eta|_F^2.
\]

The previously merged positive Hessian identity and centering give

\[
\boxed{H=\frac{64Q+80J}{Z}-144I^2.}
\tag{2}
\]

Indeed, if `W_0=12|grad eta|^2+8 eta Delta eta`, then
`integral eta^2 W_0=-12IZ`. Hence adding `12I eta^2` subtracts
`144I^2 Z` from its squared norm. The merged identity evaluates the
remaining squared norm as `64Q+80J`.

The Q5 receiver in dimension five reads

\[
m'\ge m^2+P-\frac{\nu^2 H}{28},\qquad
P=\langle\Pi-\eta^2\rangle_4.
\tag{3}
\]

Using (3) along a solution requires all PDE, boundary-flux, time-regularity,
observer, and same-trajectory assumptions in the dependencies. This note
proves spatial facts and provides no propagation of those assumptions.

## 3. A single weighted Hessian moment suffices

For every dimension `d>=1` and the class above,

\[
\boxed{J\le(d+8)Q.}
\tag{4}
\]

**Proof.** Put `g=grad eta`. Integrating a divergence gives

\[
0=\int\operatorname{div}(\eta|g|^2g)
 =J+\int\eta D^2\eta:(|g|^2\mathrm{Id}+2g\otimes g).
\]

For the symmetric tensor `F=|g|^2 Id+2g tensor g`, direct contraction gives

\[
|F|_F^2=(d+8)|g|^4.
\]

Cauchy--Schwarz therefore yields `J<=sqrt(Q) sqrt((d+8)J)`.
If `J=0` the result is immediate; otherwise division and squaring prove
(4). No positivity of `eta` was used. For a nonzero Schwartz function,
`J=0` cannot occur, but treating it separately avoids a division assumption.

Combining (2) and (4) yields

\[
H\le\frac{(80d+704)Q}{Z}-144I^2
\le\frac{(80d+704)Q}{Z}.
\tag{5}
\]

In dimension five this is

\[
\boxed{H\le1104\,\frac QZ,\qquad
\frac{\nu^2H}{28}\le\frac{276\nu^2}{7}\frac QZ.}
\tag{6}
\]

The constant `1104` is sufficient; optimality is not claimed. Equality in
the Cauchy--Schwarz step would require the tensor fields
`eta D^2 eta` and `F` to be oppositely proportional by one constant in
`L^2`; no nonzero decaying equality example in dimension five is asserted.

This is a different sufficient input from the existing estimate
`H<=784 ||eta||_infinity^2 ||D^2 eta||_2^2/Z`. Since
`Q<=||eta||_infinity^2 ||D^2 eta||_2^2`, (6) has a larger constant when
both are converted to that same unweighted norm. Its possible advantage is
retaining the local factor `eta^2` inside the Hessian integral. Neither
estimate bounds its input along an actual solution.

## 4. An explicit high-frequency family in five dimensions

Let `X=(y,z)` with `y in R^4`, `z in R`, and, for integers `k>=2`, define

\[
\psi(X)=e^{-|X|^2/2},\qquad
b_k(z)=1+\frac{\cos(kz)}k,\qquad \eta_k=\psi b_k.
\tag{7}
\]

The fields are smooth, strictly positive, and Schwartz. With
`Z_0=integral psi^4=(pi/2)^(5/2)`,

\[
\frac{Z_0}{16}\le Z_k\le\frac{81Z_0}{16},
\qquad Z_k/Z_0\longrightarrow1.
\tag{8}
\]

The bounds follow from `1/2<=b_k<=3/2`; convergence follows directly
from uniform convergence of `b_k` to one. Put `c=cos(kz)`, `s=sin(kz)`.
Direct differentiation gives

\[
\nabla\eta_k=-\psi(b_kX+s e_z),
\quad
\Delta_5\eta_k=\psi[(|X|^2-5)b_k+2zs-kc].
\tag{9}
\]

Every first derivative is bounded pointwise by a fixed polynomial times
`psi`, independently of `k`. In particular `I_k` is bounded. In fact

\[
\boxed{I_k\longrightarrow\frac74.}
\tag{10}
\]

To see the constant, expand

\[
\eta_k^2|\nabla\eta_k|^2
=\psi^4[b_k^4|X|^2+2b_k^3z\sin(kz)+b_k^2\sin^2(kz)].
\]

The first normalized term tends to `E_0|X|^2=5/4`. The middle term
tends to zero. The last tends to `1/2`, by the Gaussian Fourier identity

\[
E_0[e^{itz}]=e^{-t^2/8},\qquad
E_0[z^j e^{itz}]=i^{-j}\frac{d^j}{dt^j}e^{-t^2/8}.
\tag{11}
\]

Here `E_0` is expectation for density `psi^4/Z_0`. Equation (11) also
justifies every oscillatory limit used below.

Substitution of (9) into (1) shows

\[
W_k=-8k\psi^2\cos(kz)+R_k,\qquad
\sup_{k\ge2}\|R_k\|_2<\infty.
\tag{12}
\]

For clarity, the uncentered term divided by `psi^2` is exactly

\[
W_{0,k}/\psi^2=(20|X|^2-40)b_k^2
 +40b_kz s+12s^2-8k b_kc.
\tag{13}
\]

In its last term `-8k b_k c=-8k c-8c^2`. The remaining terms and
`12I_k b_k^2` have a uniform polynomial Gaussian `L^2` majorant, proving
(12). Therefore the cross term divided by `k^2` is `O(1/k)`, and

\[
\boxed{\frac{H_k}{k^2}
\longrightarrow64\lim_{k\to\infty}
 E_0[\cos^2(kz)]=32.}
\tag{14}
\]

Indeed `E_0 cos^2(kz)=(1+exp(-k^2/2))/2`. This proof controls the
remainder in an actual norm; it does not identify an oscillatory sample
average with an integral.

The extra derivative is visible directly in the proposed weighted input.
The only Hessian component with an unbounded leading term is
`partial_zz eta_k=-k psi cos(kz)+O(psi(1+|X|^2))`; all other components
have uniform polynomial Gaussian bounds. Consequently
`Q_k/(Z_k k^2)->1/2`, consistently with (2), since `J_k/Z_k` and `I_k`
remain bounded. The required weighted second-derivative information is
not supplied by the bounded first derivatives.

## 5. Three-dimensional admissible initial velocities

With physical coordinates `(x_1,x_2,z)` and `r^2=x_1^2+x_2^2`, let

\[
u_k=(-x_2,x_1,0)e^{-(r^2+z^2)/2}
       \left(1+\frac{\cos(kz)}k\right).
\tag{15}
\]

This is a globally smooth axisymmetric pure-swirl velocity, including on
the axis. Its divergence is zero: the two radial derivatives cancel.
Its swirl is `u_k^theta=r eta_k(r,z)`, so `eta=u^theta/r` agrees with
the five-dimensional lift in (7). The three-dimensional and lifted measures
are different; no physical energy is computed using five-dimensional
quartic mass.

Let `mathcal E_k=||u_k||_L2(R3)^2`, twice the kinetic energy. Exact
three-dimensional Gaussian integration gives

\[
\frac{\mathcal E_k}{\pi^{3/2}}
=e_k:=1+\frac2k e^{-k^2/4}
 +\frac{1+e^{-k^2}}{2k^2}.
\tag{16}
\]

Let `mathcal D_k=||grad u_k||_L2(R3)^2`. A separate calculation gives

\[
\frac{\mathcal D_k}{\pi^{3/2}}
=d_k:=3+\frac5{4k^2}
 +\left(\frac5k+\frac k2\right)e^{-k^2/4}
 +\frac5{4k^2}e^{-k^2}.
\tag{17}
\]

For example, before taking the one-dimensional Gaussian expectation of
variance `1/2`, its integrand is
`(2+z^2)b_k^2+2z b_k sin(kz)+sin^2(kz)`.
This checks the physical gradient factors independently of the lifted
calculation. Incompressibility and decay imply
`||curl u_k||_2^2=mathcal D_k`, by integration by parts. Thus physical
enstrophy, defined as half the vorticity square integral, is `mathcal D_k/2`.

Set `a_k=e_k^(-1/2)` and `v_k=a_k u_k`. Then

\[
\|v_k\|_2^2=\pi^{3/2}\quad\hbox{for every }k,
\qquad
\|\nabla v_k\|_2^2=\pi^{3/2}d_k/e_k\longrightarrow3\pi^{3/2}.
\tag{18}
\]

The positive constants `a_k` are bounded above and below and tend to one.
Nonzero scalar multiplication of `eta` leaves `I` and `H` exactly
unchanged: `Z` and `integral W^2` both acquire the fourth power of the
scalar. It also preserves the uniform lower and upper bounds on `Z`.
Consequently the fixed-energy fields still obey (10) and (14). The
circulation `r u^theta=r^2 eta`, velocity, and first velocity derivatives
also have uniform pointwise polynomial Gaussian bounds.

All fields in (15) and (18) are valid smooth finite-energy incompressible
initial data. This note does not assert that they evolve to singularities.
At the initial time their meridional velocity and its strain `A` vanish.
Thus `alpha=A+m=0`, `Var_4(A)=0`, and the original viscous contribution
`V=0`, even though `H_k` diverges. The curvature-only lower bound in (3)
can be conservative on admissible initial data.

## 6. Exact validation and remaining implication

Run the optional symbolic check with the already available SymPy package:

```bash
python3 -B research/check_q5_curvature_low_order.py
```

The checker derives Gaussian Fourier moments, verifies (9), computes all
frequency coefficients of `Z_k`, the Fisher numerator, and the uncentered
curvature square, and checks the limits in (10) and (14). Independent
Hessian differentiation and Gaussian integration also verify (2) at every
frequency of this five-dimensional family. The checker further verifies
the independent three-dimensional energy/enstrophy formulas, the tensor
contraction in (4), and exact polynomial examples with zero boundary
terms. It does not make a floating-point asymptotic fit or add a production
dependency. These controls support the displayed algebra, not an actual
PDE certificate.

Nine checks pass in normal and `-OO` Python. `git diff --check` passes.

The family disproves an upper-bound principle that would bound `H`
uniformly on classes with only the uniform low-order controls just listed.
It does not rule out estimates using additional derivative information,
an initial curvature hypothesis, time smoothing, dynamical cancellation,
or time-integrated budgets. In particular, a large instantaneous value
need not imply a large integral over a frequency-dependent short time.

The useful next obligation is a same-trajectory estimate for `Q/Z` (or a
sharper conditional curvature quantity), together with the pressure/swirl
source, strong enough to produce a signed Picone witness. Equation (6)
identifies one sufficient weighted input. Neither that budget nor a
finite-time breakdown follows from bounded initial energy/enstrophy.
