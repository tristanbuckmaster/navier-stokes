# Log-modulated DSS tail: sharp L^p and finite-energy thresholds

**Task:** NS-07-S17
**Date:** 2026-12-06
**Evidence:** R1 (elementary analytic tail criterion; no PDE profile construction)

## Theorem

Let p>0, R>e, and let W be a measurable vector field on {|x|>R} in R^3. Suppose that on a fixed angular patch Gamma subset S^2 of positive surface measure there are constants 0<c<=C<infinity such that, for almost every (r,theta) with r>R and theta in Gamma,

  c r^(-alpha) (log r)^(-beta) <= |W(r theta)|.

For sufficiency, additionally suppose the corresponding global upper bound

  |W(x)| <= C |x|^(-alpha) (log |x|)^(-beta)

holds for all |x|>R.

Then the tail integral of |W|^p has the sharp threshold:

- If p alpha > 3, the upper bound implies W is in L^p outside a ball.
- If p alpha < 3, the angular-patch lower bound implies W is not in L^p outside any ball.
- If p alpha = 3, membership holds exactly when p beta > 1, provided both bounds hold; if p beta <= 1, the lower bound forces divergence.

## Proof

Spherical coordinates reduce the radial integral, up to positive angular constants, to

  I_p = integral_R^infinity r^(2-p alpha) (log r)^(-p beta) dr.

If p alpha > 3, the power exponent is strictly less than -1, so the integral converges for every fixed beta. If p alpha < 3, the power exponent is greater than -1, so it diverges for every fixed beta.

At the critical exponent p alpha=3, substitute s=log r, so dr/r=ds. Then

  I_p = integral_(log R)^infinity s^(-p beta) ds,

which converges exactly when p beta>1. At p beta=1 it diverges logarithmically in s (equivalently like log log r); below that threshold it diverges more strongly. The lower angular-patch estimate proves necessity, and the global upper estimate proves sufficiency.

## Consequences for the critical r^-1 DSS tail

For alpha=1:

- p=2: p alpha=2<3, so every logarithmic correction (any finite beta) still has infinite kinetic energy. In particular, multiplying an r^-1 tail by (log r)^(-beta) cannot make it finite-energy.
- p=3: p alpha=3, so strong L^3 is possible exactly when beta>1/3.
- Thus a log-corrected r^-1 tail can be strong-L^3 while still having infinite L^2 energy. Strong-L^3 improvement alone does not repair the finite-energy obstruction.

For finite kinetic energy, the borderline spatial power is alpha=3/2. At alpha=3/2, the logarithmic correction must satisfy beta>1/2. This gives the exact tail threshold that a localized-core / outer-tail gluing construction must meet.

## Scope and limitations

This is a sharp integrability criterion for a prescribed two-sided asymptotic envelope. It does not show that any such field solves Navier–Stokes, satisfies incompressibility, has compatible pressure, or arises as the tail of a DSS profile. It does not control the transition-annulus stress, Bogovskii correction, viscous commutator, or time-dependent matching error.

The result sharpens the finite-energy admissibility test for the unforced DSS reconstruction program: logarithmic decay cannot rescue a nonzero r^-1 velocity tail in L^2; the spatial power must improve beyond r^(-3/2), or the profile must be localized and matched to a different outer field.

## Reproducibility

Run:

  python3 -m unittest research.test_dss_log_modulated_tail_threshold -v

The tests check the exact critical inequalities and the special L^2/L^3 thresholds. They are algebraic regression checks, not numerical PDE evidence.

## Next obligation

Derive the actual tail exponent and logarithmic envelope from the profile equation and pressure reconstruction, then combine this threshold with the solenoidal cutoff and H^-1 residual estimates in NS-07-S1/S3/S4/S5. The decisive open step remains a time-uniform transition-annulus matching theorem for an actual profile.
