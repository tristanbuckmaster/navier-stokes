# Exact-rational quaternion audit of the rotating-DSS Floquet defect

**Date:** 2026-12-07
**Status:** exact algebraic regression for the finite-dimensional identity; no profile construction or blow-up result.
**Parent:** `DSS_ROTATING_DEGREE_ONE_FLOQUET_SHARP_TRANSVERSE_TAIL_20261207_GPT62.md`.

## Identity under audit

Let (Q\in SO(3)) be a rotation represented by a unit quaternion
(q=(w,v)), where (v\in\mathbb R^3), (w^2+|v|^2=1). Its rotation
angle satisfies (sin^2(\theta/2)=|v|^2), and its fixed axis is parallel
to (v) when (v\ne0).

For every (f\in\mathbb R^3), the Floquet defect obeys
\[
\boxed{|(Q-I)f|^2
=4\bigl(|v|^2|f|^2-(v\cdot f)^2\bigr).}
\tag{1}
\]
The right-hand side is (4|v|^2|f_\perp|^2), since
(f_\perp=f-(f\cdot v)v/|v|^2). Thus (1) is exactly the
transverse Floquet identity, expressed without choosing a unit axis or
evaluating trigonometric functions.

## Proof

Write (n=v/|v|) and decompose (f=f_\parallel+f_\perp), with
(f_\parallel=(f\cdot n)n). The quaternion rotation fixes
(f_\parallel) and acts on (n^\perp) as a planar rotation by
(\theta). Therefore
\[
|(Q-I)f|^2
=4\sin^2(\theta/2)|f_\perp|^2
=4|v|^2\left(|f|^2-\frac{(v\cdot f)^2}{|v|^2}\right),
\]
which is (1). If (v=0), then (q=(\pm1,0)), (Q=I), and both sides
vanish.

## Exact-rational regression

`check_dss_floquet_quaternion_identity_20261207.py` constructs the
standard quaternion rotation matrix and checks (1) using Python
`Fraction` arithmetic only. It covers six rational unit quaternions,
all 125 integer vectors in ([-2,2]^3) for each quaternion, exact
annihilation of the axis component, and invariance under (q\mapsto-q).

The checker verifies the algebraic identity for its finite test set; the
proof above establishes the identity for all unit quaternions and all
vectors. The regression is not an interval certificate for the
Navier–Stokes profile.

## Research consequence

The profile-level necessary condition remains
\[
R^3\,2|\sin(\theta/2)|\,|f_\perp(R)|\longrightarrow0
\]
when the corresponding boundary term must vanish. The quaternion form
makes the geometric content explicit: only the component orthogonal to
the monodromy axis contributes. No scalar bound on (|f|), and no
laboratory-frame phase average alone, substitutes for this transverse
trace estimate.

For an exact fixed nonidentity rotation, the factor (2|\sin(\theta/2)|)
is a positive constant and the sharp tail gate is
(R^3|f_\perp(R)|\to0). For scale-dependent approximate monodromy,
the gap and transverse tail must be estimated jointly. This note does
not establish that the Alpöge–Buckmaster profile has rotating monodromy.
