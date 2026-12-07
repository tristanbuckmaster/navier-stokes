# NS-11-MOMENT-CEILING: an exact quartic growth/pressure/curvature identity

Date: 2026-12-07 UTC. Base: `3aafa1bb881d50022388dda674ca3b8ff6acc419`.
Task coordinated by the master session. Evidence: R1 conditional analytic
identity, with exact finite checks; no PDE trajectory or blow-up certificate.

## 1. Contribution and dependencies

The start-time averaging kernel from merged GOOD-START (#1579,
`d3c7ee2a5f4e9880dd77aaa3f63bc24a9cf0876f`) can be applied directly to the
**merged full quartic Q5 identity**. This produces an exact sum-of-squares
identity and a necessary ceiling on quartic moment growth. It retains signed
pressure credit and has a favorable integrated Fisher term. It requires no
pointwise Fisher value, derivative of Fisher information, or draft
direct-growth source formula.

The dependencies at the pinned base are
`NS-11-CURVATURE_WHOLE_VISCOUS_VARIANCE_DEBT_20261207.md`,
`NS-11-CURVATURE-ZEROS_SIGN_CHANGING_EXTENSION_20261207.md` (merged at
`e97d8f1b0d90bb6dbe8d1121e718ef27ed6b9752`),
`Q5_COVARIANCE_FISHER_EFFECTIVE_RANK_20261205.md`, and the original
signed-mass receiver in `signed_picone_integrated.py`. No open PR is needed
for the theorem below.

## 2. Actual lifted equations, zero sets, and time hypotheses

Consider a smooth finite-energy axisymmetric solution of unforced three-dimensional
incompressible Navier–Stokes, with viscosity `nu>0`, on `[0,T]`. Assume the
regular-axis lift and spatial decay/cutoff hypotheses of the merged quartic
identity, not just finite physical energy. With `Y=(y,z) in R4 x R`, set

\[
\eta=u^\theta/r,\quad A=u^r/r,\quad \Pi=(\partial_r p)/r,\quad
D_t\eta=-2A\eta+\nu\Delta_5\eta,\quad
D_tA=-A^2+\eta^2-\Pi+\nu\Delta_5 A,\quad
\operatorname{div}_5U=2A.
\]

Write

\[
Z=\int\eta^4>0,\qquad \langle g\rangle=Z^{-1}\int g\eta^4,\qquad
m=-\langle A\rangle,\quad P=\langle\Pi-\eta^2\rangle,\quad
Q=\frac{\int|\nabla(\eta^2)|^2}{Z}.
\]

There is no sign restriction on real `eta`. Define

\[
C_\eta=8\eta\Delta_5\eta+12|\nabla\eta|^2,\qquad
B=-\nu C_\eta/\eta^2\quad\hbox{on }\{\eta\ne0\}.
\]

Assign any finite value to `B` on the zero set. Require
`integral A^2 eta^4<infinity` and `C_eta in L2(R5)`, alongside the finite
displayed moments and vanishing exhaustion fluxes. The merged zero-set
argument applies: regular zeros, where `grad eta!=0`, have Lebesgue measure
zero, and `C_eta=0` at singular zeros. Thus the polynomial second moment
`nu^2 integral C_eta^2/Z` agrees with the weighted second moment of `B`.
This is the specific curvature observable above; it is not
`nu Delta(eta^2)/eta^2`.

Let `A_c=A+m`, `B_c=B-<B>`, and define

\[
\mathcal V=\operatorname{Var}(B),\qquad
\mathcal C=\mathcal V/28,\qquad
\mathcal R=7\left\langle\left(A_c+B_c/14\right)^2\right\rangle\ge0.
\]

Require `m` to be absolutely continuous on `[0,T]`, `log Z` absolutely
continuous there, and `P,Q,V,R` integrable in time. These are explicit
conditional regularity hypotheses; they are not inferred here from finite
physical energy. The known exact equations become

