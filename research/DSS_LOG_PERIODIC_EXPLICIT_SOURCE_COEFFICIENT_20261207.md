# Explicit leading DSS source coefficient from a log-periodic tail

Date: 2026-12-07 UTC
Parent: `DSS_LOG_RADIUS_PERIOD_UNIFORM_MONODROMY_20261207_GPT62.md` and `DSS_NEXT_ORDER_PERIOD_RESOLVENT_BOUND_20261207.md`
Classification: conditional asymptotic identity; not a profile construction, certificate verification, or blow-up theorem.

## 1. Purpose

The period-resolvent lemma requires a genuine coefficient limit
`e^(2 tau) E(s,tau,omega) -> E2(s,xi,omega)`. The leading-tail theorem supplies only
`F=V_infinity(xi,omega)+O(e^(-2 tau))`. This note identifies the candidate coefficient explicitly, provided the remainder has differentiated bounds and the canonical pressure has the corresponding asymptotic expansion.

Set `xi=log r-s/2` and
`W0(s,r omega)=r^(-1) V(xi,omega)`, where `V=V_infinity` is smooth and periodic/twisted-periodic in xi.

## 2. Polar differential identities

All vector components below are interpreted in a fixed Cartesian frame; `Delta_S` and `grad_S` act componentwise on their angular dependence. For a scalar/component field `r^a phi(log r,omega)` in three dimensions,

```
Delta [r^a phi] = r^(a-2) [
  partial_xi^2 + (2a+1) partial_xi + a(a+1) + Delta_S
] phi.
```

At `a=-1`,
```
Delta W0 = r^(-3) (partial_xi^2 - partial_xi + Delta_S) V.
```

For a scalar component `g=r^(-1)phi(xi,omega)`,
```
grad g = r^(-2) [ omega (partial_xi-1)phi + grad_S phi ].
```
Consequently, writing `V_r=V dot omega` and `V_T=V-V_r omega`,
```
(W0 dot grad) W0
 = r^(-3) [ V_r (partial_xi-1)V + V_T dot grad_S V ].
```

Suppose the canonical Leray pressure has an asymptotic coefficient
`q0(s,r omega)=r^(-2) Q(xi,omega)`, with a differentiated remainder. Then
```
grad q0 = r^(-3) [ omega (partial_xi-2)Q + grad_S Q ].
```

## 3. Candidate source coefficient

For the backward DSS profile convention
`partial_s W + (W+y dot grad W)/2 + (W dot grad)W + grad q - nu Delta W=0`,
the rescaled source is
`E=e^tau[nu Delta W-(W dot grad)W-grad q]`.

Under the differentiated asymptotics stated below, its leading coefficient is

```
E2(xi,omega) =
  nu (partial_xi^2 - partial_xi + Delta_S) V
  - V_r (partial_xi - 1)V
  - V_T dot grad_S V
  - omega (partial_xi - 2)Q
  - grad_S Q.
```

It is independent of s in the untwisted co-rotating profile coordinates; for twisted DSS, the same expression transforms equivariantly under the angular rotation and the xi shift. This is the explicit candidate to insert into the period-resolvent formula, not an assertion that the limit exists.

## 4. Conditional remainder statement

Assume on one similarity period, as r tends to infinity,
`W=W0+R`, with for j=0,1,2,
`|D^j R| <= C_j r^(-3-j)`,
and assume the canonical pressure satisfies
`q=q0+S`, `|D S|<=C r^(-5)`, where `q0=r^(-2)Q(xi,omega)` and its derivatives have the corresponding homogeneous-log-periodic bounds.

Then:
- `Delta R=O(r^-5)`;
- `(W dot grad)W-(W0 dot grad)W0=O(r^-5)`;
- `grad S=O(r^-5)`.

Since `e^tau=r`, multiplication by `e^(2tau)=r^2` after forming `E` multiplies the unscaled residual by `r^3`; the stated O(r^-5) errors therefore contribute O(r^-2), which vanish uniformly. Hence
`e^(2tau) E(s,tau,omega) -> E2(xi,omega)`.

The pressure remainder hypothesis is substantive: it must be proved for the canonical whole-space Leray pressure, not inferred from the Poisson equation alone. In particular, harmonic gauge ambiguity must be excluded and the nonlocal contribution of the tail must be controlled.

## 5. Consequence for the next-order corrector

If the differentiated expansion is strong enough to justify coefficient extraction, then the next-order equation is
`(partial_s-1)Z3=E2`, with the DSS twisted-period boundary condition. The already-proved resolvent estimate then gives
`||Z3(0)||_X <= ||E2||_(L-infinity_s X)`
whenever the monodromy is contractive on the chosen coefficient space.

This closes the algebraic identification of the candidate forcing coefficient, conditional on the stated pressure/remainder estimates. It does not prove those estimates, construct V, verify the Alpöge–Buckmaster certificate, or imply physical-time blow-up.

## 6. Outstanding obligations

1. Prove the canonical pressure expansion `q=r^-2 Q+O(r^-4)` (or the precise weaker remainder sufficient here) from the actual profile and its log-periodic tail, including the far-field part of the Riesz integral.
2. Establish differentiated `O(r^-3)` velocity remainder from the profile equation/certificate; the leading-tail envelope alone is insufficient.
3. Specify the Banach space X and verify twisted monodromy is contractive there.
4. Check the exact similarity-time orientation and pressure sign against the target paper.
5. Only then feed a certified enclosure of E2 into the period-resolvent bound.

**Status:** conditional coefficient formula derived; no numerical profile, certificate bytes, worker dispatch, merge, or push is claimed.
