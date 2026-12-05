# Audit: normalized superlevel-mass bound
**Date:** 2026-12-05
**Branch context:** research/dimension-decay-cutoff-threshold-20261205
**Purpose:** Independent correction note; does not edit or stage concurrent working-tree files.

## Claim
Let X be measurable with 0 <= X <= 1 on a probability space. Fix q>0 and 0<eta<=1. Put alpha=(1-eta)^q and P=mu{X>1-eta}. Since X^q<=1 on the superlevel set and X^q<=alpha on its complement,
`E[X^q] <= P + alpha(1-P) = alpha + (1-alpha)P`.
Consequently, if E[X^q]>=L and alpha<1,
`P >= max(0,(L-alpha)/(1-alpha))`.
The denominator is not optional.

For the profile moment hierarchy L=q*r-(q-1), with 0<=r<=1. Hence
`P_eta >= max(0,(q*r-(q-1)-(1-eta)^q)/(1-(1-eta)^q))`
for eta<1. At eta=1, the superlevel set is {X>0}; the formula has zero denominator and should be handled separately, not evaluated by division.

## Optimize over the moment order

For 0<eta<1, write a=1-eta, b=-log(a)>0, epsilon=1-r, and
`F(q)=(1-epsilon*q-a^q)/(1-a^q)`. Differentiating for real q>=2 gives
`F'(q)=epsilon*(-1+(1+b*q)*a^q)/(1-a^q)^2`.
Since exp(b*q)>1+b*q for b*q>0, we have (1+b*q)*a^q<1. Thus F is strictly decreasing when r<1, and constant at 1 when r=1. Clipping at zero preserves non-increase. Therefore, among all real moment orders q>=2, **q=2 gives the strongest superlevel-mass lower bound**. There is no need to search over higher integer moments for this particular tail estimate, even though higher moments remain useful for other consequences.

## Exact rational example
For r=9/10 and eta=1/2:
- q=2: L=4/5, alpha=1/4, P>=((4/5)-(1/4))/(3/4)=11/15.
- q=3: L=7/10, alpha=1/8, P>=((7/10)-(1/8))/(7/8)=23/35.
Thus q=2 is stronger than q=3 in this example. The unnormalized numerator 23/40 is not the q=3 probability lower bound.

## Research interpretation
This is a conditional measure-theoretic consequence of the assumed moment inequality. It does not establish existence of a Navier–Stokes profile, validate its hypotheses, or imply blow-up. The measure must be a probability measure weighted by enstrophy, with all time averaging and integrability assumptions stated.

## Reproduction
Run `python3 research/check_superlevel_mass_bound_correction.py`. The test uses fractions only and checks the elementary probability inequality plus the profile example. It is not a PDE solver or interval certificate.

## Integration note
The existing in-flight `PERIODIC_PROFILE_STRAIN_EXCESS_SUPERLEVEL_MASS.md` and companion checker were observed with concurrent uncommitted changes. This independent audit intentionally leaves them untouched. Before integrating, the owner should reconcile the duplicate note and remove contradictory assertions in one coordinated change.
