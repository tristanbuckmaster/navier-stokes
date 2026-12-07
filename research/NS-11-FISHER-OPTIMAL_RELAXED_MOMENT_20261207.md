# NS-11-FISHER-OPTIMAL: optimal Fisher action in the moment relaxation

Date: 2026-12-07 UTC. Task coordinated with the master session. Isolated
branch based on FISHER-ACTION commit
`83dbddafd60c0e78854b431dc471b656879b13e9`; remote main was observed at
`a465e37848003796ec71ab22927437535fcc8db0` before this task.
Evidence: R2 independently reviewed conditional analytic theorem with
exact arithmetic controls. These finite regressions are not R3 PDE certificates.
No Navier–Stokes blowup or sharp coupled-PDE extremizer is proved.

## 1. Improvement and dependencies

Under exactly the conditional quartic setting of
[FISHER-ACTION](NS-11-FISHER-ACTION_INITIAL_SPREAD_20261207.md) at the base
commit, the following strengthens its nested-logarithm lower credit:

\[
\boxed{\frac\nu2\int_0^\delta Q(t)\,dt
\ge \frac5{46}\log\!\left(1+\frac{115\nu\delta}{4Ds}\right).}\tag{1}
\]

The FISHER-ACTION dependency is published as PR #1620, reviewed head
`d0962511fc33ed21e879e4eb6e95e68279c3b0b8`, merged in
`da7d1ed3d02162be60f40d2a3ec99fa5e8667b91`.

Here `delta>0`, `nu>0`, `S(0)<=s` with `s>0`, and
`D>=exp(integral_0^delta g)>=1`, where `g=2L+6omega>=0` is the distortion
budget. The uncertainty constant is `C=25/4`. The improvement retains
the full integrating-factor moment envelope rather than replacing it by
`exp(G+3nu F)*(s+10nu t)` before closing the Fisher feedback.

The bound is optimal for the explicitly defined **scalar moment and
uncertainty relaxation** below. Its sharpness says nothing about whether
a coupled finite-energy Navier–Stokes solution realizes those scalar data.
MOMENT-CEILING dependency: merged PR #1599, commit
`d4e4cc281f44940605fd8f547c0077a91be75665`. The adapter uses its
`q5_good_start.log_interval` and lower-action input convention.

## 2. PDE assumptions and transfer to an absolutely continuous envelope

On the whole space `R^5`, use the real, possibly sign-changing lifted swirl

\[
\eta_t+U\cdot\nabla\eta=-2A\eta+\nu\Delta_5\eta,
\qquad \operatorname{div}_5U=2A.
\]

Set `f=eta^2`, `Z=integral f^2>0`, `rho=f^2/Z`,
`Q=integral |grad f|^2/Z`, `F(t)=integral_0^t Q`, and let
`c'(t)=U(t,c(t))`. Put `S=integral |Y-c(t)|^2 rho`.
Assume `Z` is positive and absolutely continuous, `Q>=0` is integrable,
and the polynomial density equation and normalized bounded-test identities
are valid. Require nonnegative integrable `L,omega` with

\[
(Y-c)\cdot[U(t,Y)-U(t,c)]\le L(t)|Y-c|^2,
\quad \operatorname*{ess\,sup}A-\operatorname*{ess\,inf}A\le\omega(t).
\]

Write `G(t)=integral_0^t g`, `g=2L+6omega`. The finite initial moment
`S(0)<=s` is a separate hypothesis. Smooth regularity, bounded `A`, and
at most linear drift growth with time-integrable bounds suffice for the
outer cutoff operations used here; the precise regularity/continuation
assumptions remain those of the base note. Finite physical energy alone
does not establish this initial moment or any numerical distortion budget.

For completeness, let `q=|Y-c|^2`, `a=R^2`, and
`phi_R=aq/(a+q)`. The normalized quartic equation gives bounded moments
`S_R=integral phi_R rho` with

\[
\Delta_5\phi_R=\frac{a^2(10a+2q)}{(a+q)^3}\le10,
\quad \nabla\phi_R\cdot(U-U(c))\le2L\phi_R,
\quad -\operatorname{Cov}(A,\phi_R)\le\omega S_R.
\]

