# Finite DSS tail expansion: resonant source-cancellation hierarchy

**Date:** 2026-12-07
**Status:** exact finite-expansion identity and necessary coefficient conditions; not a profile construction.

## 1. Projected identity

Use the degree-one radial operator
\[
L_5=\partial_r^2+4r^{-1}\partial_r,
\qquad
S=\nu L_5f-\tfrac12(rf)'.
\]
For a power \(r^{-1-\delta}\),
\[
L_5r^{-1-\delta}=(\delta-2)(\delta+1)r^{-3-\delta},
\quad
-\tfrac12(r r^{-1-\delta})'=\tfrac\delta2r^{-1-\delta}.
\]

## 2. Finite multi-tail expansion

Let
\[
f(r)=Ar^{-1}+\sum_{j=1}^m B_jr^{-1-\delta_j},
\qquad \delta_j>0,
\]
with distinct exponents. Collect source terms by the index \(\sigma\) in the radial power \(r^{-1-\sigma}\). The exact coefficient is
\[
\boxed{
C_\sigma=
\mathbf 1_{\{\sigma=2\}}(-2\nu A)
+\frac{\sigma}{2}B_\sigma
+\nu(\sigma-4)(\sigma-1)B_{\sigma-2}.
}
\tag{1}
\]
Here \(B_\alpha=0\) whenever no tail with exponent \(\alpha\) occurs. Formula (1) follows because the drift of the \(\sigma\)-tail contributes at \(r^{-1-\sigma}\), while viscosity acting on the \((\sigma-2)\)-tail contributes at the same power. The leading \(A/r\) term contributes only at \(\sigma=2\).

This identifies a two-step resonance chain: a tail can cancel the viscous image of a tail exactly two powers earlier. It is not valid to inspect each Laplacian term independently of the drift terms.

## 3. Necessary cancellation conditions

If the full source satisfies \(S=O(r^{-3-\varepsilon})\), then every coefficient at powers slower than \(r^{-3-\varepsilon}\) must vanish. In particular, for every represented \(0<\sigma\leq2+\varepsilon\), (1) must vanish (with the endpoint included when the bound is strict).

At the borderline \(\sigma=2\), the condition is
\[
B_2=2\nu A,
\]
if a \(B_2r^{-3}\) tail is present. If it is absent, the condition instead forces \(A=0\). For \(0<\sigma<2\), there is no preceding positive tail at \(\sigma-2\), so a nonzero \(B_\sigma\) cannot be hidden by a viscous image from this finite expansion.

For \(\sigma>2\), cancellation may propagate along the exponent chain:
\[
B_\sigma=-\frac{2\nu}{\sigma}(\sigma-4)(\sigma-1)B_{\sigma-2}.
\]
This relation applies only when the relevant exponents are present and the source coefficient at that power is required to vanish.

## 4. Momentum-trace compatibility

For the full-ball degree-one trace
\[
M_R=-\frac{2\pi}{3}R^3(Rf(R))',
\]
the finite expansion gives
\[
M_R=\frac{2\pi}{3}\sum_j\delta_jB_jR^{2-\delta_j}.
\]
Thus source cancellation and momentum-trace decay are separate constraints. Even if (1) cancels a source coefficient, the corresponding trace term may grow or remain constant unless its coefficient vanishes or is canceled by another contribution with the same exponent.

## 5. Falsifiable use

For a proposed DSS profile:
1. Extract its actual asymptotic exponents and coefficients.
2. Build the coefficient table (1), including cross-couplings separated by two radial powers.
3. Check all source cancellations required by the claimed source norm.
4. Independently check the momentum-trace sum.
5. Compare these identities with the phasewise Floquet boundary defect; Cesaro cancellation does not imply phasewise tail decay.

All statements above are exact for a finite power expansion. Infinite asymptotic series require uniform remainder control before coefficientwise conclusions can be passed to the limit. This note neither constructs a profile nor proves blow-up.
