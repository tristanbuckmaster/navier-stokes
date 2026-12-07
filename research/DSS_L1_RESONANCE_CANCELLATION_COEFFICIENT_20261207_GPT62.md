# DSS degree-one resonance: necessary cancellation coefficient

Date: 2026-12-07
Status: exact conditional coefficient identity; not a profile theorem.

## Setup

Assume the period-averaged degree-one poloidal radial mode obeys
```
S(r) = N_1(r) + q_1'(r)
     = nu (f'' + 4 f'/r) - (r f)'/2.
```
Here the pressure coefficient is the canonical pressure projection; it is not omitted.

Take a two-term asymptotic ansatz
```
f(r) = A/r + B r^(-1-delta) + o(r^(-1-delta)),
delta > 0,
```
with differentiated remainder strong enough to differentiate twice and with no remainder term at the same power.

Direct substitution gives
```
S(r) = -2 nu A r^-3
     + (delta B/2) r^(-1-delta)
     + nu B (delta-2)(delta+1) r^(-3-delta)
     + lower-order remainder.
```

For 0 < delta != 2, the coefficient of the correction power r^(-1-delta) in the nonlinear-plus-pressure source must be delta*B/2. At delta=2 this power coincides with the leading viscous resonance r^-3, so coefficients must be combined: the total r^-3 coefficient in N_1+q_1' is B-2*nu*A. This is a *necessary cancellation identity*, not a free parameter: N_1 and q_1 are determined by the candidate velocity and canonical pressure.

## Consequences

1. If B is nonzero and 0 < delta < 2, the cancellation is required at a rate slower than r^-3. An estimate N_1+q_1'=O(r^-3) is incompatible with this ansatz.
2. At delta=2, the correction drift and leading viscous resonance share the r^-3 power; the total nonlinear-plus-pressure coefficient is B-2 nu A.
3. If delta>2, the correction source is faster than r^-3, and the leading r^-3 coefficient is -2 nu A unless another term in the expansion contributes at that order.
4. If A=0, the leading viscous resonance disappears, but the drift cancellation requirement for B remains.

The full-ball degree-one momentum defect is
```
M_R = (2 pi delta B/3) R^(2-delta) + o(R^(2-delta)).
```
Thus the defect vanishes for this two-term ansatz only when delta>2 (or B=0); at delta=2 it tends to a nonzero constant for B != 0.

## Falsifiable candidate-profile test

For an actual candidate, independently:
- extract A, B and delta from the certified far-field expansion;
- compute the canonical pressure degree-one coefficient;
- compute the nonlinear degree-one coefficient;
- verify their sum has the required delta*B/2 coefficient;
- verify the next r^-3 coefficient, including the viscous resonance, rather than hiding it in big-O notation.

Failure of this identity falsifies the proposed asymptotic ansatz or the claimed profile equation/pressure normalization. Passing it is only a consistency check, not existence or blow-up.

## Scope

The derivation assumes ordinary periodicity after projection. For rotating DSS recurrence, first transform the vector profile and its degree-one coefficient into the co-rotating frame; do not average a fixed-frame coefficient as though it were periodic. The asymptotic remainder and canonical pressure hypotheses must be proved from the candidate certificate.

No blow-up theorem is claimed.
