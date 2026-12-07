# NS-11: the physical enstrophy input to the curvature budget

Date: 2026-12-07 UTC. Task: `NS-11-PHYSICAL-ENSTROPHY-BRIDGE-20261207`.
Base: `903e4f3dd8eb8c1be951042b284f319ad0b97edf`.
Evidence: R1 conditional PDE estimate and exact kinematic identities, with
independent arithmetic and Cartesian controls. No stretching closure.

## 1. Result and dependencies

The existing Q5 curvature receiver can use a physically normalized
enstrophy-production budget on the same actual axisymmetric trajectory.
The bridge is

\[
\boxed{\int_s^t\frac{\nu^2H}{28}\,d\tau
\le \frac{28\pi\nu M_*^2}{Z_*}
\left[\Omega(s)-\Omega(t)+\int_s^t\Sigma\,d\tau\right].}
\tag{1}
\]

Here `H` is the normalized lifted curvature, `Z=integral_R5 eta^4>=Z_*>0`,
`||eta||_infinity<=M_*`, `eta=u^theta/r`,
`Omega=1/2 integral_R3 |omega|^2`, and
`Sigma=integral_R3 omega.S.omega`, with `S` the symmetric velocity gradient.
The assumptions and proof are below. In particular the stretching integral
is an additional, unclosed actual-PDE input; it has not been bounded by
initial energy in this note.

The source inequality remains `m'>=m^2+P-nu^2 H/28`. This note supplies
one conditional budget for its curvature term, leaving the pressure/swirl
source `P` separate. No profile, trajectory, or blow-up witness is produced.

Dependencies, all in the stated base:

- `NS-11-CURVATURE-HESSIAN_POSITIVE_NORM_RECEIVER_20261207.md`, introduced
  at `60548bfb6f9e42f1d2274ea91698da28b4687508`, proves
  `nu^2 H/28<=28 nu^2 ||eta||_infinity^2 ||D^2 eta||_2^2/Z`.
- `NS-11_CENTERED_CURVATURE_RECEIVER_20261207.md`, PR #1551,
  merge `05a46ad3aa8c991742006fda0529161370c42d1b`, specifies the normalized
  `H`, quartic observer, and all starting moment assumptions.
- `NS-11_CURVATURE_LOW_ORDER_OBSTRUCTION_20261207.md`, PR #1562,
  merge `903e4f3dd8eb8c1be951042b284f319ad0b97edf`, proves why uniform
  low-order initial bounds alone do not bound instantaneous `H`.

The estimate used here has coefficient 28 from the unweighted Sobolev
receiver. The alternative weighted Hessian bound from the last dependency
has a different coefficient and is not substituted into (1).

## 2. Class, domains, and normalization

Assume a classical, unforced, incompressible Navier--Stokes solution of
viscosity `nu>0` on the closed time interval `[s,t]`, in full `R^3`.
Assume it is axisymmetric and smooth across `r=0`. Its swirl component is

\[
w=u^\theta e_\theta=(-x_2,x_1,0)\eta(r,z).
\]

For a sufficient spatial class, assume the velocity, vorticity, lifted
scalar `eta(Y)=eta(|y|,z)` on `R^4 x R`, and the derivatives used below
are smooth and rapidly decaying, with time regularity and integrable
majorants sufficient to differentiate enstrophy and integrate its balance.
The quotient `u^theta/r` is interpreted through its smooth extension at
the axis. Assume the lifted field and its derivatives have that smooth
extension; no quotient is evaluated at zero in a numerical routine.

These assumptions guarantee all integrations by parts below, including
vanishing axis and infinity fluxes. Weaker function classes require those
facts to be proved separately. Finite kinetic energy by itself is not the
entire hypothesis set. Application to the Q5 scalar receiver also requires
the observer and quartic moment assumptions of the dependencies.

