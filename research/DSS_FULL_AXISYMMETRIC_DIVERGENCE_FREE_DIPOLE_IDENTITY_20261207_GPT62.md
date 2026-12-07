# Full axisymmetric divergence-free DSS tail: dipole moment identity

Date: 2026-12-07
Status: exact conditional angular identity and explicit smooth homogeneous example; not a Navier–Stokes profile or blow-up result.

## Theorem

Let a degree -1 axisymmetric velocity tail on R^3\{0} be
\[
U(r,\theta,\phi)=r^{-1}
\big(h(\mu)e_r+f(\mu)e_\theta+g(\mu)e_\phi\big),
\qquad \mu=\cos\theta.
\]
Assume the angular field is smooth at the poles and divergence-free. The spherical divergence condition is
\[
h(\mu)=\frac{d}{d\mu}\big(\sqrt{1-\mu^2}\,f(\mu)\big).
\]
Put \(F(\mu)=\sqrt{1-\mu^2}f(\mu)\); smooth pole behavior gives
\(F(\pm1)=0\).

For the radial cutoff dipole functional of the homogeneous stress
\(U\otimes U=r^{-2}V\otimes V\), its vector value is parallel to the
symmetry axis and
\[
J_z=2\pi\int_{-1}^1
\left[-\mu(h^2+f^2+g^2)+2hf\sqrt{1-\mu^2}\right]d\mu.
\]
The cross term is an exact boundary derivative:
\[
2hf\sqrt{1-\mu^2}=2F'F=(F^2)'.
\]
It integrates to zero. Therefore the full meridional-plus-toroidal
selection rule is
\[
\boxed{J_z=-2\pi\int_{-1}^1\mu(h^2+f^2+g^2)d\mu.}
\]
This extends the pure-toroidal selection rule: for a smooth axisymmetric
divergence-free homogeneous tail, the dipole vanishes exactly when the
first axial moment of the complete angular kinetic energy density vanishes.
Meridional/radial cross terms do not create an additional dipole after
the divergence constraint and pole boundary condition are used.

## Explicit smooth divergence-free example with nonzero dipole

Choose
\[
F(\mu)=(1-\mu^2)(1+a\mu),\quad
f(\mu)=\sqrt{1-\mu^2}(1+a\mu),\quad
h(\mu)=a-2\mu-3a\mu^2,\quad g=0.
\]
Then \(h=F'\), so the field is divergence-free. The tangential vector
\(f e_\theta\) is smooth at both poles because
\(f=\sin\theta(1+a\cos\theta)\). Direct polynomial integration gives
\[
\int_{-1}^1\mu(h^2+f^2)d\mu=\frac{8a}{3},
\qquad
J_z=-\frac{16\pi a}{3}.
\]
For example, \(a=1\) gives a smooth, divergence-free, degree -1
axisymmetric velocity tail with a nonzero order-one pressure dipole
functional. Thus divergence-free structure alone does not force the
borderline homogeneous tail contribution to vanish. Equatorial parity
(or another condition forcing the weighted first moment to vanish) is
substantive.

## Exact verification

The companion checker expands the polynomial integrand with rational
coefficients and verifies the identity for several rational values of
\(a\), including \(a=1\). It also checks the endpoint cancellation
\(F(1)^2-F(-1)^2=0\).

## Navier–Stokes relevance and limitations

This closes the angular algebra for a broad axisymmetric class and
identifies the exact scalar moment that must be extracted from a candidate
DSS tail. For a phase-dependent rotating profile, compute this moment at
each similarity phase before any Floquet/Cesaro averaging; a phase average
may only be used with the corresponding boundary-term theorem.

The example is a kinematically admissible divergence-free homogeneous
field, not a solution of the stationary similarity profile equation.
It neither proves nor disproves existence of an unforced DSS blow-up
profile. The pressure monopole, quadrupole, higher multipoles, interior
harmonic part, and full PDE residual remain separate obligations.


## Interpretation clarification

The computed \(J_z\) is the annular stress-cutoff functional, not the l=1 projection of the pressure source. The latter vanishes for every smooth divergence-free degree -1 velocity by the identity in `DSS_DIVERGENCE_FREE_HOMOGENEOUS_TAIL_NO_L1_PRESSURE_RESONANCE_20261207_GPT62.md`. A nonzero \(J_z\) records a boundary stress contribution; annular integration by parts must retain both boundary fluxes.
