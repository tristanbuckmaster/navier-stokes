# Periodic self-similar profile: exact energy balance

**Date:** 2026-12-05
**Status:** exact conditional identity; not a profile-existence or blow-up theorem
**Target:** smooth unforced incompressible Navier–Stokes in dimension d.

## 1. Profile equation and hypotheses

With tau=T-t, s=-log(tau), y=x/sqrt(tau), u(t,x)=tau^(-1/2)W(s,y), and p=tau^(-1)q(s,y), the profile equation is

`partial_s W - nu Delta W + (W dot nabla)W
+ (1/2)(y dot nabla)W + (1/2)W + nabla q = 0,`
`div W = 0.`

Assume W is smooth, S-periodic in s, and decays sufficiently rapidly in y, uniformly in s, to justify integration by parts. Assume the pressure has compatible decay. These are hypotheses, not conclusions.

## 2. Pair with W

Take the spatial L2 inner product with W. The terms are:

- Time: `int partial_s W dot W = (1/2) d/ds ||W||_2^2`.
- Viscosity: `-nu int Delta W dot W = nu ||nabla W||_2^2`.
- Convection: `int (W dot nabla)W dot W = (1/2)int W dot nabla(|W|^2)=0`, by incompressibility and decay.
- Pressure: `int nabla q dot W=0`, by incompressibility and decay.
- Similarity transport: `(1/2)int (y dot nabla W) dot W = (1/4)int y dot nabla(|W|^2)=-(d/4)||W||_2^2`.
- Amplitude drift: `(1/2)||W||_2^2`.

Consequently, with E(s)=||W(s)||_2^2,

`(1/2) E'(s) + nu ||nabla W||_2^2 + ((2-d)/4)||W||_2^2 = 0.`

## 3. Period-averaged necessary condition

Integrating over one period eliminates E'(s):

`nu average_s ||nabla W||_2^2 = ((d-2)/4) average_s ||W||_2^2.`

This has immediate dimensional consequences:

- In d=1 or d=2, both sides force `average ||nabla W||_2^2=0`; with spatial decay this gives W=0. Thus there is no nonzero smooth decaying periodic profile in these dimensions under the stated hypotheses.
- In d=3, every nonzero profile must satisfy the exact averaged Rayleigh-quotient constraint `nu average ||nabla W||_2^2 = (1/4) average ||W||_2^2`.
- In d>2 the identity is a balance condition, not a contradiction.

For d=3 this L2 balance complements the enstrophy identity in `PERIODIC_SELF_SIMILAR_ENSTROPHY_BALANCE.md`. The two conditions constrain different spatial scales and should both be checked against any proposed profile or numerical certificate.

## 4. Falsification and verification protocol

For any candidate W, evaluate the period averages of `||W||_2^2` and `||nabla W||_2^2` independently. Bound spatial truncation, quadrature, interpolation and floating-point errors with outward-rounded intervals. A rigorously positive lower bound for the residual

`nu average ||nabla W||_2^2 - ((d-2)/4) average ||W||_2^2`

rules out that candidate under these hypotheses; a residual containing zero is merely consistent with the necessary identity and does not prove existence.

## 5. Scope

This calculation does not construct a profile, establish its decay or periodicity, verify the Buckmaster–Alpöge certificate, or prove that a profile produces a solution from admissible initial data. It is an exact necessary-condition audit only.