Rapid decay is a convenient sufficient class, not a requirement on every
admissible Navier--Stokes solution. Another sufficient class for the
**bridge itself** is a smooth axisymmetric solution across the axis with
`u in C([s,t];H^3(R^3)) intersect C^1([s,t];H^1(R^3))`, and its smooth
radial lift `eta in C([s,t];H^2(R^5)) intersect L^infinity([s,t] x R^5)`,
with the stated positive quartic-mass lower bound. The Q5 observer/moment
hypotheses remain separate and are not asserted to follow from this class.

Here `omega in C_t H^2` and `partial_t omega in C_t L^2` justify
differentiating enstrophy. The embedding `H^3(R^3) subset W^{1,infinity}`
and the displayed Sobolev norms make the transport, stretching and
diffusion pairings integrable; their integrations by parts follow by
cutoffs or density. In the lift, `H^2 intersect L^infinity` implies
`eta in L^4` and `grad eta in L^4`. The latter follows by approximation
from the merged estimate
`||grad eta||_4^4<=9 ||eta||_infinity^2 ||D^2 eta||_2^2`.
One may first cut off and mollify with uniformly bounded amplitude and
convergence in `H^2`; the same estimate on differences yields convergence
of the gradients in `L^4`. A subsequence converges pointwise, so dominated
convergence also gives convergence of `eta D^2 eta` in `L^2`.
Consequently the curvature norm inequality passes to this class.
The full-space identity `||D^2 eta||_2=||Delta eta||_2` holds in `H^2`
by the Fourier transform, and the smooth-axis vector identity (2) remains
valid. These facts prove (3)--(6) without requiring spatial Schwartz decay.

Write full-volume quantities

\[
D=\int_{\mathbb R^3}|\nabla\omega|^2
 =\int_{\mathbb R^3}|\Delta u|^2,\qquad
Z=\int_{\mathbb R^5}\eta^4.
\]

The equality defining `D` uses incompressibility, `omega=curl u`,
`div omega=0`, and vanishing boundary terms. Every derivative norm is the
Cartesian norm, including the connection terms that appear when a vector
is represented in cylindrical coordinates.

## 3. Exact swirl Laplacian bridge

For axisymmetric scalars,

\[
\Delta_5\eta=\eta_{rr}+\frac3r\eta_r+\eta_{zz}.
\]

Cartesian product differentiation gives the vector identity

\[
\boxed{\Delta_3 w=(-x_2,x_1,0)\Delta_5\eta
 =r(\Delta_5\eta)e_\theta.}
\tag{2}
\]

For example `Delta_3(x_1 eta)=x_1 Delta_3 eta+2 partial_1 eta`,
and `partial_1 eta=x_1 eta_r/r`; the additional term changes the radial
coefficient from `1/r` to `3/r`. Smoothness extends the identity across
the axis.

The angular measure is `2pi` in physical `R^3`, and the area of the
unit three-sphere in the lifted `R^4` radial variable is `2pi^2`.
Consequently

\[
\int_{\mathbb R^5}|D^2\eta|_F^2
=\int_{\mathbb R^5}|\Delta_5\eta|^2
=\pi\int_{\mathbb R^3}|\Delta_3w|^2
\le\pi D.
\tag{3}
\]

The first equality follows from twice integrating mixed second
derivatives by parts. The second follows from (2) and the two angular
measures. For the inequality, the Laplacian of an axisymmetric meridional
velocity remains meridional and is pointwise orthogonal to the swirl
Laplacian. Thus `|Delta u|^2=|Delta w|^2+|Delta(u-w)|^2`.
No pressure estimate or assumption of pure swirl is needed for (3).

Applying the merged Sobolev curvature bound gives

\[
\frac{\nu^2 H}{28}
\le28\pi\nu^2\frac{\|\eta\|_\infty^2}{Z}D.
\tag{4}
\]

## 4. Enstrophy balance and time-cell bound

Curling the unforced Navier--Stokes equation yields

\[
\partial_\tau\omega+u\cdot\nabla\omega
=(\omega\cdot\nabla)u+\nu\Delta\omega.
\]

