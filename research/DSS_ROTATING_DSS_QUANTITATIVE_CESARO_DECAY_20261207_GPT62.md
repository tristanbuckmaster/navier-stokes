# Quantitative Cesaro decay for non-finite-order rotating DSS monodromy

Date: 2026-12-07
Status: exact conditional recurrence lemma; not a profile existence result.

## Statement

Let Q in SO(3) be a rotation through angle theta about a unit axis e, with
theta not congruent to zero modulo 2 pi. Let Pi=e tensor e be the orthogonal
projection onto Fix(Q). For C_N=N^{-1} sum_{k=0}^{N-1} Q^k,

    C_N - Pi = N^{-1} (I-Q^N)(I-Q)^{-1} (I-Pi)

on the transverse plane. Consequently,

    ||C_N-Pi||_2 <= 2/(N |1-exp(i theta)|)
                    = 1/(N |sin(theta/2)|).

Thus the Cesaro projection onto the rotation axis has an explicit O(N^-1)
transverse error for every nonidentity rotation, including rotations of
infinite order. No superperiodicity assumption is needed.

For a profile coefficient satisfying h(s+P,r)=Q h(s,r), the average over
NP periods is exactly C_N(Q) times the one-period average. The integrated
time derivative contributes (Q^N-I)h(0,r)/(NP), whose norm is at most
2||h(0,r)||/(NP). The recurrence average therefore converges to the
rotation-axis projection, with an explicit finite-N error consisting of
the Cesaro transverse term and the endpoint term.

## Proof

On Fix(Q), C_N is the identity. On the orthogonal transverse plane, Q is
a planar rotation with complex eigenvalues exp(+-i theta). The geometric
series gives (1-exp(iNtheta))/(N(1-exp(i theta))). Its modulus is at most
2/(N|1-exp(i theta)|). Orthogonality makes this the operator norm on the
transverse plane. The recurrence integral is split into N periods; the
k-th period is Q^k times the first, proving the exact C_N factor. The
time-derivative integral telescopes to Q^N h(0)-h(0).

## Exact rational regression case

Take cos(theta)=3/5 and sin(theta)=4/5. This is a rational orthogonal
matrix, and its eigenvalue (3+4i)/5 is not a root of unity: if it were,
it would be an algebraic integer, whereas a rational algebraic integer
must be an integer and (3+4i)/5 is not a Gaussian integer. Hence Q has
infinite order. The exact bound is sqrt(5)/N.

The companion test checks rational matrix orthogonality, infinite-order
criterion, exact finite-N geometric sums in complex rational arithmetic,
and the stated operator-norm bound.

## Navier–Stokes relevance and limitations

For rotating discretely self-similar profiles, this gives a quantitative
way to isolate the invariant axial component without incorrectly replacing
the full profile by an ordinarily periodic one. It does not control the
transverse one-period Floquet defect in the physical full-ball momentum
trace, does not provide uniformity in radius, and does not establish the
profile recurrence for any numerical certificate. The transverse defect
must still be bounded separately in the actual profile norm.

This is a recurrence-algebra improvement only. No unforced blow-up or
regularity theorem follows without the profile, pressure, tail and
solution-construction obligations.
