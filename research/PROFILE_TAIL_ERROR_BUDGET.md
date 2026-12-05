# Finite-radius tail error budget for profile enstrophy certificates

**Date:** 2026-12-05  
**Status:** explicit conditional truncation bounds; not a profile existence or blow-up theorem.

## 1. Purpose

The periodic-profile enstrophy identity and its strain refinements are whole-space statements. A numerical verifier, however, evaluates a finite spatial domain. This note gives explicit deterministic tail budgets that can be added to outward-rounded core-domain intervals. It makes clear which pointwise estimates must be certified before a finite-box calculation can support a whole-space inequality.

Let the smooth profile be periodic in similarity time and suppose, uniformly over one period and for r=|y|>=R0,

- |nabla W(y,s)| <= C1 r^(-2),
- |Delta W(y,s)| <= CDelta r^(-3),
- |Omega(y,s)| <= Comega r^(-2),
- |nabla Omega(y,s)| <= CgradOmega r^(-3).

These are hypotheses, not consequences of |W|=O(r^(-1)) alone. Constants are uniform in s.

## 2. Exact radial tail integrals in three dimensions

For alpha>3,
\[
\int_{|y|>R}|y|^{-\alpha}\,dy
=4\pi\int_R^\infty r^{2-\alpha}\,dr
=\frac{4\pi}{\alpha-3}R^{3-\alpha}.
\]

Consequently, for every R>=R0,

\[
\int_{|y|>R}|\nabla W|^2\,dy
\le \frac{4\pi C_1^2}{R},
\qquad
\int_{|y|>R}|\Delta W|^2\,dy
\le \frac{4\pi C_\Delta^2}{3R^3},
\]
\[
\int_{|y|>R}|\Omega|^2\,dy
\le \frac{4\pi C_\omega^2}{R},
\qquad
\int_{|y|>R}|\nabla\Omega|^2\,dy
\le \frac{4\pi C_{\nabla\omega}^2}{3R^3}.
\]

For the cubic gradient contraction
\[
N(W)=\int \partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy,
\]
the sharp trace-free matrix estimate already established in WEIGHTED_STRAIN_THRESHOLD.md yields
\[
\left|\int_{|y|>R} C(\nabla W)\,dy\right|
\le \frac1{\sqrt6}\int_{|y|>R}|\nabla W|^3\,dy
\le \frac{4\pi C_1^3}{3\sqrt6 R^3}.
\]
The last constant follows from 4pi times the radial integral of r^-6, namely 4pi/(3R^3).

These estimates are instantaneous and uniform in similarity time, so they remain valid after averaging over any finite similarity period.

## 3. How to use the budget

Suppose a finite-box computation returns an outward-rounded interval I_R for a period-averaged quantity. For the enstrophy identity
\[
\overline{N}+\nu\overline{\|\Delta W\|_2^2}
+\tfrac14\overline{\|\nabla W\|_2^2}=0,
\]
the omitted exterior contribution has absolute value at most
\[
E_R=
\frac{4\pi C_1^3}{3\sqrt6 R^3}
+\frac{4\pi\nu C_\Delta^2}{3R^3}
+\frac{\pi C_1^2}{R}.
\]
Thus the whole-space residual lies in I_R+[-E_R,E_R], provided all three tail constants and the finite-box quadrature enclosure are rigorous.

For the vorticity identity, an analogous budget is
\[
E_R^{\omega}=
\frac{4\pi\nu C_{\nabla\omega}^2}{3R^3}
+\frac{\pi C_\omega^2}{R}
+\text{(certified stretching-tail bound)}.
\]
A stretching-tail bound must be supplied separately; it cannot be inferred from the four constants above unless an additional pointwise strain bound is certified.

## 4. Important non-implications

1. A numerical fit to r^-2 or r^-3 is not a rigorous tail bound.
2. The velocity estimate |W|<=C r^-1 alone does not imply the derivative estimates assumed here.
3. The finite-radius bounds do not prove the profile equation, similarity-time periodicity, or stability.
4. The enstrophy identity can be checked with these bounds without assuming W is in L2; the unweighted kinetic-energy identity has a different and more severe critical-tail obstruction.
5. The tail budget is a verifier component, not a blow-up result.

## 5. Reproducibility

Run `python3 research/check_profile_tail_error_budget.py`. The checker uses exact rational arithmetic for the radial exponents and coefficients after factoring out 4pi and the profile constants. It validates the dimension-three powers and the general dimension-dimension formula; it does not certify any profile constants or floating-point interval computation.
