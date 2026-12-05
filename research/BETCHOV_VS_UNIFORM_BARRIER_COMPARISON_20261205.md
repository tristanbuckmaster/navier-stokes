# Betchov peak bounds versus the uniform DSS enstrophy barrier
**Date:** 2026-12-05
**Status:** exact scalar comparison under the hypotheses of the two source notes; no new profile or blow-up theorem.

## Source results
The Betchov cubic-strain note gives, with r=A/B>0 and K=3^(7/4)*sqrt(6)*pi/8,
```
X_* >= K [ nu*r^(1/4) + (1/4)*r^(-3/4) ]
Y_* >= K [ nu*r^(3/4) + (1/4)*r^(-1/4) ].
```
The uniform enstrophy barrier gives the stronger pointwise-in-similarity-time statement
```
inf_s X(s) >= 3*sqrt(6)*pi*nu^(3/4).
```

## Minimize the two Betchov scalar bounds
For the X bound, differentiation gives r=3/(4 nu). Substitution yields
```
X_* >= (3*sqrt(3)*pi/2)*nu^(3/4).
```
Since X_* >= inf_s X(s), the uniform barrier improves this universal peak-X lower bound by the exact factor 2*sqrt(2):
```
(3*sqrt(6)*pi)/(3*sqrt(3)*pi/2) = 2*sqrt(2).
```
Thus the Betchov estimate cannot improve the universal X peak constant already established by the uniform barrier.

For the Y bound, differentiation gives r=1/(12 nu). Substitution yields
```
Y_* >= (3*sqrt(3)*pi/4)*nu^(1/4).
```
This is an independent peak-Laplacian obstruction. The two source notes do not provide a matching uniform-in-s lower bound for Y(s), so no dominance comparison for Y_* is justified from these results alone.

## Research consequence
1. Retain the uniform barrier as the strongest available universal X constraint.
2. Retain the Betchov inequality's ratio-dependent pair (X_*,Y_*) as a coupled profile-certificate filter; do not advertise its X corollary as a stronger universal result.
3. For a validated profile certificate, interval-bound r=A/B and both period suprema, then test the original coupled inequalities before using their separately minimized corollaries.
4. A future improvement should seek a uniform-in-s control of Y(s), or a coupled estimate exploiting the profile equation beyond scalar period moments.

## Proof scope
The minimizers follow from one-variable differentiation on r>0; the equalities above are exact. This comparison inherits every PDE, decay, Betchov-boundary and smoothness hypothesis in the source notes. It does not validate those analytic hypotheses, a numerical profile, the missing certificate in the Alpöge–Buckmaster claim, or finite-time blow-up.