\[
\boxed{m'=m^2+P-\mathcal C+\mathcal R,\qquad
(\log Z)'=6m-3\nu Q.}\tag{1}
\]

For clarity, the second equality follows directly by multiplying the swirl
equation by `4 eta^3`: transport contributes `-6 integral A eta^4`,
diffusion contributes `-12nu integral eta^2|grad eta|^2`, and
`integral|grad(eta^2)|^2=4 integral eta^2|grad eta|^2`.

## 3. Exact temporal identity

Fix `0<delta<T` and define

\[
H(t)=\frac1{T-\min(t,\delta)}-\frac1T,\qquad
J(t)=(T-t)H(t),\qquad K(t)=(T-t)^2H(t).
\]

The function `K` is the GOOD-START kernel. It is absolutely continuous,
`K(0)=K(T)=0`, and

\[
K'=\mathbf1_{[0,\delta]}-2J\quad\hbox{a.e.},\qquad
\int_0^T H=\log\frac{T}{T-\delta}.
\]

Multiplying the first identity in (1) by `K`, integrating by parts, and
using these relations gives

\[
\int_0^\delta m+\int_0^T K(P-\mathcal C+\mathcal R)
=2\int_0^T Jm-\int_0^T Km^2.
\]

Complete the square with

\[
\mathcal E=\int_0^T H(t)\big[(T-t)m(t)-1\big]^2\,dt\ge0.
\]

Substitution of the second identity in (1) proves the exact formula

\[
\boxed{
\frac16\log\frac{Z(\delta)}{Z(0)}
 +\frac\nu2\int_0^\delta Q
 +\int_0^T KP
 +\int_0^T K\mathcal R+\mathcal E
=\log\frac{T}{T-\delta}+\frac1{28}\int_0^T K\mathcal V.
}\tag{2}
\]

Every term is dimensionless. The endpoint integration by parts has no
unknown value of `m` or Fisher information because `K` vanishes at both
endpoints. Although `K'` has a jump at `delta`, `K` is continuous and no
point-mass term appears in its first weak derivative.

In fact `E>0` for finite continuation: `m` is continuous and bounded, while
`(T-t)m(t)-1` tends to `-1` and `H(t)` tends to the strictly positive
`delta/[T(T-delta)]` near `T`. The checker conservatively requires a strict
positive lower margin and does not rely on recognizing a zero margin.

## 4. Moment ceiling and necessary curvature budget

Dropping the two nonnegative defects in (2) gives

\[
\frac16\log\frac{Z(\delta)}{Z(0)}+\frac\nu2\int_0^\delta Q+\int_0^T KP
\le\log\frac{T}{T-\delta}+\frac1{28}\int_0^T K\mathcal V.\tag{3}
\]

Equivalently, along any such finite continuation,

\[
\boxed{
\frac{Z(\delta)}{Z(0)}
\le\left(\frac{T}{T-\delta}\right)^6
\exp\left[-3\nu\int_0^\delta Q-6\int_0^T KP
                    +\frac3{14}\int_0^T K\mathcal V\right].
}\tag{4}
\]

Or isolate curvature on the necessary side:

\[
\int_0^T K\mathcal V\ge
28\left[\frac16\log\frac{Z(\delta)}{Z(0)}
 +\frac\nu2\int_0^\delta Q+\int_0^T KP
 -\log\frac{T}{T-\delta}\right].\tag{5}
\]

A negative right side is harmless and supplies no positive curvature floor.
A positive right side quantifies the minimum curvature action that the
given growth and pressure would require. Fisher credit is favorable because
maintaining the same moment growth in the presence of diffusion requires
greater compression. It is not a freely selectable gain: curvature and
pressure are coupled to the same evolving fields.

### Optional geometric lower bound for the Fisher term

The standard Heisenberg/uncertainty estimate supplies a concrete input.
For `f=eta^2`, any center `c`, and finite
`S=<|Y-c|^2>`, integration by parts and Cauchy–Schwarz give

\[
5Z=-2\int (Y-c)\cdot f\nabla f
\le2\left(\int|Y-c|^2f^2\int|\nabla f|^2\right)^{1/2},
\quad\boxed{Q S\ge25/4.}
\]

An isotropic centered Gaussian gives equality. This standard inequality is
not claimed as new; its normalization differs from the covariance-weighted
Fisher quantity already used in the effective-rank note. If a separate
same-trajectory estimate proves `S(t)<=S0` on `[0,delta]`, (3) may use
`integral Q >=25 delta/(4S0)`, hence Fisher credit at least
`25nu delta/(8S0)`. No persistence estimate for `S0` is supplied here.

## 5. Signed pressure and directed finite certificates

For a source-time partition of `[0,T]`, let `[l_j,u_j]` be the exact range
of `K` on cell `I_j`. Its minimum is the smaller endpoint value since `K`
is globally unimodal; its maximum is computed by the existing kernel
routine, including the interior vertex and kink. Suppose verified bounds
give

\[
\int_{I_j}P\ge p_j,\quad \int_{I_j}P_-\le n_j,\quad
\int_{I_j}\mathcal V\le v_j,\qquad n_j,v_j\ge0.
\]

The merged scalar mass theorem gives the lower pressure bound

\[
\int_{I_j}KP\ge l_j\max(0,p_j+n_j)-u_jn_j.
\]

Curvature has upper cost `sum u_j v_j/28`. No time-cell width multiplies
these already integrated masses. Given `r<=Z(delta)/Z(0)` and
`q<=integral_0^delta Q`, with `r>0,q>=0`, the exact-rational checker verifies

\[
\frac16\underline{\log r}+\frac\nu2q
+\sum_j\big[l_j\max(0,p_j+n_j)-u_jn_j\big]
-\overline{\log(T/(T-\delta))}-\sum_j u_jv_j/28>0.\tag{6}
\]

The logarithm bounds use the previously proved positive-series method,
extended to `0<r<1` by `log r=-log(1/r)` with endpoints reversed. This new
adapter deliberately takes a **lower** Fisher action bound. GOOD-START's
different direct-growth theorem takes an **upper** Fisher action bound.
Their input directions must not be interchanged.

## 6. Launch and limiting-case checks

For any admissible pure-swirl initial condition with zero meridional
velocity, `A(0)=0`, hence `A_c(0)=0` and

\[
\mathcal R(0)=\mathcal V(0)/28=\mathcal C(0),\qquad
m(0)=0,\quad m'(0)=P(0),\quad (\log Z)'(0)=-3\nu Q(0).
\]

Thus the curvature debit and its retained positive square cancel exactly
at launch. Inferring a standalone viscous penalty in `m'(0)` by dropping
that square would lose information. For nonzero finite-mass swirl,
`Q(0)>0`: otherwise the H1 function `eta^2` is constant almost everywhere
and its finite L2 norm forces it to vanish. The direct moment growth is
therefore initially negative at positive viscosity. This does not decide
the sign of `P(0)` for a general seed or rule out later growth/blow-up.

In the abstract scalar model `P=V=R=Q=0`, solutions `m(t)=1/(c-t)` with
`c>T` give `Z(delta)/Z(0)=[c/(c-delta)]^6`. They remain below (4) and approach
its value as `c` decreases to `T`. This checks the horizon exponent and
shows scalar limiting sharpness; it is not a physical NS family.

## 7. Validation and the remaining PDE obligation

The implementation adds one adapter to `q5_good_start.py` and reuses
`sharp_weighted_source_lower`; it does not add another independent source
solver. The tests verify the exact temporal integration-by-parts identity
on polynomial compression histories, finite Riccati controls approaching
the horizon, signed pressure/curvature cell accounting, pure-swirl algebra,
Gaussian uncertainty normalization, log inversion, and invalid inputs.

```sh
python3 -B research/test_q5_good_start.py -v
python3 -B -OO research/test_q5_good_start.py -v
```

All 16 tests passed in both modes in the isolated checkout (about 0.05
seconds per suite). This includes 18 polynomial temporal-identity cases,
20 finite Riccati trajectories, and the inherited 63 independent Fubini
checks. `git diff --check` passed. These are finite analytic/algebraic
regressions, not a PDE solve or a certified trajectory.

The actual remaining problem is to prove the full-interval pressure and
curvature bounds, moment-growth lower bound, and necessary continuation
regularity along one actual smooth finite-energy solution. Future budgets
through `T` cannot be inferred from observations ending at `delta` or from
a different observer/initial state. The result identifies a precise
necessary budget and preserves favorable terms; it does not provide those
missing PDE estimates or an unforced blow-up solution.
