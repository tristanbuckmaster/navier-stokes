# Exact constant correction in the all-order strain-moment bound

**Date:** 2026-12-05
**Status:** correction of a coefficient simplification; the underlying conditional inequality is unchanged. This is not a blow-up theorem.

## 1. Starting inequality

The all-order time-averaged strain-moment argument gives, for q in [2,4],

\[
Y_* \ge \nu C_q^{-1/q} C_S^{-3/2}(A/B)^{3/4},
\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]

At q=2, the sharp pointwise coefficient is C_2=1/3. Hence

\[
C_2^{-1/2}=\sqrt3.
\]

Separately,

\[
C_S^{-3/2}
=\left(\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}\right)^{-3/2}
=\frac{\sqrt3\,\pi}{2}.
\]

Multiplying these factors gives

\[
C_2^{-1/2}C_S^{-3/2}
=\sqrt3\,\frac{\sqrt3\,\pi}{2}
=\boxed{\frac{3\pi}{2}}.
\]

Therefore the correct q=2 specialization is

\[
\boxed{
Y_*\ge \frac{3\pi}{2}\,\nu(A/B)^{3/4}.
}
\]

## 2. Correction

The earlier final line in Section 6 of \`ALL_ORDER_TIME_AVERAGED_STRAIN_MOMENT_CLOSURE.md\` displayed \(3^{5/4}\pi/2\). That factor does not follow from the displayed \(C_2\) and \(C_S\): the product of the two square-root factors is \(3\), not \(3^{5/4}\).

This is a coefficient-only correction. The general q inequality, the q=2 optimality comparison within the stated family, and all hypotheses remain as stated. The corrected constant is smaller than the previously printed one by \(3^{-1/4}\), so this correction weakens rather than strengthens the claimed necessary lower bound.

## 3. Scope

The inequality is conditional on the smoothness, spatial decay, similarity-time periodicity, averaged enstrophy identity, and Sobolev interpolation hypotheses in the parent note. It is a necessary constraint on such a profile; it neither constructs a profile nor establishes finite-time blow-up.

## 4. Reproducibility

Run:

\`python3 -B research/check_q2_strain_constant_correction.py\`

The checker verifies the exact rational square identities underlying the two radical factors and the final coefficient. It does not verify the analytic profile hypotheses.
