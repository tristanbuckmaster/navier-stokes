# NS-11: use the swirl value range in the physical curvature receiver

Date: 2026-12-07 UTC. Task: `NS-MATH-CONTINUATION-20261207-0557`.
Base: `49d364a3d03ff65257a266aa91ae5e022dc8b983`.
Evidence: R1 conditional spatial estimate and PDE sign propagation, with
exact field-integration controls. No same-trajectory budget or blow-up.

## 1. Result

Let a nonzero real swirl lift `eta` on full `R^5` satisfy the spatial
hypotheses below and a certified pointwise range `l <= eta <= u`, where
`l <= 0 <= u` and `l < u`. Put

\[
M=\max(-l,u),\qquad L=u-l,\qquad
Z=\int\eta^4,\qquad S^2=\int|D^2\eta|_F^2.
\]

Use the normalized quartic curvature of the centered receiver:

\[
I=Z^{-1}\int\eta^2|\nabla\eta|^2,\quad
W=8\eta\Delta_5\eta+12|\nabla\eta|^2+12I\eta^2,\quad
\mathcal H=Z^{-1}\int W^2.
\tag{1}
\]

Then

\[
\boxed{\int|\nabla\eta|^4\le\frac94 L^2 S^2,\qquad
\mathcal H\le\frac{64M^2+180L^2}{Z}S^2.}
\tag{2}
\]

For one-signed swirl, a range `[0,M]` or `[-M,0]` gives

\[
\boxed{\frac{\nu^2\mathcal H}{28}
\le\frac{61\nu^2}{7Z}M^2S^2.}
\tag{3}
\]

This improves the existing coefficient `28` to `61/7` using the same
amplitude, mass, and Hessian enclosures plus the sign assumption. The
ratio is exactly `61/196`, a reduction of `135/196` (about 68.9 percent)
in this sufficient curvature-debt cap. It is not a statement that the
actual viscous debt has changed, and neither constant is claimed optimal.
The old estimate is recovered for the symmetric range `[-M,M]`. For
every range containing zero, `L <= 2M`, so (2) is never worse than the
old estimate using the same enclosing amplitude `M`.

In the existing quartic inequality `m' >= m^2 + P - nu^2 H/28`, this
reduces one sufficient upper bound on the nonnegative debt. It leaves
the pressure/swirl source `P` and all actual-trajectory inputs open.

## 2. Spatial hypotheses and proof of the shifted estimate

Schwartz `eta` is a sufficient class in any dimension `d >= 1`; the Q5
application uses `d=5`. All derivative norms below are Cartesian. The
extension to `H^2(R^d) intersect L^infinity(R^d)` is explained below.
Since a continuous decaying nonzero function takes values arbitrarily
close to zero, a global range enclosure must contain zero. An enclosure
bounded away from zero cannot be substituted for a global one merely
because it holds in a computational core.

For any constant `c`, integrate

\[
\operatorname{div}\big((\eta-c)|\nabla\eta|^2\nabla\eta\big)
=|\nabla\eta|^4+(\eta-c)
\big(\Delta\eta|\nabla\eta|^2+
      2D^2\eta(\nabla\eta,\nabla\eta)\big).
\]

The boundary term vanishes. This does **not** require `eta-c` to decay
or belong to `L^2`: the vector being integrated contains three first
derivatives, which decay rapidly. Equivalently, with a smooth cutoff
`chi_R` and `|grad chi_R| <= C/R`, the boundary error is at most

\[
\frac{C(M+|c|)}R\int_{R\le|x|\le2R}|\nabla\eta|^3\longrightarrow0.
\tag{4}
\]

Write `J=integral |grad eta|^4`. Cauchy--Schwarz and the Frobenius
bound `|D^2 eta(v,v)| <= |D^2 eta|_F |v|^2` imply

\[
J\le\|\eta-c\|_\infty
\big(\|\Delta\eta\|_2+2\|D^2\eta\|_2\big)\sqrt J.
\tag{5}
\]

On full Euclidean space, `||Delta eta||_2=||D^2 eta||_2`: either integrate
mixed second derivatives by parts or compare their Fourier multipliers.
The value `c=(l+u)/2` gives `||eta-c||_infinity <= L/2`. If `J=0`, the
claim is immediate; otherwise division by `sqrt J` and squaring yields
the first part of (2). No derivative or boundary condition was applied
to the shifted field as an `L^2` function.

