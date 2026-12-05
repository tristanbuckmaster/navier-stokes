# Generalized threshold optimization for positive-trace DSS bounds

**Status:** proved conditional measure-theoretic lemma; no Navier–Stokes profile existence claim.

## Lemma

Let h:[0,P]→[0,H] be measurable, with P,H,L>0 and
\[
\int_0^P h(s)\,ds\ge L.
\]
For 0<θ<1, define α_θ=θL/P and E_θ={s:h(s)>α_θ}. Splitting the integral over E_θ and its complement gives
\[
L\le \alpha_\theta P+H|E_\theta|,
\qquad
|E_\theta|\ge (1-\theta)L/H.
\]
Consequently, for any a,b>0,
\[
\alpha_\theta^a|E_\theta|^b
\ge \frac{L^{a+b}}{P^aH^b}\theta^a(1-\theta)^b.
\]
The guaranteed right-hand side is uniquely maximized at
\[
\boxed{\theta_* = \frac{a}{a+b}},
\qquad
\boxed{\max_\theta \theta^a(1-\theta)^b
=\frac{a^ab^b}{(a+b)^{a+b}}}.
\]
Indeed, the logarithmic derivative is a/θ-b/(1-θ), positive below θ* and negative above it.

## Interpretation for the DSS positive-trace estimate

For the existing application, L=c₁ log R and H=C₆R^{3/2}. Taking a=b=1 recovers the half-threshold. If a downstream estimate weights amplitude and time measure unequally, the half-threshold is generally not optimal: the correct balance depends on the powers (a,b).

This is an optimization of a lower bound derived from only an integral lower bound and an L∞ cap. It does not improve the R-exponent or produce a Navier–Stokes profile. Additional PDE structure is still required to improve the phase-measure exponent.

## Sharp scope and caveats

- The estimate uses only measurability, 0≤h≤H and the integral lower bound.
- The threshold αθ is below the mean L/P.
- The optimizer is unique for a,b>0.
- The bound is a guaranteed product bound; it does not assert that a PDE profile attains equality.
- For the original DSS setting, all conclusions remain conditional on the weak-DSS predicate and positive annular trace.

## Verification

The accompanying exact-rational regression checks the optimizer against a dense rational grid for several positive integer exponent pairs, including the symmetric case. The calculus argument above proves the full real-parameter statement.

## Corollary for the physical local-L3 amplitude

In the DSS application the local amplitude is naturally A_θ=α_θ^{1/3}, because h_R is a local integral of |W|^3. For an objective A_θ^p |E_θ|^q with p,q>0, substitute a=p/3 and b=q. The optimal split is therefore
\[
\boxed{\theta_* = \frac{p}{p+3q}}.
\]
This distinction matters: maximizing the cube-amplitude times phase measure corresponds to p=3,q=1 and gives θ*=1/2, whereas maximizing the amplitude (not its cube) times phase measure corresponds to p=1,q=1 and gives θ*=1/4. The objective must be stated before selecting a threshold.
