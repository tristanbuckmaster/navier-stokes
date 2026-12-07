# NS-11-BOCHNER: weighted Hessian budgets for the full Q5 curvature debt

Date: 2026-12-07 UTC. Task reserved with the master session.

Base: `966f670d4a07e538b20a5cc96c2cd62b5f8c0d33`.
Evidence: **R1 conditional analytic estimates**, with exact-rational
integration regressions. No same-trajectory input bound or blowup is proved.

## 1. Result and relation to merged work

The merged general-power receiver in PR #1548, merge
`63bb252b9d1a4804d7db6581bf088ac55827dc7c`, requires a bound for the
variance of

\[
B_p=-\nu\left(2p\frac{\Delta\eta}{\eta}
+p(p-1)\frac{|\nabla\eta|^2}{\eta^2}\right),\qquad
\rho_p=\eta^p/Z_p,\quad Z_p=\int\eta^p.
\tag{1}
\]

This note supplies explicit sufficient bounds using weighted Hessian
integrals. The bounds hold in any spatial dimension; the lifted Q5
application uses d=5. In particular, for p=365 and the raw weighted
Hessian quantity Q defined below,

\[
\boxed{\frac{\operatorname{Var}_{365}(B_{365})}{2916}
\le \frac{8511362228125}{9170983296}\,\nu^2 Q.}
\tag{2}
\]

The rational coefficient is about 928.075 and is not asserted optimal.
The useful new target is a bound for the time integral of Q on the
**same solution and observer**. No such trajectory estimate is supplied.

Dependencies on the stated base:

- `q5_power_curvature.py`, Git blob `3a6dedc75692c7ef0e6d8981d6869a926e06b2a9`,
  supplies the receiver and exact source-mass interface.
- `NS-11-CURVATURE-HESSIAN_POSITIVE_NORM_RECEIVER_20261207.md`, Git blob
  `2fe39b1d4befb238210c19dd12383192cf072e02`, is the merged quartic
  Hessian identity from PR #1546. Its p=4 cancellation is recovered here;
  it is not a new claim of this note.

The general-power result of PR #1548 and the quartic Hessian result of
PR #1546 are distinct from the independently prepared, unpublished
general-power branch. Only the merged dependencies above are used here.

## 2. Spatial assumptions and notation

Let eta>0 be smooth on R^d and p>=2, with 0<Z_p<infinity. Write
f=log eta, q=grad f, G=|q|^2, D=Delta f, and S_f=D^2 f. Expectations
and variances in this note use rho_p dY. Assume finite displayed moments
and vanishing boundary fluxes for all vector fields integrated below;
for example, Gaussian fields satisfy these conditions. These properties
are not consequences of finite three-dimensional kinetic energy alone.

Define the normalized, time-dependent quantities

\[
H=\langle |S_f|_F^2\rangle_p,\quad
J=\operatorname{Var}_p(G),\quad S=\langle G^2\rangle_p,\quad
Q=\left\langle\left|\frac{D^2\eta}{\eta}\right|_F^2\right\rangle_p
=\frac{\int\eta^{p-2}|D^2\eta|_F^2}{Z_p}.
\tag{3}
\]

H uses the logarithmic Hessian; Q uses the ordinary Hessian of eta.
They must not be interchanged. Frobenius norms include both off-diagonal
matrix entries. The viscosity nu is constant and positive; the formulas
also have the algebraic zero-viscosity limit.

The proof below is stated for positive eta. For integer p>=4 the
weighted differential identities can also be expressed with nonnegative
powers of eta, and the tests include compact and sign-changing
polynomial controls. Extending an actual PDE application across a zero
set still requires the field, integrability, and boundary-flux hypotheses;
the code does not certify them.

## 3. Centered logarithmic Bochner identity

Set T=<q^T S_f q>. Integrating the two divergences

\[
\operatorname{div}\{\rho_p(Dq-S_fq)\},\qquad
\operatorname{div}(\rho_p Gq)
\]

gives, respectively,

\[
\langle D^2\rangle_p-H+p\langle DG\rangle_p-pT=0,
\qquad \langle DG\rangle_p+2T+pS=0.
\]

Eliminating T yields

\[
H=\langle D^2\rangle_p+\tfrac32p\langle DG\rangle_p
+\tfrac12p^2S.
\tag{4}
\]

Also <D>_p=-p<G>_p by integration by parts. Centering (4) and
completing the square gives the exact identity

\[
\boxed{\operatorname{Var}_p(D+3pG/4)=H+p^2J/16.}
\tag{5}
\]

Equation (1) becomes B_p=-nu p[2D+(p+1)G]. Since
2D+(p+1)G=2(D+3pG/4)-(p-2)G/2, Cauchy--Schwarz gives

\[
\operatorname{Var}_p(B_p)
\le\nu^2p^2\left(2\sqrt{H+p^2J/16}+
\tfrac{p-2}{2}\sqrt J\right)^2.
\tag{6}
\]

A completely rational receiver follows from Young's inequality with
any theta>0:

\[
\boxed{\operatorname{Var}_p(B_p)\le\nu^2p^2
\left\{4(1+\theta)H+
\frac{p^2(1+\theta)+(p-2)^2(1+1/\theta)}4J\right\}.}
\tag{7}
\]

At p=2 no Young inequality is needed:

\[
\boxed{\operatorname{Var}_2(B_2)=\nu^2(16H+4J).}
\tag{8}
\]

No dimension factor enters (5)--(8). These are weighted integration and
algebra statements, independent of the Navier--Stokes evolution equation.

## 4. One logarithmic Hessian budget suffices

The second divergence above implies

\[
pS=-\langle S_f:(G I+2q\otimes q)\rangle_p.
\]

