# Critical sign correction: log-polynomial radial Laplacian and DSS recurrence

**Date:** 2026-12-07
**Status:** exact operator correction; supersedes the derivative-factor formulas in `DSS_LOG_POLYNOMIAL_TAIL_RESONANCE_OPERATOR_20261207_GPT62.md` and the recurrence quoted in `DSS_LOG_POLYNOMIAL_ZERO_EXPONENT_RESONANCE_CORRECTION_20261207_GPT62.md`. The zero-exponent surjectivity observation remains valid after this correction.

## 1. Re-derive from the Euler operator

Let \(\theta=r\partial_r\). In five radial dimensions,
\[
r^2 L_5=\theta(\theta+3),\qquad
L_5=\partial_r^2+4r^{-1}\partial_r.
\]
For \(f=r^{-1-\delta}P(y)\), \(y=\log r\), and \(D=\partial_y\),
\[
\theta f=r^{-1-\delta}(D-1-\delta)P.
\]
Consequently,
\[
\boxed{L_5 f=r^{-3-\delta}(D-1-\delta)(D+2-\delta)P.}
\]
The similarity drift remains
\[
-\tfrac12(rf)'=\tfrac12r^{-1-\delta}(\delta-D)P.
\]
Thus the corrected exact source is
\[
\boxed{S=\nu r^{-3-\delta}(D-1-\delta)(D+2-\delta)P
+\tfrac12r^{-1-\delta}(\delta-D)P.}
\]

For a constant polynomial this gives \(( -1-\delta)(2-\delta)=(\delta-2)(\delta+1)\), so the previously reported pure-power scalar coefficient was correct. The polynomial derivative terms, however, had incorrect signs.

## 2. Decisive check at the borderline exponent

At \(\delta=2\),
\[
\boxed{L_5(r^{-3}P(\log r))=r^{-5}(P''-3P').}
\]
Direct differentiation confirms this:
\[
f'=r^{-4}(P'-3P),\quad
f''=r^{-5}(P''-7P'+12P),\quad
4r^{-1}f'=4r^{-5}(P'-3P).
\]
Adding yields \(r^{-5}(P''-3P')\), not \(r^{-5}(P''+3P')\). The previous plus sign was wrong.

## 3. Correct coefficient recurrence

At the power \(r^{-1-\sigma}\), viscosity comes from \(\delta=\sigma-2\). Its polynomial factor is
\[
(D-1-(\sigma-2))(D+2-(\sigma-2))
=(D+1-\sigma)(D+4-\sigma).
\]
Therefore the corrected coefficient is
\[
C_\sigma=\tfrac12(\sigma-D)P_\sigma
+\nu(D+1-\sigma)(D+4-\sigma)P_{\sigma-2}
-2\nu A\,\mathbf1_{\{\sigma=2\}},
\]
and cancellation requires
\[
\boxed{(\sigma-D)P_\sigma
=-2\nu(D+1-\sigma)(D+4-\sigma)P_{\sigma-2}
+4\nu A\,\mathbf1_{\{\sigma=2\}}.}
\]

At \(\sigma=0\), this still has the form \(-DP_0=Q\). On the unrestricted polynomial ring it is solvable for every polynomial \(Q\), with a free additive constant; a degree cap or matching condition can introduce additional restrictions. The prior addendum's abstract surjectivity/kernel statement therefore survives, but its reference to the uncorrected parent recurrence must be read with the corrected factors above.

## 4. Scope and required follow-up

This is exact linear radial algebra only. It does not show that the nonlinear-plus-pressure source has the required coefficients, that an asymptotic expansion converges, or that a DSS profile exists. Before using any log-polynomial cancellation argument, re-run the coefficient hierarchy with the corrected factors and verify all signs directly from \(\theta(\theta+3)\).
