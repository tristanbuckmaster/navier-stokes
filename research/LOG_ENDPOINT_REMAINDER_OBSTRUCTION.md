# Conditional exclusion of a nonzero logarithmic tail for periodic 3D profiles

**Date:** 2026-12-05
**Status:** conditional nonexistence lemma under explicit far-field bounds
**Problem:** smooth unforced 3D Navier–Stokes similarity profile, periodic in similarity time.

## Statement

Let \(W(s,y)\) be a smooth, divergence-free, \(S\)-periodic solution of
[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0.
]
Suppose, uniformly in \(s\in[0,S]\) and \(\theta\in S^2\),
[
W(s,r\theta)=r^{-3/2}A(s,\theta)+o(r^{-3/2}),
]
and assume the additional far-field bounds
[
|\nabla W(s,y)|\leq C r^{-5/2},\qquad
|q(s,y)|\leq C r^{-3}
]
for sufficiently large \(r\), with local smoothness sufficient for the integrations by parts below.

Then the localized, period-averaged profile energy identity forces
[
\int_0^S\int_{S^2}|A(s,\theta)|^2\,d\theta\,ds=0.
]
In particular, a nonzero continuous angular coefficient \(A\) is impossible under these hypotheses.

## Proof audit

Choose a smooth radial cutoff \(\chi_R(r)=\chi(r/R)\), equal to one for \(r\leq R\) and zero for \(r\geq2R\). Put
[
E_R(s)=\int\chi_R^2|W|^2\,dy,\qquad
D_R(s)=\int|W|^2y\cdot\nabla(\chi_R^2)\,dy.
]
The assumed tail gives
[
E_R(s)=\log R\int_{S^2}|A(s,\theta)|^2\,d\theta+o(\log R),
\qquad D_R(s)=O(1).
]
Pairing the profile equation with \(W\chi_R^2\), then integrating over one similarity-time period, eliminates the time derivative. In dimension three the similarity transport and amplitude terms are exactly
[
-\frac14(E_R+D_R).
]
Their period average is therefore
[
-\frac14\log R\int_0^S\int_{S^2}|A|^2\,d\theta\,ds
+o(\log R).
]

The remaining terms cannot balance this logarithm under the stated bounds:

- Viscosity: \(\int|\nabla W|^2\chi_R^2\) is uniformly bounded because its far-field radial majorant is \(r^2r^{-5}=r^{-3}\), which is integrable.
- Viscous cutoff boundary: \(\int |W||\nabla W||\nabla\chi_R^2|=O(R^{-2})\).
- Convection cutoff boundary, after using divergence-free cancellation: \(\int |W|^3|\nabla\chi_R^2|=O(R^{-5/2})\).
- Pressure cutoff boundary: \(\int |q||W||\nabla\chi_R^2|=O(R^{-5/2})\).

Thus every non-drift term is \(O(1)\) or smaller. Dividing the period-averaged identity by \(\log R\) and taking \(R\to\infty\) forces the angular mass to vanish.

## Why this matters

This closes the specific \(r^{-3/2}\) logarithmic endpoint left open by the power-tail coefficient calculation, provided the derivative and pressure decay assumptions hold. It is stronger than merely observing a nonzero drift coefficient: the remaining terms have been assigned explicit integrable or decaying bounds.

## Limitations

- The bounds \(\nabla W=O(r^{-5/2})\) and \(q=O(r^{-3})\) are hypotheses, not consequences of the velocity asymptotic alone.
- The result excludes only this tail class; it does not classify all possible profiles.
- A logarithmic or matched asymptotic with different derivative/pressure behavior is not covered.
- This is a conditional profile nonexistence result, not a construction or proof of finite-time blow-up.

## Reproduction

Run `python3 research/check_log_endpoint_remainder_scales.py` for exact-rational checks of the energy, viscosity, viscous-boundary, convection-boundary, pressure-boundary and drift exponents.
