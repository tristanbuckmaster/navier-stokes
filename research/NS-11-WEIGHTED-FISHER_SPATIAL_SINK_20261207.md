# NS-11-WEIGHTED-FISHER: retain the weighted spatial gradient sink

Date: 2026-12-07 UTC. Master-coordinated isolated task. Development base:
`f954253d379e712fb17a8031bc06004a466f26ba`; fresh remote main observed at
`cc98af01ac7c15e974cd477c48376a6aba55cbba` before editing.
Evidence: R2 independently reviewed conditional analytic theorem.
No Navier–Stokes blowup, numerical PDE certificate, or optimality is claimed.

## 1. A further strengthening and its scope

Under the same conditional whole-space quartic assumptions as
[FISHER-ACTION](NS-11-FISHER-ACTION_INITIAL_SPREAD_20261207.md),

\[
\boxed{\frac\nu2\int_0^\delta Q(t)\,dt
\ge\frac16\log\!\left(1+\frac{75\nu\delta}{4Ds}\right).}\tag{1}
\]

The parameters are `delta>0`, `nu>0`, `S(0)<=s` with `s>0`, and
`D>=exp(integral_0^delta (2L+6omega))>=1`.
The result is stronger than FISHER-OPTIMAL's `5/46` single-logarithm bound
because it retains additional spatial information discarded in that scalar
relaxation: `W=integral |Y-c|^2 |grad f|^2/Z>=25/4`.
It therefore does not contradict the earlier theorem's explicitly scoped
optimality. This note does not claim optimality for the strengthened bound.

Dependencies: FISHER-ACTION PR #1620, reviewed head
`d0962511fc33ed21e879e4eb6e95e68279c3b0b8`, merged at
`da7d1ed3d02162be60f40d2a3ec99fa5e8667b91`; MOMENT-CEILING PR #1599,
merge `d4e4cc281f44940605fd8f547c0077a91be75665`; and the comparison
result FISHER-OPTIMAL in development commit
`f954253d379e712fb17a8031bc06004a466f26ba`, published as PR #1636 at
reviewed head `5ad0be544b309559199634656712228361e53ada`.

## 2. Definitions and hypotheses

On `R^5`, let the real, possibly sign-changing lifted swirl satisfy

\[
\eta_t+U\cdot\nabla\eta=-2A\eta+\nu\Delta_5\eta,
\qquad\operatorname{div}_5U=2A.
\]

Set `f=eta^2`, `Z=integral f^2>0`, `rho=f^2/Z`, and take a transported
center `c'=U(t,c)`. The normalized quantities are:

| Quantity | Definition | Spatial constraint used |
| --- | --- | --- |
| `S` | `integral |Y-c|^2 f^2/Z` | `S*Q>=25/4` |
| `Q` | `integral |grad f|^2/Z` | `Q>=0` |
| `W` | `integral |Y-c|^2 |grad f|^2/Z` | `W>=25/4` |

Assume `Z` positive on the entire compact interval `[0,delta]` and
absolutely continuous, `Q` integrable, `f in H1`
almost everywhere in time, and the quartic density equation and normalized
bounded spatial test identities are valid. Smooth regularity, bounded `A`,
and at most linear drift growth with time-integrable bounds suffice for
the outer cutoff operations below. Require nonnegative integrable `L,omega`
such that almost everywhere

\[
(Y-c)\cdot[U(t,Y)-U(t,c)]\le L(t)|Y-c|^2,
\qquad \operatorname*{ess\,sup}A-\operatorname*{ess\,inf}A\le\omega(t).
\]

Positivity and continuity of `Z` on this compact interval give `min Z>0`,
which justifies the normalized outer-cutoff time estimates; no numerical
lower bound for `Z` is inferred or supplied by this argument.

Put `g=2L+6omega`, `G=integral g`, `F=integral Q`, and `H=G+3nu F`.
Assume finite initial moment `S(0)<=s`. Neither persistence of this moment
nor time integrability of `W` is assumed: both follow below.
The initial moment, the distortion budget and the testing assumptions are
not supplied merely by finite physical kinetic energy.

