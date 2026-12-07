# Audit: homogeneity does not imply inversion parity for DSS velocity tails

Date: 2026-12-07
Status: exact structural counterexample and proof-hypothesis audit; not a profile construction.

## Finding

The finite-order pressure-resonance exclusion in
`DSS_ALL_ORDERS_PARITY_EXCLUSION_PRESSURE_RESONANCES_20261207_GPT62.md`
is valid under its explicit hypothesis
`U_j(-x)=(-1)^j U_j(x)`. That parity is an independent angular constraint:
it does **not** follow from homogeneity `U_j(lambda x)=lambda^{-j}U_j(x)`,
nor from incompressibility alone.

This matters because the parity cancellation is a potentially powerful
pressure simplification, but it cannot be applied to a candidate profile
until its angular parity is proved from an actual symmetry or coefficient
calculation.

## Counterexample family: homogeneous, divergence-free toroidal fields

Let `Y_l` be a scalar spherical harmonic and define the toroidal vector
spherical harmonic
`T_l(omega)=omega x nabla_S Y_l(omega)`.
For any integer j>=1, set
`U_{j,l}(r omega)=r^{-j} T_l(omega)`.

The field is homogeneous of degree -j. It is divergence-free because a
toroidal vector spherical harmonic is tangential and surface-divergence-free.
Its inversion parity is
`T_l(-omega)=(-1)^l T_l(omega)`,
which is controlled by l, not by j. Choosing l with parity different from j
violates the pressure lemma's parity hypothesis while preserving homogeneity
and incompressibility.

The regularity at the origin is irrelevant to this tail counterexample; the
field is considered on an exterior annulus r>R0. A smooth radial cutoff can
make it a globally smooth exterior-supported test field, but the cutoff
destroys exact homogeneity only in its transition annulus.

## Proof of the toroidal parity

The scalar harmonic satisfies
`Y_l(-omega)=(-1)^l Y_l(omega)`.
The spherical gradient, viewed as an ambient tangent vector, transforms as
`nabla_S Y_l(-omega)=(-1)^{l+1} nabla_S Y_l(omega)`.
Therefore
`T_l(-omega)=(-omega) x [(-1)^{l+1}nabla_S Y_l(omega)]
=(-1)^l T_l(omega)`.

The surface divergence of `omega x nabla_S Y_l` vanishes: on the unit sphere
it is the rotated surface gradient (the surface co-gradient), whose
divergence is zero by symmetry of the covariant Hessian contracted against
the antisymmetric area tensor.

## Consequence for pressure-resonance claims

The earlier parity theorem remains an exact conditional algebraic result.
Its hypotheses must be split into two separately verified items:

1. Homogeneous expansion and differentiated remainder bounds.
2. The additional inversion-parity law for every retained coefficient.

Neither item implies the other. In particular, a certificate that only
supplies radial decay or homogeneity does not authorize the parity
cancellation. If the candidate has a spatial symmetry group, derive its
action on each vector spherical-harmonic coefficient and check whether that
group actually enforces the required inversion parity.

For a rotating DSS monodromy Q in SO(3), inversion commutes with Q because
Q(-x)=-Qx. Thus a *proved* inversion-parity subspace is preserved by the
rotation action. This observation does not imply the profile belongs to
that subspace and does not remove a finite-period Floquet boundary defect.

## Falsifiable next step

For the authoritative candidate profile, extract the actual angular
coefficient decomposition and monodromy action. For each homogeneous order j:

- list the occupied toroidal, poloidal and radial spherical-harmonic modes;
- compute their inversion parity;
- verify the claimed symmetry forces (-1)^j, rather than merely checking
  homogeneity;
- only then apply the corresponding pressure-resonance exclusions;
- keep interior harmonic pressure multipoles and differentiated remainder
  estimates as independent obligations.

## Scope

This is a correction to the proof-hypothesis ledger, not a blow-up result.
It neither refutes nor verifies any external candidate. No profile
coefficients or certificate data have been supplied to this calculation.