For completeness, the same estimate holds for real
`eta in H^2 intersect L^infinity` with the range enclosure. Cut off
using a cutoff between zero and one, then mollify with a nonnegative
unit-mass mollifier. Because zero belongs to `[l,u]`, these approximants
remain in the same interval, converge in `H^2`, and are smooth compactly
supported. The bound just proved and weak lower semicontinuity give
`grad eta in L^4` and the first inequality. To pass the curvature
identity, apply the unshifted version of (5) to differences of
approximants; their uniform amplitude is bounded and their Hessians
are Cauchy in `L^2`. Their gradients are therefore Cauchy in `L^4`.
The approximants also converge in `L^4` by the bounded amplitude and
`L^2` convergence. Along a pointwise-convergent subsequence,
`eta_n D^2 eta_n -> eta D^2 eta` in `L^2`, by dominated convergence
for the fixed limiting Hessian and strong convergence of the Hessians.
These facts pass every term of (1) and the identity below to the limit.

## 3. Curvature identity and exact coefficient

The merged positive Hessian identity gives

\[
Z\mathcal H
=64\int\eta^2|D^2\eta|_F^2
+80\int|\nabla\eta|^4-144I^2Z.
\tag{6}
\]

It follows by two integrations by parts, and applies across zeros and
sign changes of `eta`; it contains no division by `eta`. In (6), use
`integral eta^2 |D^2 eta|^2 <= M^2 S^2`, the first part of (2), and
discard the favorable subtraction. The coefficient is

\[
64M^2+80(9L^2/4)=64M^2+180L^2,
\]

proving the second part of (2). One-signed swirl allows `L=M`, giving
`244/28=61/7` in (3). Negative one-signed swirl gives exactly the same
bound because the curvature is invariant under `eta -> -eta`.

The range need not be sharp. Wider certified intervals give valid but
weaker bounds. Range midpoints never alter the swirl variable in the
PDE or the definitions of `Z,I,W`; they occur only in the divergence
identity used to estimate the fourth-gradient integral.

At zero viscosity, the debt in (3) is zero as an algebraic limit.
Nonzero decaying fields have `Z>0` and nonzero Hessian norm. No
nonzero equality case or sharpness assertion for (2) is supplied.

## 4. Why a one-signed initial swirl retains its sign

Assume an actual classical axisymmetric unforced Navier--Stokes
trajectory on a compact interval, smooth through the axis, whose lift
satisfies

\[
\partial_t\eta+U\cdot\nabla_5\eta+2A\eta=\nu\Delta_5\eta,
\qquad \nu>0,\quad A=u^r/r.
\tag{7}
\]

For this comparison argument, assume bounded classical coefficients
`U,A`, bounded `eta`, and sufficient spatial decay or the usual
whole-space comparison limit. Smooth rapidly decaying fields meet
these sufficient assumptions on any interval on which the indicated
norms stay finite. These are hypotheses, not conclusions from kinetic
energy alone.

Let `a(t)=||A_-(t)||_infinity` and `B(t)=2 integral_0^t a(s) ds`.
The transformed field `v=e^{-B} eta` obeys

\[
v_t+U\cdot\nabla v-\nu\Delta v+(2A+2a)v=0,
\qquad 2A+2a\ge0.
\tag{8}
\]

The parabolic comparison principle against zero preserves `eta>=0`
from nonnegative initial data. Applying the same argument to `-eta`
preserves nonpositivity. Comparison against the constant initial
amplitude also yields the conditional estimate

\[
\|\eta(t)\|_\infty
\le\|\eta(0)\|_\infty
\exp\!\left(2\int_0^t\|A_-(s)\|_\infty\,ds\right).
\tag{9}
\]

One direct proof of the whole-space comparison is to apply it on
increasing balls with a vanishing boundary tolerance, then let the
tolerance tend to zero; bounded coefficients and the stated decay
justify this limit. Thus the sign hypothesis can be propagated on a
smooth trajectory, while the amplitude cap in (3) remains an additional
quantitative input. Formula (9) does not establish a small or bounded
critical strain integral near a putative breakdown time.