## 3. Recover the weighted sink with bounded tests

The polynomial quartic density equation and its mass identity are

\[
(\eta^4)_t+\operatorname{div}(U\eta^4)
=\nu\Delta(\eta^4)-6A\eta^4-3\nu|\nabla f|^2,
\quad Z'/Z=-6\langle A\rangle-3\nu Q.
\]

No division by `eta` or `f` occurs, so zeros and sign changes of `eta`
do not create singular terms. For cutoff radius `R>0`, let
`phi_R(r)=R^2 |r|^2/(R^2+|r|^2)`,
`S_R=integral phi_R(Y-c) rho`, and
`W_R=integral phi_R(Y-c)|grad f|^2/Z`. The functions `phi_R` increase
pointwise to `|r|^2`, and `0<=W_R<=R^2 Q` is integrable for fixed `R`.

As in the base note, `Delta_5 phi_R<=10`,
`grad phi_R dot(U-U(c))<=2L phi_R`, and
`-Cov(A,phi_R)<=omega*S_R`. Keep the gradient sink, rather than drop it:

\[
S_R'\le H'S_R+10\nu-3\nu W_R.
\]

For precision, insert a smooth compact outer cutoff first and remove it
at fixed `R`. At most linear drift bounds its transport errors by a
time-integrable coefficient times the tail density mass; diffusion errors
vanish by bounded derivatives of `phi_R` and the outer cutoff; the sink
is dominated by `R^2 Q`. Reaction and normalization terms are integrable
under the hypotheses. Thus the bounded normalized identity is valid in
integrated form with the displayed sink coefficient.

Multiply by `exp(-H)` and integrate to obtain, for `0<=t<=delta`,

\[
e^{-H(t)}S_R(t)+3\nu\int_0^t e^{-H(v)}W_R(v)\,dv
\le S_R(0)+10\nu\int_0^t e^{-H(v)}\,dv.\tag{2}
\]

Both left-hand terms are nonnegative. Since `S_R(0)<=s`, (2) bounds
the weighted time integral of `W_R` uniformly in `R`. Monotone convergence
then gives both finite `S(t)` and

\[
3\nu\int_0^\delta e^{-H}W
\le s+10\nu\int_0^\delta e^{-H}<\infty.
\]

Since `H` is finite and nondecreasing,
`exp(-H)>=exp(-H(delta))>0`, so `W` is integrable in time. Passing to the
limit in (2) is now justified, with `S_R(0)` increasing to `S(0)`.
This argument does not presume absolute continuity of the full moment.

## 4. Two Cauchy–Schwarz consequences of one spatial identity

For almost every time, both the finite moment and finite weighted gradient
are available. Integration by parts with a compact spatial cutoff gives

\[
\frac52 Z=-\int f(Y)(Y-c)\cdot\nabla f(Y)\,dY.
\]

To remove this cutoff, its divergence error is bounded by a constant times
the `f^2` mass in an escaping annulus and vanishes. The remaining integral
converges either by `|Y-c|f in L2` and `grad f in L2`, or by `f in L2`
and `|Y-c|grad f in L2`. Applying these two choices separately gives

\[
\frac{25}{4}Z^2\le
\left(\int |Y-c|^2 f^2\right)\left(\int|\nabla f|^2\right),
\qquad
\frac{25}{4}Z^2\le Z\int |Y-c|^2|\nabla f|^2.
\]

Thus `S*Q>=25/4` and **`W>=25/4`**. These are distinct constraints; the
second was absent from the prior scalar relaxation. The inequalities
require no fixed sign of `eta` and no logarithm or reciprocal of `f`.

Substitute the second inequality into the limit of (2):

\[
e^{-H(t)}S(t)
\le S(0)+\nu\int_0^t e^{-H(v)}[10-3W(v)]\,dv
\le s-\frac{35\nu}{4}\int_0^t e^{-H(v)}\,dv
\le s.\tag{3}
\]