Pointwise, |G I+2q tensor q|_F^2=(d+8)G^2. Therefore
pS<=sqrt(H) sqrt((d+8)S). If S=0 the conclusion is immediate;
otherwise divide and square:

\[
\boxed{J\le S\le(d+8)H/p^2.}
\tag{9}
\]

Substitution into (7) gives a linear upper bound in H alone. For d=5,
p=4, theta=1/3 the coefficient is

\[
\operatorname{Var}_4(B_4)\le(620/3)\nu^2H.
\tag{10}
\]

The code also accepts a separately proved J budget in (7), which can
be stronger than replacing it by (9). An upper bound for <G> is not
an upper bound for J or S; the second derivative information in H is
essential to this argument.

## 5. Direct ordinary weighted Hessian receiver

For p>3 a second formulation avoids logarithmic Hessian input. Define
X=Delta eta/eta and keep G=|grad eta|^2/eta^2. Weighted integration by
parts, or expansion of the two divergences used in Section 3, gives

\[
Q=\langle X^2\rangle_p+\tfrac32(p-2)\langle XG\rangle_p
+\tfrac12(p-2)(p-3)S.
\tag{11}
\]

For completeness, writing I1=Z_p<X^2>, I2=Z_p<XG>, I3=Z_p S and
K=int eta^(p-3) D^2 eta(grad eta,grad eta), the identities are
I2=-(p-3)I3-2K and I1=Z_p Q-(p-2)I2+(p-2)K.
Eliminating K proves (11). Thus

\[
\left\langle\left(X+\tfrac34(p-2)G\right)^2\right\rangle_p
=Q+\frac{(p-2)(p+6)}{16}S.
\tag{12}
\]

Let F=X+3(p-2)G/4. Since 2X+(p-1)G=2F+(4-p)G/2,
dropping the nonnegative squared mean of B_p and applying Young gives

\[
\operatorname{Var}_p(B_p)\le\nu^2p^2
\left\{4(1+\theta)Q+
\frac{(p-2)(p+6)(1+\theta)+(p-4)^2(1+1/\theta)}4S\right\}.
\tag{13}
\]

Integrating div(eta^(p-3)|grad eta|^2 grad eta) and using the same
Frobenius tensor norm as in Section 4 gives

\[
(p-3)S=-\left\langle\frac{D^2\eta}{\eta}:
(G I+2q\otimes q)\right\rangle_p,
\qquad
\boxed{S\le\frac{d+8}{(p-3)^2}Q.}
\tag{14}
\]

Inserting (14) into (13) proves the dimension-dependent rational bound
implemented in `raw_hessian_budget`. For d=5,p=365,theta=2/3, its
variance coefficient is exactly 8511362228125/3145056; division by
2916 gives (2). The algebraic coefficient is positive and finite; no
claim of optimality or actual trajectory smallness follows.

At p=4 the coefficient of G in 2F+(4-p)G/2 vanishes. The implementation
retains the exact cancellation

\[
\langle B_4^2\rangle_4=\nu^2(64Q+80S),
\]

which is the merged PR #1546 identity. Using (14) with d=5 gives
Var_4(B_4)<=1104 nu^2 Q. This does not uniformly improve the different
L-infinity/unweighted-Hessian input bound in that PR. The main new
application of (13)--(14) is the general-power weighted target.

## 6. Common-time budgets and Picone interface

Every right side above is linear in H,J or Q once p,nu,dimension and
theta are fixed. Hence the same coefficients apply after integration on
any common measurable time set. For example, a proved bound
int_E Q<=q_E gives

\[
\int_E\frac{\operatorname{Var}_{365}(B_{365})}{2916}
\le\frac{8511362228125}{9170983296}\nu^2q_E.
\tag{15}
\]

The normalization in Q is time dependent and stays **inside** the
integral. Bounds int eta^(p-2)|D^2 eta|^2 and int Z_p separately do not
control their ratio. One sufficient alternative is a same-time lower
bound Z_p>=z_*>0 together with a bound for the unnormalized weighted
Hessian integral. If only an unweighted Hessian bound is available,
an independent eta<=M_* gives Q<=M_*^(p-2)||D^2 eta||_2^2/z_*.
These are additional hypotheses, not Sobolev embeddings in R^5.

The receipt distinguishes `curvature_variance_mass_upper` from
`curvature_debt_mass_upper`. The former can be passed to
`power_source_mass_inputs`; passing the latter there would divide by
4(2p-1) twice and understate the debt. No extra cell-width factor is
used for already integrated inputs.

If budgets are available on overlapping time sets, retain those joint
constraints when optimizing the signed-source Picone witness. Do not
repeat a global budget as if it were an independent budget on every
cell. The scalar allocation is separate from establishing these
same-trajectory Hessian and pressure estimates.

## 7. Validation and remaining obligation

```sh
python3 -B research/test_q5_bochner_budget.py -v
python3 -B -OO research/test_q5_bochner_budget.py -v
```

Five tests cover independent exact two-dimensional polynomial
integrations of both Bochner identities, off-diagonal raw Hessian terms,
anisotropic Gaussians including p=365 and a noninteger positive power,
p=2 exactness, the explicit rational coefficients, time aggregation,
viscosity scaling, the existing source interface, and invalid inputs.
The polynomial controls include zero sets; they are integration
regressions rather than claimed physical NS solutions.

The next missing PDE estimate is concrete: prove or rigorously enclose
one of the normalized weighted-Hessian time budgets above, along the
canonical solution and with the same observer and pressure interval.
Smoothness before a candidate singular time does not supply a useful
uniform budget up to it. No such budget, complete Picone witness from
PDE data, or finite-time blowup conclusion is established here.
