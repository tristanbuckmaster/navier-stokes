# DSS critical-L3 logarithmic tail obstruction

Date: 2026-12-07
Status: exact conditional lemma; no claim about the unreleased certificate or existence of a singular solution.
Parent: MASTER_PROMPT.md; complements DSS_ANNULAR_RESIDUAL_DECAY_THRESHOLD_20261206_GPT62.md.

## Statement

Let I be a nonempty similarity-time interval and suppose, for each s in I, a profile on R^3 has the uniform far-field expansion

  W(s,r omega) = r^(-1) A(s,omega) + E(s,r,omega),

with sup_{s in I, omega in S^2} r^(1+delta)|E(s,r,omega)| <= C_E for r >= R0, delta > 0, and A continuous in (s,omega). If A(s*,.) is not identically zero for some s*, then the spatial L^3 norm of W(s*,.) on the exterior region is infinite.

## Proof

Fix s* with a = ||A(s*,.)||_{L^3(S^2)} > 0. The error obeys

  ||E(s*,r,.)||_L3(S2) <= (4 pi)^(1/3) C_E r^(-1-delta).

By the reverse triangle inequality,

  ||W(s*,r .)||_L3(S2) >= r^(-1) a - (4 pi)^(1/3) C_E r^(-1-delta) >= (a/2) r^(-1)

for all sufficiently large r. Polar integration therefore gives

  integral_{|y|>R1} |W(s*,y)|^3 dy >= (a^3/8) integral_{R1}^infinity dr/r = infinity.

Continuity of A makes its spherical L^3 norm bounded below on a sufficiently small time interval around any time at which it is nonzero, giving the uniform-in-time version by the same estimate.

## Consequence and scope

A nonzero homogeneous degree -1 velocity tail is exactly critical for three-dimensional L^3: it produces logarithmic divergence, not a finite L^3 profile norm. Thus a DSS candidate with this tail cannot simultaneously satisfy a global finite-profile-L^3 hypothesis. This is consistent with, rather than a contradiction to, the Escauriaza-Seregin-Sverak endpoint continuation criterion: a candidate singular solution must fail its uniform physical L-infinity-in-time L^3-in-space bound.

This lemma does not rule out a DSS blow-up profile, prove that a particular certificate has a nonzero leading coefficient, or establish smoothness/finite energy. It is a diagnostic: any argument asserting finite global L^3 while retaining a nonzero r^-1 velocity coefficient contains an incompatibility that must be resolved.

## Relation to the annular residual threshold

The residual estimate in DSS_ANNULAR_RESIDUAL_DECAY_THRESHOLD_20261206_GPT62.md concerns a residual tested against an annular solenoidal field and has critical decay threshold beta > 3/2 for relative smallness against an R^-1/2 signal. The present lemma concerns the velocity itself and the critical spatial exponent r^-1 for L^3(R^3). These are different quantities and thresholds; they must not be conflated.

## Verification checklist

- [x] Polar-coordinate power is r^2 (r^-1)^3 = r^-1.
- [x] Error is lower order in spherical L^3 by r^-delta.
- [x] Reverse triangle inequality supplies a lower bound, not merely an upper estimate.
- [x] The conclusion is logarithmic divergence.
- [x] The result is conditional on a uniform remainder and a nonzero leading coefficient.
- [ ] Verify the exact leading coefficient and remainder bounds for any concrete DSS certificate; certificate bytes are not assumed available.