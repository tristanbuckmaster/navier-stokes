# Necessary enstrophy balance for a periodic self-similar profile

**Date:** 2026-12-05  
**Status:** exact conditional identity; not an existence or blow-up theorem  
**Target:** smooth unforced 3D incompressible Navier–Stokes on `R^3`.

## 1. Profile equation and hypotheses

Use `tau=T-t`, `s=-log(tau)`, `y=x/sqrt(tau)`, and
`u(t,x)=tau^(-1/2) W(s,y)`, `p(t,x)=tau^(-1)q(s,y)`. The chain-rule
calculation gives

`partial_s W - nu Delta W + (W dot nabla)W`
`+ (1/2)(y dot nabla)W + (1/2)W + nabla q = 0`,
`div W = 0`.

Assume for this note that `W` is smooth, periodic in `s` with period `S>0`,
and has sufficient spatial decay (for example, Schwartz decay uniformly in
`s`) to justify all integrations by parts and eliminate boundary terms.
Assume `q` is the associated smooth pressure with compatible decay. These
are hypotheses for the identity, not consequences proved here.

## 2. Pair with minus the Laplacian

Take the spatial `L2` inner product of the momentum equation with `-Delta W`.
The time term is

`int partial_s W dot (-Delta W) dy = (1/2) d/ds ||nabla W||_2^2`.

The viscous term is `nu ||Delta W||_2^2`. The pressure term vanishes:

`int nabla q dot (-Delta W) dy = int q div(Delta W) dy = 0`,

because `div W=0` and hence `div(Delta W)=0`.

## 3. Exact contribution of the similarity drift

Write `G=||nabla W||_2^2`. Integration by parts gives

`int (y dot nabla W) dot (-Delta W) dy`
`= int sum_{i,j} partial_j(y dot nabla W_i) partial_j W_i dy`
`= G + (1/2) int y dot nabla(|nabla W|^2) dy`
`= (1-d/2)G`.

In dimension `d=3`, this is `-G/2`. The separate dilation-amplitude term
satisfies `int W dot (-Delta W) dy = G`. Including the coefficients `1/2`
in the profile equation, the combined drift contribution is

`(1/2)(1-3/2)G + (1/2)G = (1/4)G`.

This sign is important: the similarity drift contributes a positive enstrophy
term in the 3D profile equation.

## 4. Nonlinear stretching term

Set

`N(W)=int (W dot nabla)W dot (-Delta W) dy`.

A second integration by parts and incompressibility give the exact cubic form

`N(W)=int sum_{i,j,k} (partial_j W_k)(partial_k W_i)(partial_j W_i) dy`.

Indeed, differentiating `(W dot nabla)W_i` produces the displayed cubic
term plus `W_k partial_k(partial_j W_i) partial_j W_i`; the latter is
`(1/2) W dot nabla(|nabla W|^2)` and integrates to zero.

Unlike the viscous and drift terms, `N(W)` has no fixed sign. It is the only
term in this identity that can balance the positive terms.

## 5. Period-averaged necessary condition

Combining the terms yields, for each `s`,

`(1/2) dG/ds + nu ||Delta W||_2^2 + N(W) + (1/4)G = 0`.

Integrating over one period and using `G(s+S)=G(s)` gives

`average_s N(W) = - nu average_s ||Delta W||_2^2`
`                  - (1/4) average_s ||nabla W||_2^2`.

Thus every nontrivial smooth, decaying, periodic profile in this class must
have strictly negative period-averaged cubic stretching contribution. More
quantitatively,

`average_s[-N(W)] >= (1/4) average_s ||nabla W||_2^2`,

with the additional strictly positive viscous cost whenever `Delta W` is not
identically zero. This is a necessary condition, not a contradiction: the
cubic stretching term can be negative.

## 6. Research use and falsification protocol

For any proposed profile or numerical certificate:

1. Evaluate `G(s)`, `||Delta W(s)||_2^2`, and the cubic `N(W(s))` using the
   same spatial quadrature and boundary convention.
2. Independently evaluate `N` from both its Laplacian pairing and cubic-gradient
   forms; their discrepancy is a useful implementation diagnostic.
3. Bound quadrature, truncation, interpolation and floating-point errors with
   outward-rounded intervals before drawing a sign conclusion.
4. Check the period closure of `G` and the integrated identity, not only a
   pointwise residual of the profile PDE.
5. A rigorously positive lower bound for
   `average(N + nu||Delta W||_2^2 + (1/4)||nabla W||_2^2)` rules out that
   candidate profile under these hypotheses. A negative value alone does not
   prove existence or stability.

The identity is complementary to the previously recorded profile-equation
and scaling audits. It exposes a concrete signed balance that candidate
profiles must satisfy and gives an independent cross-check for numerical and
formal implementations.

## 7. Scope limitations

This calculation does not construct a profile, establish its periodicity,
prove the required decay, verify any unpublished certificate, or show that a
profile generates a solution from smooth finite-energy initial data. It does
not prove blow-up or global regularity for the original equation.