In particular `S<=s exp(G+3nu F)`. Notice that the diffusion contribution
`10nu` has been absorbed by the weighted-gradient sink. The normalization
term `3nu Q S` is still present and has not been discarded.

## 5. Fisher feedback and comparison with the prior bound

Using `SQ>=25/4` in (3) gives

\[
\frac{d}{dt}e^{3\nu F(t)}
=3\nu Q(t)e^{3\nu F(t)}
\ge\frac{75\nu}{4s}e^{-G(t)}.
\]

The exponential is absolutely continuous because `Q` is integrable.
Hence the sharper time-resolved credit is

\[
\frac\nu2 F(\delta)\ge\frac16\log\!\left(
1+\frac{75\nu}{4s}\int_0^\delta e^{-G(t)}\,dt\right).
\]

Since `exp G(t)<=D`, its time integral is at least `delta/D`, proving (1).
At `nu=0`, the earlier no-diffusion moment bound directly gives
`F(delta)>=25delta/(4Ds)` and zero credit; no weighted-gradient time bound
is inferred by dividing (2) by zero. The adapter implements this limit
separately.

For strict comparison, set `x=nu delta/(Ds)>0`, `C=25/4`,
`a=3C=75/4`, and `b=3C+10=115/4`. The new and previous analytic credits
are respectively `C*log(1+a*x)/(2a)` and `C*log(1+b*x)/(2b)`.
Their difference vanishes at zero and has derivative
`(C/2)*[1/(1+a*x)-1/(1+b*x)]>0`. Thus the new credit is strictly larger
for every positive `x`.

There is no equality or optimality claim for (1): (3) discards a strictly
negative correction at positive viscosity and time. Gaussian lifted scalar
heat histories provide a control, with `SQ=25/4` but `W=35/4`; their true
credit is larger. A scalar history saturating the earlier relaxation may
fail the additional weighted spatial constraint, and is not a counterexample
to this theorem. No coupled Navier–Stokes extremizer is constructed.

## 6. Exact implementation and remaining PDE obligation

`weighted_geometric_fisher_action` accepts exact rational `delta,nu,s,D`
with `delta,s>0`, `nu>=0`, `D>=1`, and a bounded logarithm term count.
The existing `log_interval` lower endpoint is composed with positive
factors only. It returns LOWER action and credit for MOMENT-CEILING;
neither value can fill GOOD-START's unrelated UPPER-action input.
All supplied-trajectory, weighted-identity and distortion verification
flags remain false, as do optimality and Navier–Stokes blowup flags.

Pressure, curvature, moment growth and distortion must still be bounded
compatibly on one actual unforced finite-energy Navier–Stokes solution
through the full comparison horizon. The stronger favorable Fisher credit
does not verify any of those external bounds or prove the required strict
noncontinuation contradiction.

Validation:

```sh
python3 -B research/test_q5_weighted_fisher_action.py -v
python3 -B -OO research/test_q5_weighted_fisher_action.py -v
git diff --check
```

All eight focused tests pass in normal and `-OO` modes (about 0.1 seconds
per suite). Controls include independent 200-digit evaluations of the
logarithm, directed comparison against upper enclosures of the previous
scalar bound, exact Gaussian heat sink coefficients, and exact polynomial
Gaussian moments for sign-changing `eta=(|Y|^2-a) exp(-alpha|Y|^2/2)`.
Those spatial tests use polynomial derivatives and stay regular at zeros.
Another control checks that the previous scalar extremizer violates the
additional weighted spatial constraint. A hypothetical MOMENT-CEILING
example gains a positive scalar margin while keeping all PDE flags false.
Whitespace validation passed.

The independent mathematics agent reviewed the bounded-cutoff limit,
qualitative positive normalizer, weighted-gradient time integrability and
both spatial integration-by-parts estimates. The kernel/P=NP agent reviewed
the complete analytic chain, exact adapter and final tests and reran all
eight cases. Neither review found a blocking issue. These checks do not
certify common-field compatibility or constitute an end-to-end PDE proof.