The gradient sink is nonpositive and finite for fixed `R`, since
`phi_R<=R^2`. A compact outer cutoff is removed first: finite density mass
and at most linear drift control the transport error, and unweighted
energy integrability controls the diffusion/sink terms. Consequently

\[
S_R'\le(g+3\nu Q)S_R+10\nu.
\]

Gronwall followed by monotone convergence as `R` increases gives, without
assuming absolute continuity of the full moment `S`,

\[
S(t)\le T(t):=e^{G(t)+3\nu F(t)}
\left[s+10\nu\int_0^t e^{-G(v)-3\nu F(v)}\,dv\right].\tag{2}
\]

The right side is positive and absolutely continuous because `g,Q` are
integrable, and satisfies

\[
T(0)=s,\qquad T'=(g+3\nu Q)T+10\nu.
\]

The finite moment now supplied by (2), together with `f in H1` almost
everywhere in time, justifies the usual cutoff/Cauchy–Schwarz uncertainty
estimate `QS>=25/4=C`. Since `Q>=0` and `T>=S`, it follows that `QT>=C`.
All subsequent derivatives are of the explicit envelope, not of `S`.

## 3. Exact bound and proof

Let `k=nu*(3C+10)=115nu/4>0` and `J(t)=exp(-G(t))*T(t)`. Then

\[
J'=3\nu QJ+10\nu e^{-G}.
\]

The same constraint `QJ>=C exp(-G)` gives two inequalities in opposite
directions, both needed:

