# Q5 quartic-moment Riccati identity and global diffusion-weight obstruction

Date: 2026-12-07  
Status: exact identity and conditional criterion; **not a blowup theorem**.

## Setting

Assume a smooth, sufficiently decaying axisymmetric-with-swirl solution of the 5D lifted system satisfies
`D_t eta + 2 A eta = nu Delta_5 eta`,
`D_t A = -A^2 + eta^2 - Pi + nu Delta_5 A`,
and `div_5 U = 2A`, with `dmu_5=2 pi^2 r^3 dr dz`. All integrations by parts below require the stated smoothness and decay.

Define
`Z = integral eta^4 dmu_5 > 0`, `N = integral A eta^4 dmu_5`, and `m=-N/Z`. Write `<g>_4=Z^{-1} integral g eta^4 dmu_5`, so `<A>_4=-m` and `Var_4(A)=<A^2>_4-m^2 >=0`.

## Exact moment identities

Transport and the equation for eta give
`Z' = -6 N - 12 nu integral eta^2 |grad eta|^2 dmu_5`.

For N, product differentiation, `div_5 U=2A`, and integration by parts give
`N' = -7 integral A^2 eta^4 + integral eta^6 - integral Pi eta^4 - 8 nu integral eta^3 grad A dot grad eta - 12 nu integral A eta^2 |grad eta|^2`.

The coefficient 8 in the mixed viscous term includes both cross terms. Consequently
`m' = m^2 + 7 Var_4(A) + <Pi-eta^2>_4 + (8 nu/Z) integral eta^3 grad A dot grad eta + (12 nu/Z) integral (A+m) eta^2 |grad eta|^2`.

Thus the inviscid strain contribution is favorable, but pressure/swirl and two viscous covariance terms remain.

## Conditional Riccati criterion

If, along the same PDE trajectory on `[t0,T)`, the sum of the final three terms is bounded below by `-C(t)`, then `m' >= m^2-C(t)`. If `C(t)<=C_*` and `m(t0)>sqrt(C_*)`, scalar comparison forces blowup by
`t0 + [2 sqrt(C_*)]^{-1} log((m(t0)+sqrt(C_*))/(m(t0)-sqrt(C_*)))`.
For `C_*=0), the upper bound is `t0+1/m(t0)`.

The decisive missing estimate is a trajectory-level bound on those three debts. Static overlap/interpolation arguments do not supply it.

## Global positive diffusion-weight no-go

For a weighted moment with weight f(A), the coupled diffusion quadratic form is
`Q_f = f'' |X|^2 + 8 f' X dot Y + 12 f |Y|^2`,
where `X=eta^2 grad A`, `Y=eta grad eta`. A sufficient pointwise positivity condition is
`f>0, f''>=0, 3 f f'' >= 4(f')^2`.

There is no nonconstant strictly positive C2 function on all of R satisfying this condition. Let `h=f^{-1/3}`. Direct differentiation gives
`h''=(4(f')^2-3 f f'')/(9 f^(7/3)) <= 0`.
Hence h is positive and concave on R. A positive concave function on the whole real line must be constant: any nonzero derivative at one point forces a negative value in one direction. Therefore f is constant.

For `f_p(A)=(c+A)^{-p}`, direct calculation yields
`3 f_p f_p'' - 4(f_p')^2 = p(3-p)(c+A)^{-2p-2}`.
Thus `0<p<=3` gives the sufficient sign only on `A>-c`. A trajectory must establish a lower barrier `A(t)>-c(t)`; a moving barrier contributes an additional derivative debt proportional to `c'(t)`.

## Consequence and limitations

1. The quartic mean has an exact Riccati identity with a favorable `m^2+7 Var` term.
2. The simple globally positive convex-weight strategy cannot make the entire diffusion form nonnegative unless the weight is constant.
3. The local power-weight strategy therefore requires a genuine PDE lower-barrier estimate and payment of its time derivative.
4. Neither the Riccati debt bound nor a suitable lower barrier has been proved here.
5. The derivation assumes the lifted system and its regularity/decay hypotheses; this note does not establish existence of such a solution or finite-time blowup.

## Verification

See `research/check_q5_quartic_riccati_weight_no_go.py` for exact-rational algebra checks of the power-weight determinant and comparison-time formula. This checker validates algebraic identities, not the PDE integrations by parts or the conditional trajectory hypotheses.
