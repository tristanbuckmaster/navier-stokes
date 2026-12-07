# DSS logarithmic-decay threshold at the critical gradient endpoint

**Date:** 2026-12-07 00:25 UTC
**Status:** conditional asymptotic lemma; no profile, certificate, or blow-up solution is constructed.
**Parent:** `DSS_CRITICAL_GRADIENT_WEAK_LQ_STRONG_LQ_ENDPOINT_20261207_GPT62.md`.

## 1. Exact reduction

Let `tau=T-t`, `s=-log(tau/T)`, and
\[
u(t,x)=\tau^{-1/2}U(s,x/\sqrt\tau),\qquad A_p(s)=\|\nabla_y U(s)\|_{L^p(\mathbb R^3)}.
\]
For `p>3/2`, put
\[
\alpha=1-\frac{3}{2p},\qquad q_c=\alpha^{-1}.
\]
Then
\[
\|\nabla_xu(t)\|_p=\tau^{-\alpha}A_p(s),\qquad dt=\tau\,ds,
\]
and therefore
\[
\int_{t_0}^{T}\|\nabla u(t)\|_p^{q_c}\,dt
=\int_{s_0}^{\infty}A_p(s)^{q_c}\,ds.
\]
This is an identity, not an estimate. It follows from `q_c alpha=1`.

## 2. Logarithmic decay threshold

Suppose, for all sufficiently large `s`,
\[
A_p(s)\asymp (1+s)^{-\beta}[\log(e+s)]^{-\gamma},
\]
with real `beta,gamma` and positive comparison constants. Then the critical strong endpoint integral is finite exactly when
\[
\boxed{\beta q_c>1\quad\text{or}\quad
       \beta q_c=1\ \text{and}\ \gamma q_c>1.}
\]
It diverges when `beta q_c<1`, or when `beta q_c=1` and `gamma q_c<=1`. For `beta q_c>1` the logarithmic factor cannot change convergence; for `beta q_c<1` it cannot restore convergence. At the boundary `beta q_c=1`, this is the standard logarithmic integral test after the substitution `z=log(e+s)`.

In particular, `A_p(s)->0` is not enough for strong endpoint integrability. For example, `A_p(s)=(1+s)^(-1/q_c)` tends to zero but its `q_c`-power has a divergent harmonic tail. A slightly faster power `(1+s)^(-1/q_c-epsilon)` is integrable for every `epsilon>0`.

## 3. Recurrent profiles and approximate recurrence

If `A_p` is exactly periodic with period `P` and its `L^{q_c}` mass on one period is positive, the critical integral diverges by summing identical cell contributions.

A useful robust variant does not require exact periodicity. Let `a_n(theta)` denote the nonnegative amplitude on cell `[s_0+nP,s_0+(n+1)P]`, translated to `theta in [0,P]`. If there is a fixed `a_* in L^{q_c}(0,P)` with `||a_*||_{q_c}>0` and
\[
\|a_n-a_*\|_{L^{q_c}(0,P)}\longrightarrow0,
\]
then reverse triangle inequality gives `||a_n||_{q_c} >= ||a_*||_{q_c}/2` for all sufficiently large `n`. Every such cell contributes at least `(||a_*||_{q_c}/2)^{q_c}` to the endpoint integral, so the sum diverges.

This is a precise approximate-recurrence criterion: convergence of each cell profile in `L^{q_c}` to a nonzero recurrent cell is enough. Pointwise recurrence at isolated phases, or an unquantified statement that recurrence is “small”, is not enough.

## 4. Weak endpoint remains distinct

If `A_p` is uniformly bounded, then
\[
\|\nabla u(t)\|_p\le C(T-t)^{-1/q_c},
\]
which implies weak-`L^{q_c}` on a finite terminal time interval. This does not imply strong-`L^{q_c}`. The logarithmic threshold above identifies exactly when a decaying amplitude repairs strong integrability.

## 5. Navier--Stokes interpretation and limitations

The mixed-norm scaling relation is `2/q+3/p=2`; the exponent above is exactly its time exponent. This endpoint classification does not itself assert that strong `L^q_tL^p_x` is a continuation criterion for every endpoint pair. Any regularity consequence must cite the precise theorem, endpoint restrictions, domain, and solution class.

To apply the lemma to a proposed backward DSS construction:

1. derive the actual global `L^p` amplitude, not merely a local annular norm;
2. include any spatial orthogonal action and show it preserves the norm used;
3. control the profile error in the same cellwise `L^{q_c}` topology;
4. establish the asymptotic upper/lower comparison constants;
5. separately verify the constructed solution and all profile hypotheses.

No numerical simulation, finite set of cells, or local annular estimate proves these infinite-time assumptions. This note is a conditional endpoint obstruction/criterion, not a blow-up theorem.

## 6. Regression

`check_dss_log_decay_endpoint.py` uses exact rational arithmetic to verify the power threshold and critical exponent identities at representative `p`. Its assertions cover the algebraic boundary and the divergent/convergent power examples; the logarithmic boundary is justified by the integral test above.