\[
J'\ge k e^{-G},\qquad
\frac{J'}J\le\left(3\nu+\frac{10\nu}{C}\right)Q=\frac{k}{C}Q.
\]

Because `J>=s>0`, the logarithmic chain rule for absolutely continuous
functions applies. Integrating the lower growth inequality and upper
logarithmic inequality yields

\[
\frac{k}{C}F(\delta)\ge\log\frac{J(\delta)}s
\ge\log\!\left(1+\frac{k}{s}\int_0^\delta e^{-G(t)}\,dt\right).\tag{3}
\]

Thus the time-resolved estimate is

\[
\frac\nu2 F(\delta)\ge\frac5{46}
\log\!\left(1+\frac{115\nu}{4s}\int_0^\delta e^{-G(t)}\,dt\right).
\]

Since `G` is nondecreasing and `exp G(delta)<=D`, the integral is at least
`delta/D`, proving (1). No upper Fisher-action hypothesis was used.
At `nu=0`, (2) becomes `S<=exp(G)*s<=Ds`, so separately
`F(delta)>=25delta/(4Ds)` and the viscous credit is zero. This is also the
continuous zero-viscosity limit of the action bound.

## 4. Scalar optimality, equality, and the distortion endpoint

The scalar relaxation consists of positive absolutely continuous `S`,
nonnegative integrable `Q,g`, `S(0)<=s`,

\[
S'\le(g+3\nu Q)S+10\nu,\qquad QS\ge C,
\qquad \int_0^\delta g\le\log D.
\]

For any prescribed nonnegative integrable `g`, choose `S(0)=s`,
`S'=gS+k` and `Q=C/S`. These satisfy the relaxed constraints with equality,
and both inequalities in section 3 are equalities. Thus (3) is attained
for every prescribed distortion history in this relaxation.

If `D=1`, take `g=0`: `S=s+kt`, `Q=C/(s+kt)`. This attains (1).
If `D>1`, let `0<epsilon<delta`, set `g=log(D)/epsilon` on `[0,epsilon]`
and zero afterwards, and again use `Q=C/S`, `S'=gS+k`. Explicitly,

\[
S(\epsilon)=Ds+k\epsilon\frac{D-1}{\log D},\qquad
S(\delta)=Ds+k\delta+k\epsilon
\left(\frac{D-1}{\log D}-1\right).
\]

The exact relaxed action is
`F(delta)=(C/k)*log(S(delta)/(Ds))`, which decreases to the bound in (1)
as `epsilon` decreases to zero. Each history has integrable `g,Q`; no
impulse is part of the admissible class. For `D>1`, the endpoint value is
an infimum, since an absolutely continuous `G` with `G(0)=0` cannot equal
`log D` almost everywhere immediately after zero. The same limiting
construction proves the zero-viscosity infimum, using `S=s exp G`.

This verifies optimality only after the weighted-gradient sink and all
other PDE compatibility information have been discarded. For example,
Gaussian lifted scalar heat histories have an additional favorable sink
and strictly larger actual Fisher action. They are not asserted to be
coupled Navier–Stokes histories.

There is also a direct Bellman verification. With remaining time
`h=delta-t`, put `E=D exp(-G)>=1`, `X=E*T`, and
`V(h,X)=(C/k)*log(1+kh/X)`. The envelope is absolutely continuous,
`X'=3nu QX+10nu E`, and `QX>=CE`. Direct differentiation gives

\[
Q+\frac{d}{dt}V(\delta-t,X(t))
=\frac{(X+10\nu h)(Q-CE/X)+C(E-1)}{X+kh}\ge0.
\]

Since `X(0)=Ds` and `V(0,X(delta))=0`, integration gives the same bound
`F(delta)>=V(delta,Ds)`. This verification again differentiates only the
explicit envelope and does not assume that the full PDE moment is
absolutely continuous.

## 5. Strict improvement over the earlier nested logarithm

Put `x=10nu delta/s>0` and `a=15/8`. Six times the new bound minus six
times the FISHER-ACTION bound is

\[
h(x)=\frac{a}{1+a}\log\!\left(1+\frac{(1+a)x}{D}\right)
-\log\!\left(1+\frac{a}{D}\log(1+x)\right).
\]

Both vanish at zero. The difference of derivatives is nonnegative exactly
when

\[
(1+x)[D+a\log(1+x)]-[D+(1+a)x]
=(D-1)x+a[(1+x)\log(1+x)-x]\ge0.
\]

For `x>0` the last bracket is strictly positive: it vanishes at zero and
its derivative is `log(1+x)>0`. Hence (1) strictly improves the earlier
analytic bound for every `nu,delta,s>0` and `D>=1`.

## 6. Exact adapter, validation, and remaining obligation

`optimal_geometric_fisher_action` takes bounded exact rational inputs.
It evaluates the single increasing logarithm through the lower endpoint
of the existing rational enclosure, then multiplies by the positive
`5/46`. At positive viscosity it divides twice the credit by `nu` to
return a LOWER action bound. The zero-viscosity action is handled directly.
The receipt labels scalar optimality and keeps all trajectory/distortion
verification, coupled-PDE sharpness, and blowup flags false.

The action belongs in `check_quartic_moment_ceiling`'s LOWER-input slot,
never GOOD-START's UPPER-action slot. The favorable Fisher term still
has to coexist with moment growth, pressure and curvature bounds on the
same actual solution through the full comparison horizon. This result
does not establish those remaining PDE hypotheses or a strict contradiction.

Validation:

```sh
python3 -B research/test_q5_optimal_geometric_fisher.py -v
python3 -B -OO research/test_q5_optimal_geometric_fisher.py -v
git diff --check
```

All nine focused tests pass in normal and `-OO` modes (about 0.2 seconds
per suite), including independent 200-digit logarithm comparisons, exact
Bellman residual/sign controls, frontloaded distortion histories approaching
the scalar infimum, Gaussian scalar heat checks, and directed comparison
against upper enclosures of the earlier bound. A synthetic MOMENT-CEILING
case is inconclusive with the earlier credit and has a positive scalar
margin with the stronger one; all PDE-verification flags remain false.

The independent kernel/P=NP agent reviewed the cutoff-to-envelope step,
two derivative directions, equality and infimum distinctions, zero-viscosity
limit, strict improvement, exact adapter and receipt scope, and independently
reran all nine tests without a blocking finding. Whitespace validation passed.
Neither these tests nor independent review supply the missing same-trajectory
PDE bounds described above.
