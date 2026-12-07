# The second quartic derivative at a pure-swirl launch

Date: 2026-12-07 UTC. Task: `NS-11-PURE-SWIRL-SECOND-DERIVATIVE-20261207-0646`.
Base: `9a26de1`. Evidence: R1 analytic identity for an actual local solution.
No sign of the second derivative or quantitative persistence time is asserted.

## 1. Statement and sufficient regularity

Let `eta0(r,z)` be a real nonzero scalar with a smooth Schwartz radial lift
to `R^4 x R`, and start the unforced three-dimensional Navier--Stokes
equations at viscosity `nu>0` from

\[
u_0=(-x_2,x_1,0)\eta_0(r,z),\qquad r^2=x_1^2+x_2^2.
\]

Take the actual axisymmetric local solution with canonical whole-space
pressure `p=RiRj(ui uj)`, and set `A=u^r/r`, `Pi=p_r/r`. For example,
standard local high-Sobolev theory supplies
`u in C_t H10(R3) intersect C1_t H8(R3) intersect C2_t H6(R3)`.
Bounded reflection/Cartesian projections and
`Delta3(v h)=v Delta5 h`, for `v=(x_1,x_2,0)` or `(-x_2,x_1,0)`,
give the same temporal Sobolev regularity for lifted `A,eta` on `R^5`.
The norm identity is `||h||_L2(R5)^2=pi||v h||_L2(R3)^2`.
Density and even Sobolev norm equivalence justify this passage.
Since `H6(R5)` embeds into `L^infinity`, the following polynomial moments
are twice continuously differentiable by Holder's inequality:

\[
Z(t)=\int\eta^4,\qquad N(t)=\int A\eta^4,\qquad m_4(t)=-N(t)/Z(t).
\]

All unlabeled integrals in this note are over `R^5`; `Z(0)>0` persists
locally. These are sufficient hypotheses for the identity, with no
assumption that the initial Schwartz profile remains Schwartz.

Using only initial quantities, define

\[
f=\eta_0^2,\quad G=\eta_0\Delta_5\eta_0,\quad
T=(-\partial_z^2)(-\Delta_5)^{-1},\quad B=T f,
\quad Z=\int f^2,\quad C=\int f^2B.
\tag{1}
\]

The multiplier of `T` is `zeta^2/(|k|^2+zeta^2)` on `R^4 x R`.
In particular it is bounded, self-adjoint, and commutes with `Delta5`.
No division by `eta0` occurs, so zeros of the initial swirl cause no
singularity in the formulas. The first two derivatives are

