# Axisymmetric toroidal tail: exact dipole selection rule

**Date:** 2026-12-07
**Status:** exact conditional angular identity; not a profile construction or blow-up result.

## Setup

For a homogeneous degree -1 velocity tail
\[
U( r,\omega)=r^{-1}V(\omega),\qquad V\cdot\omega=0,
\]
the leading quadratic stress is
\[
U\otimes U=r^{-2}A(\omega),\qquad A=V\otimes V.
\]
For the radial cutoff dipole test from `DSS_HOMOGENEOUS_PRESSURE_DIPOLE_UNIVERSAL_ANGULAR_FORM_20261207_GPT62.md`, the exact limiting annular functional is
\[
J_k(A)=\int_{S^2}[-2(A\omega)_k+2\omega_k(\omega^TA\omega)-\omega_k\operatorname{tr}A]d\omega.
\]

## Pure axisymmetric toroidal component

Let
\[
V(\theta,\phi)=g(\mu)e_\phi,\qquad \mu=\cos\theta,
\]
with bounded measurable g. Since e_phi is orthogonal to omega,
\[
A\omega=0,\quad \omega^TA\omega=0,\quad \operatorname{tr}A=g(\mu)^2.
\]
Therefore
\[
J(A)=-\int_{S^2}\omega g(\mu)^2d\omega
=(0,0,-2\pi\int_{-1}^1\mu g(\mu)^2d\mu).
\]
This gives an exact selection rule: the toroidal self-stress has zero annular pressure dipole if and only if
\[
\int_{-1}^1\mu g(\mu)^2d\mu=0.
\]
In particular, equatorial parity g(-mu)^2=g(mu)^2 forces cancellation. For the model swirl V=sin(theta)e_phi, g(mu)^2=1-mu^2, so the dipole vanishes exactly.

## Important non-implication

Dipole cancellation does **not** imply that the pressure tail vanishes. The same model swirl has the exact pressure particular solution
\[
q(r,\theta)=-r^{-2}\cos^2\theta
=-r^{-2}(1/3+(2/3)P_2(\cos\theta)).
\]
It has nonzero monopole and quadrupole coefficients. Thus the dipole test detects only one angular moment; it cannot replace the full pressure multipole audit.

For a full axisymmetric profile with meridional and toroidal parts, cross-stress terms alter A. The criterion above applies only to the toroidal self-stress and must not be applied to the full tensor without including all cross terms.

## Research consequence

For a candidate DSS profile, extract its phase-dependent leading toroidal coefficient g(s,mu), compute
\[
M_1(s)=\int_{-1}^1\mu g(s,\mu)^2d\mu
\]
at each Floquet phase, and only then perform the justified time/Floquet projection. Also compute the monopole and quadrupole of the complete stress. A time-averaged zero M_1 does not justify discarding a phasewise nonzero boundary term unless the precise averaging theorem permits it.

This is an exact obstruction/selection rule for the pressure-tail audit, not evidence that an admissible DSS profile exists.
