# Angle-dependent Floquet defect: uniform and near-identity rotation thresholds

**Date:** 2026-12-07
**Status:** exact conditional finite-dimensional lemma and scaling classification; not a Navier–Stokes profile construction or blow-up result.
**Parent:** `DSS_ROTATING_DEGREE_ONE_FLOQUET_SHARP_TRANSVERSE_TAIL_20261207_GPT62.md`.

## 1. Exact identity

Let (Q_Rin SO(3)) be rotation through angle (	heta_Rin[0,pi]) about a fixed unit axis (e), and decompose a degree-one coefficient as
[
f_R=f_{parallel,R}e+f_{perp,R},qquad f_{perp,R}cdot e=0.
]
The one-period boundary defect has magnitude
[
|mathcal F_R|=C R^3 |(Q_R-I)f_R|,
]
where (C>0) is independent of (R) (for the normalization in the parent note, (C=4pi/(3P))). Orthogonality of the sine and cosine components in (e^perp) gives
[
|(Q_R-I)f_R|^2
=2(1-cos	heta_R)|f_{perp,R}|^2
=4sin^2(	heta_R/2)|f_{perp,R}|^2.
]
Consequently the exact, angle-uniform criterion is
[
oxed{quad mathcal F_R	o0
iff R^3,igl(2|sin(	heta_R/2)|igr)|f_{perp,R}|	o0.quad}
]
This is stronger and more precise than a tail condition on (|f_R|): the axis component is annihilated, while the transverse component is weighted by the spectral gap of (Q_R-I) on the rotation plane.

## 2. Uniform-angle and near-identity regimes

If (inf_R|sin(	heta_R/2)|>0), the criterion reduces to
(R^3|f_{perp,R}|	o0), as in the parent lemma.

If (	heta_R	o0), then (2sin(	heta_R/2)sim	heta_R). Suppose, only as an asymptotic model, that
[
|f_{perp,R}|asymp R^{-alpha},qquad
|sin(	heta_R/2)|asymp R^{-eta},qquad etage0.
]
Then
[
|mathcal F_R|asymp R^{3-alpha-eta}.
]
Thus the defect vanishes exactly when (alpha+eta>3), is order one at equality, and grows when (alpha+eta<3). A small monodromy angle can weaken the transverse trace obstruction, but it cannot be treated as zero without a quantitative rate.

For a fixed nonidentity rotation, (eta=0), recovering the sharp (alpha>3) condition. For the identity rotation, the defect is identically zero and no transverse tail condition follows from this identity.

## 3. Proof and scope

The restriction of (Q_R) to (e^perp) is the planar rotation matrix. Subtracting the identity and taking the Euclidean norm gives the squared factor
((cos	heta_R-1)^2+sin^2	heta_R=2(1-cos	heta_R)). The asymptotic classification follows by multiplying the two assumed power laws by (R^3).

The result is a robustness lemma for families of monodromy operators or approximate/scale-dependent recurrence laws. A single exact DSS solution with one fixed recurrence rotation has constant (	heta_R); the (eta>0) regime must not be attributed to that setting unless a scale-dependent or approximate symmetry is independently established.

## 4. Audit consequences

1. For exact fixed-angle rotational DSS, retain the parent (R^3|f_perp|	o0) gate.
2. For a family of approximate recurrence maps, estimate the transverse spectral gap (2|sin(	heta_R/2)|) and the transverse coefficient jointly.
3. Do not replace a small angle by zero; record its rate relative to the radial tail.
4. A vanishing laboratory-frame Cesàro average remains insufficient: the relevant quantity is the phasewise transverse coefficient times the monodromy gap.
5. This finite-dimensional correction does not establish profile existence, the pressure/source identity, or transfer to a physical Navier–Stokes solution.

## 5. Falsifiable next step

If a candidate construction uses annulus-dependent or approximate rotations, extract a quantitative bound for its monodromy angle on each annulus and combine it with a phasewise transverse coefficient estimate. If the construction has one fixed (Q), this extension adds no relaxation and the parent fixed-angle criterion is the applicable one.