Multiply by `omega` and integrate. The transport integral vanishes by
incompressibility and decay; diffusion gives `-nu D`; the skew part of
`grad u` contributes zero to the quadratic stretching term. Hence

\[
\Omega'=\Sigma-\nu D,
\qquad
\nu\int_s^tD=\Omega(s)-\Omega(t)+\int_s^t\Sigma\ge0.
\tag{5}
\]

Combining (4), the cell bounds `||eta||_infinity<=M_*` and `Z>=Z_*`,
and (5) proves (1). The terminal enstrophy is subtracted; a certified
lower bound on it is favorable. The stretching term is signed and must
be bounded above in the correct direction. An upper bound for terminal
enstrophy cannot be used in the favorable subtraction.

Equation (5) is an actual-trajectory identity, not a closed upper bound
for stretching. If its right side is not bounded, (1) has no finite
quantitative content. No claim of monotonic enstrophy is made.

## 5. Exact rational implementation with reduced integrals

To avoid approximating angular constants, define

\[
z=\int_0^\infty\int_{\mathbb R}r^3\eta^4\,dz\,dr=Z/(2\pi^2),
\]

\[
o=\frac12\int r|\omega|^2\,dr\,dz=\Omega/(2\pi),\qquad
\sigma=\int r\,\omega\cdot S\omega\,dr\,dz=\Sigma/(2\pi),
\]

\[
d=\int r|\nabla\omega|^2\,dr\,dz=D/(2\pi).
\]

For full Cartesian norms these are exactly the same physics with the
angular constants removed. They obey `o'=sigma-nu d`. On a cell, suppose
exact rational enclosures supply `z>=z_*>0`, `||eta||_infinity<=M_*`,
`o(s)<=o_+`, `o(t)>=o_->=0`, and `integral sigma<=b`. Then

\[
d_*:=o_+-o_-+b\ge0,\qquad
\boxed{\int_s^t\frac{\nu^2H}{28}
\le\frac{28\nu M_*^2}{z_*}\,d_*.}
\tag{6}
\]

The adapter `q5_physical_enstrophy_bridge.py` implements (6), rejects
float/bool inputs and inconsistent negative `d_*`, and keeps all input,
trajectory, and blow-up validation flags false. It checks arithmetic and
the displayed necessary sign conditions, not whether a physical field
realizes the supplied data. A nonnegative output does not certify the
rest of the hypotheses.

Under the NS scaling, `z` has degree three, `M_*` degree two, and both
`o` and `integral sigma dt` degree one. The right side of (6) has degree
two, matching the integral of a Riccati source of degree four over a
time interval of degree minus two. No additional cell-width factor belongs
in (6); the dissipation and stretching quantities are already integrals.

## 6. Validation and next missing input

```bash
python3 -B research/test_q5_physical_enstrophy_bridge.py
python3 -B -OO research/test_q5_physical_enstrophy_bridge.py
git diff --check
```

Six checks cover signed stretching, all enclosure directions, NS scaling,
invalid/inconsistent input, independent Gaussian angular normalization,
and Cartesian differentiation of three smooth swirl fixtures. The last
symbolic check uses optional SymPy; the production adapter uses only
exact rational arithmetic from the existing receiver. The Gaussian
fixture has `||Delta w||_2^2=(35/4)pi^(3/2)` and
`||D^2 eta||_2^2=(35/4)pi^(5/2)`, checking the factor `pi` in (3).

The remaining research inputs are quantitative bounds on the signed
stretching integral, the swirl amplitude, and a positive lifted quartic
mass lower bound, all on the same actual trajectory and interval. The
pressure/swirl budget remains separate. The low-order obstruction does
not by itself refute a time-integrated bound such as (6), but neither
does the energy law provide its missing stretching input. This bridge
connects physical enstrophy diagnostics to a receiver; it does not prove
finite-time breakdown.
