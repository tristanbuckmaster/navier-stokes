# Rational-rotation Floquet gap restores one angular derivative for the pressure value resolvent

Date: 2026-12-07. Evidence: R1 conditional theorem; R2 exact-rational regression.

## Setup

Let `R` be a rotation about a fixed axis by angle `2 pi p/q`, with coprime integers `p,q`, `q>=1`. On scalar spherical harmonics `Y_l^m`, `-l<=m<=l`, its monodromy eigenvalue is `exp(2 pi i m p/q)`. Let `omega_1=2 pi/P` and Floquet frequencies be

`lambda_(n,m) = omega_1 (n + m p/q)`, `n in Z`.

For each scalar mode consider `Q''-(2l+1)Q'=-H`. At `lambda=0`, solvability forces the corresponding source coefficient to vanish; fix the homogeneous constant gauge by setting the zero-frequency coefficient of `Q` to zero. This compatibility is required for every invariant pair `q | m` and `n=-mp/q`, including all axisymmetric modes `m=0,n=0`.

## Theorem — rational twist gap and pressure-value estimate

Every nonzero Floquet frequency satisfies

`|lambda_(n,m)| >= omega_1/q`.

Consequently, for every `0<=theta<=1`, the pressure value resolvent obeys

`||Q||_(L2_F H^(s+theta)(S2)) <= (q/omega_1) C_theta ||H||_(L2_F H^s(S2))`,

where

`C_theta=max{(1+omega_1^2)^(-1/2), 3^(theta/2-1)}`

is the uniform derivative-resolvent constant from NS-57.

In particular, at `theta=1`, a rational spatial twist restores a full one-derivative angular gain for `Q`, not merely for `Q'`, provided all exact zero-frequency source modes satisfy the compatibility condition.

## Proof

Since

`n + mp/q = (qn+mp)/q`,

the numerator is an integer. If it is nonzero, its absolute value is at least one, proving the gap. If it is zero, the mode is exactly invariant under the combined temporal/spatial monodromy and the equation at zero frequency requires `H=0`; the gauge choice sets `Q=0` there.

For nonzero modes, the Fourier multipliers satisfy `Q'=i lambda Q`, hence

`|Q| = |Q'|/|lambda| <= (q/omega_1)|Q'|`.

Multiplying by the same angular Sobolev weights, summing orthogonal Floquet/spherical modes, and applying NS-57 gives the estimate.

## Arithmetic contrast

- Rational rotation: exact resonances occur, but after compatibility removes them the remaining frequencies have the uniform gap `omega_1/q`; the pressure value resolvent regains the full one-derivative gain.
- Irrational rotation: no nonzero `m` gives an exact resonance, but `||mp/q||` is replaced by `||m rho||`, which may be arbitrarily small. Diophantine lower bounds control the loss as in NS-53; no positive uniform Floquet gap follows for an irrational rotation.

The rational result is conditional on compatibility for every invariant angular mode. This is a substantive PDE obligation, not automatic from the scalar ODE. For a candidate Navier–Stokes profile, the nonlinear pressure source must be shown to have zero coefficient on every invariant zero-frequency mode.

## Validation and scope

Run `python3 -B research/test_ns58_rational_rotation_floquet_gap.py`. The exact-rational checker verifies the integer numerator gap for coprime `p/q`, identifies invariant modes, and checks the squared pressure-value multiplier bound against `(q/omega_1)^2 C_theta^2` over rational periods, angular degrees and temporal modes.

This is a conditional scalar pressure-resolvent theorem. It does not prove that the actual nonlinear source satisfies all invariant-mode compatibility conditions, nor does it construct a DSS profile, finite-energy initial data, or a blow-up solution.
