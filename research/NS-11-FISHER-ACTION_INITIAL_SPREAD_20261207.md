# NS-11-FISHER-ACTION: a quantitative quartic Fisher budget from initial spread

Date: 2026-12-07 UTC. Base: `65896446ec25d778421ef9de270e6608c2131f6b`.
Task coordinated by the master session. Evidence: R1 conditional analytic
estimate and exact finite regressions. No Navier–Stokes blowup is proved.

## 1. Purpose and result

Merged MOMENT-CEILING (#1599, merge
`d4e4cc281f44940605fd8f547c0077a91be75665`) retains the favorable credit
`(nu/2) integral_0^delta Q4`. Its geometric example assumed a bound for the
spatial second moment throughout that interval. This note derives a lower
Fisher-action bound from an initial second moment and a transport/reaction
distortion budget, allowing the second moment to grow.

With the definitions and assumptions below, let `S(0)<=s`, where `s>0`, and

\[
D\ge\exp\!\left(\int_0^\delta [2L(t)+6\operatorname{osc}A(t)]\,dt\right),
\qquad D\ge1.
\]

Then, for positive viscosity,

\[
\boxed{\frac\nu2\int_0^\delta Q_4(t)\,dt
\ge\frac16\log\!\left[
1+\frac{15}{8D}\log\!\left(1+\frac{10\nu\delta}{s}\right)\right].}\tag{1}
\]

The two logarithms are increasing. Lower rational enclosures can therefore
be composed without changing the direction of the estimate. No exponential
is evaluated approximately: `D` is a supplied upper bound, whose relationship
to the actual flow remains a proof obligation.

This is a composition of standard moment and uncertainty estimates with the
specific quartic evolution. It is not a claim of a new uncertainty principle.

## 2. Precise conditional setting

Use the same axisymmetric five-dimensional lift as MOMENT-CEILING:

\[
\partial_t\eta+U\cdot\nabla\eta=-2A\eta+\nu\Delta_5\eta,
\qquad \operatorname{div}_5U=2A.
\]

The real swirl `eta` may change sign. Put

\[
f=\eta^2,\quad Z=\int f^2>0,\quad
\rho=f^2/Z,\quad Q=\frac{\int|\nabla f|^2}{Z},\quad
F(t)=\int_0^t Q.
\]

Let the center solve `c'(t)=U(t,c(t))`, and write
`S(t)=integral |Y-c(t)|^2 rho(t,Y) dY`. Assume a finite positive initial
second moment, `Z` positive and absolutely continuous, and `Q` integrable.
Assume enough regularity for the polynomial density equation and bounded
spatial test identities below. A smooth regular lift with bounded `A` and
at most linear drift growth, with time-integrable bounds, suffices for the
outer cutoff operations described below. In particular, the smooth H5
continuation setting does not require rapid spatial decay for this step.

Require nonnegative integrable functions `L` and `omega` such that, almost everywhere,

\[
(Y-c)\cdot[U(t,Y)-U(t,c)]\le L(t)|Y-c|^2,\qquad
\operatorname*{ess\,sup}_Y A-\operatorname*{ess\,inf}_Y A\le\omega(t).
\]

Only this one-sided expansion about the center is needed, not an affine drift.
Take `G(t)=integral_0^t (2L+6omega)` and require `D>=exp G(delta)`.
Finite physical energy, or unweighted Sobolev regularity alone, does not
supply the initial spatial moment or numerical values for these budgets.
Finiteness of `S(t)` is established below. No fixed upper bound for `S(t)`,
weighted-gradient integral or upper Fisher-action estimate is assumed.

## 3. Normalization, reaction and diffusion

The polynomial conservative equation, valid across zeros of `eta`, is

\[
\partial_t(\eta^4)+\operatorname{div}(U\eta^4)
=\nu\Delta(\eta^4)-6A\eta^4-3\nu|\nabla f|^2,
\quad Z'/Z=-6\langle A\rangle-3\nu Q.
\]

Differentiating the second moment about the transported center gives

\[
S'=2\langle(Y-c)\cdot(U-U(c))\rangle
-6\operatorname{Cov}_\rho(A,|Y-c|^2)+10\nu
-\frac{3\nu}{Z}\int |Y-c|^2|\nabla f|^2+3\nu Q S.\tag{2}
\]

The `10nu` is `nu Delta_5 |Y-c|^2`. The final positive term is essential:
the density is normalized by a dissipating mass. Omitting it would produce
an unjustified upper spread bound.

Since `|Y-c|^2>=0`,
`-Cov(A,|Y-c|^2)<=osc(A)*S`. The weighted gradient integral is nonnegative.
Thus (2) implies

