# Symmetry selection rule for scalar pressure multipoles in the C19–C2 DSS class

**Date:** 2026-12-07  
**Status:** exact representation-theoretic selection rule; conditional on the two spatial symmetries being inherited by the scalar pressure. Not a pressure-decay estimate or blow-up result.

## Setup

Let a scalar field p on an exterior region be invariant under
- the rotation Rz(2π/19) about e3; and
- the half-turn Sx(π) about e1, represented by diag(1,-1,-1).

These are the two spatial symmetries stated for the Alpöge–Buckmaster candidate class. The pressure inherits them if it is defined by the canonical rotationally covariant pressure operator with a symmetry-compatible normalization.

Expand an angular trace in complex spherical harmonics:
\[
p(r,\omega)=\sum_{\ell\ge0}\sum_{m=-\ell}^{\ell}p_{\ell m}(r)Y_\ell^m(\omega).
\]

## Selection rule

Invariance under Rz(2π/19) gives
\[
p_{\ell m}=0\quad\text{unless }m\equiv0\pmod {19}.
\]
For 0≤ℓ≤18, this leaves only m=0. Since
\[
Y_\ell^0(\pi-\theta, -\phi)=(-1)^\ell Y_\ell^0(\theta,\phi),
\]
invariance under Sx(π) then forces ℓ even.

Therefore, through angular degree 18, the only allowed scalar sectors are
\[
\boxed{(\ell,m)=(0,0),(2,0),(4,0),\ldots,(18,0).}
\]
At degree 19 and above, modes with m=±19,±38,… become available, subject to the half-turn relation between the m and -m coefficients. The exact general condition is invariance under both group generators, not merely even ℓ.

## Consequence for pressure multipoles

The scalar monopole is allowed. The scalar dipole (ℓ=1) is forbidden. The first nonconstant angular multipole permitted by the symmetry is the axisymmetric quadrupole (ℓ=2,m=0).

If, in addition to the symmetry, an exterior pressure representation has a justified decaying harmonic multipole expansion
\[
p(r,\omega)=\sum_{\ell,m}c_{\ell m}r^{-\ell-1}Y_\ell^m(\omega),
\]
then the first *allowed* nonconstant decaying term is
\[
c_{20}r^{-3}Y_2^0(\omega).
\]
This is a selection statement only: it does not prove c20 is nonzero, nor that the Navier–Stokes pressure is harmonic outside a compact set, nor that the required moments converge.

## Proof

The rotation acts diagonally:
\[
Y_\ell^m(\theta,\phi+2\pi/19)
=e^{2\pi i m/19}Y_\ell^m(\theta,\phi).
\]
A fixed coefficient can therefore survive only if the phase is one. For ℓ≤18, |m|≤ℓ<19, hence m=0. Under the half-turn about e1, the polar coordinates transform as (θ,φ)↦(π-θ,-φ). The associated Legendre parity identity gives the factor (-1)^{ℓ+m}; with m=0 this is (-1)^ℓ. Thus only even ℓ survive below degree 19. Orthogonality of the spherical harmonics makes these coefficient-wise constraints exact.

## Falsifiable use and limitations

1. Check that the exact candidate pressure, not just the approximate velocity, inherits both symmetries under the chosen pressure normalization.
2. Use this rule to remove scalar ℓ=1 pressure coefficients in any angular projection or certificate audit.
3. Do not infer r^-3 pressure decay from symmetry alone. The exterior harmonic expansion and moment convergence are separate analytic hypotheses.
4. The rule does not remove the ℓ=2 quadrupole. That coefficient must be estimated or computed from the full nonlocal pressure source, including core and tail contributions.
5. A rotating similarity-time phase is compatible with the rule only if the two spatial symmetries hold phasewise; period-averaged symmetry is not a substitute.
6. This scalar pressure selection rule is distinct from the vector-valued cutoff-stress dipole identity. Both should be checked, but neither alone closes the pressure-tail estimate.

## Research consequence

The next pressure task is no longer to search for a generic scalar dipole in this symmetry class. It is to derive a rigorous quadrupole/tail bound for the canonical Riesz pressure and to control the phase-dependent remainder. A useful certificate audit should report the ℓ=2 coefficient explicitly and verify the symmetry constraints on all retained angular modes.


## Full-degree coefficient relation

The half-turn condition can be stated at every degree. Directly from
\[
Y_\ell^m(\pi-\theta,-\phi)=(-1)^\ell Y_\ell^{-m}(\theta,\phi),
\]
the coefficients of an invariant scalar field satisfy
\[
\boxed{c_{\ell,m}=(-1)^\ell c_{\ell,-m}.}
\]
Together with the C19 condition, this gives the complete selection rule:
- coefficients vanish unless m is a multiple of 19;
- for m=0, odd ℓ vanish;
- for each nonzero m=19k with |m|≤ℓ, the ±m pair is constrained by the displayed relation (one complex degree of freedom remains, with the usual reality condition for real p).

Thus high-degree modes do not simply become unrestricted at ℓ=19: they enter in symmetry-compatible ±19 pairs. This paired relation is the exact half-turn constraint and supersedes any interpretation that every m divisible by 19 independently survives.
