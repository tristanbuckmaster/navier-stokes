# Similarity-profile equation: chain-rule and sign audit

**Date:** 2026-12-05  
**Status:** exact chain-rule derivation; conditional on the similarity ansatz  
**Scope:** derive the rescaled Navier--Stokes profile equation independently from the physical unforced equations.

## 1. Starting point and variables

Start from
partial_t u + (u dot nabla_x)u = -nabla_x p + nu Delta_x u,
nabla_x dot u = 0.

Set tau=T-t>0, s=-log(tau), y=x/sqrt(tau), and use
u(t,x)=tau^(-1/2) W(s,y), p(t,x)=tau^(-1)q(s,y).

At fixed physical x,
ds/dt=1/tau,
dy/dt=y/(2tau),
and nabla_x=tau^(-1/2)nabla_y.

## 2. Time derivative

Apply the product and chain rules:
partial_t u
= (1/2)tau^(-3/2)W
  + tau^(-1/2)[tau^(-1) partial_s W
                + (y/(2tau)) dot nabla_y W]
= tau^(-3/2)[partial_s W + (1/2)W
             + (1/2)(y dot nabla_y)W].

The positive signs in the last two terms follow from tau=T-t and s=-log(tau). This is a frequent sign-error location.

## 3. Remaining terms

The spatial derivative and pressure terms are
(u dot nabla_x)u = tau^(-3/2)(W dot nabla_y)W,
nabla_x p = tau^(-3/2)nabla_y q,
Delta_x u = tau^(-3/2)Delta_y W,
nabla_x dot u = tau^(-1) nabla_y dot W.

All four terms in the momentum equation have the common factor tau^(-3/2). Cancelling it gives
partial_s W + (1/2)W + (1/2)(y dot nabla)W
+ (W dot nabla)W
= -nabla q + nu Delta W,
nabla dot W=0.

Equivalently, with every term on the left,
partial_s W - nu Delta W + (W dot nabla)W
+ (1/2)(y dot nabla)W + (1/2)W + nabla q=0.

## 4. Dimensional and sign checks

- The drift term is +(1/2)y dot nabla W on the left because the similarity coordinates expand as t approaches T at fixed x.
- The zeroth-order term is +(1/2)W on the left because velocity scales as tau^(-1/2).
- The viscous term is -nu Delta W when moved to the left, consistent with the dissipative sign in the physical equation.
- The pressure gradient has the same tau^(-3/2) scaling as all momentum terms.
- The divergence constraint is preserved because nabla_x dot u=tau^(-1)nabla_y dot W.

## 5. Useful invariant checks

For d spatial dimensions and the three-dimensional Navier--Stokes velocity scaling tau^(-1/2), the gradient L2 scaling exponent is -1+d/4. In d=3 it is -1/4, as independently derived in SELF_SIMILAR_BLOWUP_SCALING_AUDIT.md.

The profile equation is autonomous in s. Discrete self-similarity is encoded by periodicity in s, possibly modulo a fixed spatial isometry. The profile need not be stationary; replacing partial_s W by zero would impose an additional, generally unjustified hypothesis.

## 6. Scope and proof obligations

This derivation checks the PDE satisfied by a field of the stated similarity form. It does not construct W, prove its periodicity, establish its decay, or show that the associated physical solution has admissible smooth finite-energy initial data. Those are separate analytical and certificate obligations.

**Conclusion:** the similarity-profile equation and all scaling factors/signs above follow directly by the chain rule from the unforced Navier--Stokes equations. Any candidate profile solver, Lean statement, or numerical residual evaluator should use this convention as a regression reference.