\[
S'\le (G'+3\nu Q)S+10\nu.
\]

To avoid assuming finite weighted gradient integrals or moment persistence
when using (2), test the normalized density equation with

\[
\phi_R(x)=\frac{R^2|x|^2}{R^2+|x|^2},\qquad
S_R(t)=\int\phi_R(Y-c(t))\rho(t,Y)\,dY.
\]

This bounded smooth cutoff increases to `|x|^2` as `R` increases. Directly,

\[
\Delta_5\phi_R=\frac{2R^4(5R^2+|x|^2)}{(R^2+|x|^2)^3}\le10,
\qquad
\nabla\phi_R\cdot(U-U(c))\le2L\phi_R.
\]

The last inequality uses `L>=0`. Reaction covariance has the same bound
`-Cov(A,phi_R)<=omega*S_R`. The negative gradient sink is finite since
`phi_R<=R^2`; drop it. First inserting a compact outer cutoff justifies this
bounded test: at most linear drift growth and finite density mass control
its transport error, while the diffusion and gradient terms follow from the
stated unweighted energy integrability. For each fixed `R` the outer cutoff
is removed before increasing `R`. Thus
`S_R'<=(G'+3nu Q)S_R+10nu`.

An integrating factor and `G,F>=0`, followed by monotone convergence in `R`, yield

\[
S(t)\le e^{G(t)+3\nu F(t)}
\left[S(0)+10\nu\int_0^t e^{-G(v)-3\nu F(v)}\,dv\right]
\le e^{G(t)+3\nu F(t)}(s+10\nu t).\tag{3}
\]

## 4. Close the Fisher feedback, without an upper Fisher budget

The standard five-dimensional uncertainty estimate for `f` is

\[
25/4\le S Q.
\]

It follows by integrating `div((Y-c)f^2)` and applying Cauchy–Schwarz;
the finite second moment now supplied by (3) and `f in H1` justify the
cutoff limit. Combining it with (3),

\[
\frac{d}{dt}e^{3\nu F(t)}
=3\nu Q(t)e^{3\nu F(t)}
\ge\frac{75\nu}{4}\frac{e^{-G(t)}}{s+10\nu t}.
\]

Therefore the sharper intermediate bound is

\[
e^{3\nu F(\delta)}\ge
1+\frac{75\nu}{4}\int_0^\delta\frac{e^{-G(t)}}{s+10\nu t}\,dt.\tag{4}
\]

Because `G` is nondecreasing and `D>=exp G(delta)`, the integral is at least
`log(1+10nu delta/s)/(10nu D)`. Taking a logarithm proves (1). The
zero-viscosity limit separately gives `integral Q>=25delta/(4Ds)` and
zero viscous credit. The implementation handles this case without division
by zero; the intended Navier–Stokes application has `nu>0`.

No optimality is claimed. Dropping the weighted gradient sink and replacing
the time-resolved distortion by `D` both lose information. Future verified
time-resolved estimates may use (4) directly.

## 5. Exact adapter and controls

`geometric_fisher_action` accepts exact rational inputs and uses the merged
`log_interval` enclosure twice. Its `fisher_action_lower` can be supplied to
`check_quartic_moment_ceiling` with the same viscosity and start window.
This is a **lower** bound: it cannot fill the upper Fisher-action slot of
the different GOOD-START criterion. The receipt keeps the input-verification
and blowup flags false.

Tests check directed nested logarithms against independent high-precision
decimal evaluations; dimension-five Gaussian heat histories; a scalar
history saturating the relaxed feedback inequality; exact reaction-covariance
bounds; scaling and monotonicity; and invalid or misdirected inputs. The
Gaussian histories solve the lifted scalar heat equation with `U=A=0`;
they are not asserted to solve the coupled finite-energy Navier–Stokes system.

```sh
python3 -B research/test_q5_geometric_fisher_action.py -v
python3 -B -OO research/test_q5_geometric_fisher_action.py -v
```

All eight tests passed in both modes (about half a second per suite). The
nested-log regression uses an independent 200-digit decimal calculation;
the directed bound itself uses exact rationals and the proved logarithm
enclosures. A synthetic composition test verifies that the lower action
enters the correct slot in MOMENT-CEILING, while all PDE-proof flags remain
false. `git diff --check` passed.

The remaining PDE obligation is still to prove compatible pressure,
curvature, moment-growth and distortion bounds along one actual solution
through the comparison horizon. This note converts one additional geometric
input into a favorable term; it does not make that term independent of the
other fields or establish the required strict contradiction.