\[
\boxed{m_4(0)=0,\qquad m_4'(0)=-C/Z,}
\tag{2}
\]

\[
\boxed{
m_4''(0)=\nu\left[
-\frac{\int f^2T(2G+\Delta_5 f)}{Z}
-\frac{8\int f G B}{Z}
+\frac{8C\int fG}{Z^2}
\right].}
\tag{3}
\]

Equation (3) is a complete second derivative at this initial slice,
including pressure, diffusion, the changing observer density, and its
normalization. The bracket has no sign assigned here.

## 2. Initial velocity and pressure derivatives

At the pure-swirl slice the meridional velocity and `A` vanish. The
lifted equations give

\[
\eta_t(0)=\nu\Delta_5\eta_0,\qquad f_t(0)=2\nu G,\qquad
A_t(0)=f-\Pi_0=T f.
\tag{4}
\]

The last identity follows from
`Delta3 p=(2+r partial_r)f`, hence `Delta5 Pi=Delta4 f` and
`Pi=(I-T)f`. It is an equality in lifted `L^2`. A direct justification
is to project the physical Schwartz force `(x_1,x_2,0)f` with Leray,
extract its radial vector component, and apply the norm identity above.
The difference from the multiplier solution is an `L^2` harmonic
function and therefore zero. The canonical pressure fixes the otherwise
irrelevant harmonic ambiguity.

The pressure derivative needs its own check: the solution does not remain
pure swirl. At time zero `u_t` has a meridional projected nonlinear force
and an azimuthal viscous component. Nevertheless, **the pressure from
their cross stress with the initial swirl vanishes exactly**. For any
axisymmetric meridional vector `v=v^r e_r+v^z e_z` and swirl vector
`w=w^theta e_theta`,

\[
(v\cdot\nabla)w+(w\cdot\nabla)v
=\left(v^r\partial_r w^\theta+v^z\partial_z w^\theta
+\frac{v^r w^\theta}{r}\right)e_\theta.
\]

This field is azimuthal with an axisymmetric coefficient, so its divergence
is zero. When `v,w` are divergence-free, this is exactly the double
divergence of their symmetric cross stress. The canonical Riesz pressure
of that stress is zero. Smoothness through the axis extends the formula
there; the Sobolev/decay class above justifies its distributional form.

The remaining derivative of the pressure comes entirely from the two
swirl factors. The pure-swirl pressure map is linear in `eta^2`, and so

\[
\Pi_t(0)=(I-T)f_t(0).
\tag{5}
\]

This identity allows signed `f_t`; positivity is not used in the linear
pressure calculation. Differentiate the actual radial equation

\[
A_t=-U\cdot\nabla A-A^2+\eta^2-\Pi+\nu\Delta_5 A,
\]

where `U` is the lifted meridional drift. At zero `U=A=grad A=0`,
so every differentiated transport/quadratic term vanishes. Equations
(4)--(5) then yield

\[
\boxed{A_{tt}(0)=T f_t(0)+\nu\Delta_5 T f
=\nu T(2G+\Delta_5 f).}
\tag{6}
\]

This is where the absence of an inviscid second-derivative term enters;
it is a cancellation at the initial slice, not an evolving pressure bound.

## 3. Differentiate the normalized observer

At time zero `N=0`, and (1), (4), (6) give

\[
N'=C,\qquad
Z'=2\int f f_t=4\nu\int fG
=-12\nu\int\eta_0^2|\nabla\eta_0|^2,
\]

\[
N''=\int f^2 A_{tt}+4\int f f_t A_t
=\nu\int f^2T(2G+\Delta_5f)+8\nu\int fGB.
\]

The Schwartz initial data justify the integration by parts in `Z'`.
The quotient rule at `N=0` is

\[
m_4''=-N''/Z+2N'Z'/Z^2,
\]

which proves (3). In particular the last term in (3) is required; treating
the quartic density as a fixed measure would miss both it and the middle
term.

## 4. What amplitude scaling does and does not say

Scale the initial swirl by `sqrt(S)` with any `S>0`, holding its shape
and `nu` fixed. Then `f,G,B` scale by `S`, `Z` by `S^2`, and `C` by
`S^3`. Consequently

\[
\boxed{m_{4,S}'(0)=S m_{4,1}'(0),\qquad
m_{4,S}''(0)=S m_{4,1}''(0)=\nu S\mathcal D[\eta_0],}
\tag{7}
\]

where `D` is the bracket in (3) for the unscaled profile. Thus the
relative initial slope `m4''(0)/m4'(0)`, when defined, does not grow
with `S`. It is incorrect to infer an inviscid `S^(3/2)` second-order
term at this special pure-swirl slice.

This cancellation gives no sufficient persistence duration. In the Euler
case `nu=0`, the amplitude symmetry is
`u_S(t)=sqrt(S)u_1(sqrt(S)t)`. The normalized observer therefore obeys
`m4,S(t)=sqrt(S)m4,1(sqrt(S)t)`. Whenever the third derivatives exist,

\[
m_{4,S}'''(0)=S^2 m_{4,1}'''(0).
\]

For the actual Riccati excess `R(t)=m4'(t)-m4(t)^2`,

\[
R(0)=m4'(0),\quad R'(0)=m4''(0),\quad
R''(0)=m4'''(0)-2m4'(0)^2.
\tag{8}
\]

The inviscid terms in the last expression scale by `S^2`. Neither their
sign nor their size is controlled by (3). Thus a zero or small first
relative slope does not bound the Taylor remainder or establish a
useful duration of positive excess. A future persistence argument must
control such higher derivatives or another complete same-trajectory
remainder estimate over the relevant time interval.

## 5. Independent Euler parity check

There is also a geometric verification of `m4''(0)=0` in Euler. Let
`J=diag(1,-1,1)` be reflection across a meridional plane, and let
`(Su)(x)=J u(Jx)`. For axisymmetric fields this leaves the meridional
part unchanged and reverses the swirl part. In particular `Su0=-u0`
for a pure-swirl initial datum.

On a two-sided smooth local Euler interval, both `Su(t)` and `-u(-t)`
solve Euler with initial velocity `-u0`. Uniqueness gives equality.
Hence the meridional velocity, and `A`, are odd in time, while the
swirl and `eta` are even. The normalized quartic observer is odd:

\[
m_4(-t)=-m_4(t).
\]

Every even derivative that exists vanishes at zero, including the one
in (3). This Euler parity does not assert time reversibility for positive
viscosity Navier--Stokes.

## 6. Dependencies and review

The pressure/Leray identity and legitimate lifted observer class are
reproduced here. They can be compared with
`NS-11_PURE_SWIRL_POSITIVE_QUARTIC_LAUNCH_20261207.md` at
published head `dfab96553f80fe6d88b2c5a599258151b95a99c0` (PR #1654), and the explicit actual
datum in `NS-11_EXPLICIT_FINITE_PURE_SWIRL_LAUNCH_20261207.md` at
published head `069ff450154fb189397ee3142fc6d54ea324fc1f` (PR #1655).
High-Sobolev local existence and classical symmetry/uniqueness are the
external analytic dependencies; for Navier--Stokes see T. Kato,
*Strong Lp-solutions of the Navier--Stokes equation in Rm, with applications
to weak solutions*, Math. Z. 187 (1984), 471--480,
[primary scan](https://gdz.sub.uni-goettingen.de/fulltext/PPN266833020_0187/00000479?_format=xml).

Two independent derivations checked (5)--(7), including the complete
quotient normalization. This is an analytic note; no duplicated
implementation test or new simulation is needed. The remaining blow-up
gap is quantitative persistence on the same evolving solution, which
neither the first nor second initial derivative resolves.