## 5. Improved physical enstrophy bridge

Keep the exact angular normalization of PR #1581. In reduced physical
variables,

\[
z=\int r^3\eta^4\,dr\,dz,\quad
o=\frac12\int r|\omega|^2\,dr\,dz,\quad
\sigma=\int r\,\omega\cdot S(u)\omega\,dr\,dz,
\]

and `d=integral r |grad omega|^2 dr dz`, using Cartesian derivatives.
The same smooth-axis and integration hypotheses give

\[
Z=2\pi^2z,\qquad
\|D^2\eta\|_2^2\le2\pi^2d,\qquad
o'=\sigma-\nu d.
\tag{10}
\]

Suppose throughout `[s,t]` that `z>=z_*>0` and the same range
`l<=eta<=u` holds. Suppose certified directional bounds give
`o(s)<=o_+`, `o(t)>=o_->=0`, and `integral_s^t sigma <= b`. Set
`D_*=o_+-o_-+b`. Nonnegative dissipation requires `D_*>=0`. Combining
(2) and (10) gives

\[
\boxed{\int_s^t\frac{\nu^2\mathcal H}{28}
\le\frac{\nu(64M^2+180L^2)}{28z_*}D_*.}
\tag{11}
\]

For one-signed swirl this is `61 nu M^2 D_*/(7 z_*)`, in place of
`28 nu M^2 D_*/z_*`. No cell-width multiplier belongs in (11): the
stretching and dissipation budgets are already time integrals. Terminal
enstrophy enters with a favorable minus sign and therefore requires a
lower, not upper, bound. The signed stretching term still requires an
upper bound on the same actual trajectory; no monotonic enstrophy
assumption is introduced.

For the synthetic exact data `nu=2/3`, `z_*=4`, `0<=eta<=3`,
`o_+=5`, `o_-=1/2`, and `b=-1/3`, the old cap is `175` and (11) gives
`1525/28`. This is a comparison of conditional arithmetic budgets only;
no field or Navier--Stokes trajectory realizing these data is asserted.

## 6. Implementation, validation, and remaining obligation

`q5_oscillation_curvature.py` contains a spatial receiver and a reduced
physical-enstrophy receiver for (2) and (11). Inputs are exact rationals;
float/bool values, a range excluding zero, a zero-width range, negative
norm bounds, and contradictory negative dissipation budgets are
rejected. It verifies neither the enclosures nor the PDE hypotheses.
All input, same-trajectory, construction, and blow-up validation flags
remain false. The old general-purpose adapter is unchanged.

```bash
python3 -B research/test_q5_oscillation_curvature.py
python3 -B -OO research/test_q5_oscillation_curvature.py
git diff --check
```

Seven tests include independent compact-polynomial integrations in
dimensions one, two, and five, both signs, a sign-changing field, and
arbitrary nondecaying constant shifts in the integration identity. They
also check range/enclosure directions, exact recovery of the old
symmetric-range cap, the physical reduction factor, invalid inputs,
and the different spatial/time-integrated NS scaling exponents. The
field controls integrate the original Laplacian and mixed derivative
terms rather than assuming the positive Hessian identity. These are
regressions of the analytic result, not computational PDE certificates.

Dependencies at the pinned base:

- `NS-11_CENTERED_CURVATURE_RECEIVER_20261207.md`: normalized curvature
  and the conditional quartic Riccati inequality.
- `NS-11-CURVATURE-HESSIAN_POSITIVE_NORM_RECEIVER_20261207.md`,
  introduced at `60548bfb6f9e42f1d2274ea91698da28b4687508`: identity
  (6) and the old sufficient coefficient.
- `NS-11_PHYSICAL_ENSTROPHY_CURVATURE_BRIDGE_20261207.md`, merged
  at the stated base: (10), the physical domain, and regularity inputs.

The next missing inputs remain compatible pressure/swirl, signed
stretching, amplitude, and positive-mass bounds on one smooth unforced
trajectory with admissible initial data. Propagation of sign and a
smaller sufficient debt coefficient do not provide those estimates,
construct a trajectory, or prove finite-time Navier--Stokes breakdown.
