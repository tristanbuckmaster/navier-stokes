# Parity selection rule for resonant pressure logarithms in toroidal correction interactions

Date: 2026-12-07. Evidence: R1 analytic parity theorem; R2 exact-rational polynomial regression.

## Setup

Let `a=(-y,x,0)`, `c=z/r`, and for integer `j>=2` let

`U_j = a F_j(c) r^(-(j+1))`,

where `F_j(-c)=(-1)^j F_j(c)`. This includes the single spherical-harmonic choice `F_j=P_j`. Consider the cross stress

`T_ik = (U_j)_i(U_k)_k + (U_k)_i(U_j)_k`

between two such corrections. It has the form

`T_ik = 2 a_i a_k F_j(c)F_k(c) r^(-(j+k+2))`.

The double divergence is

`∂i∂k T_ik = r^(-(j+k+2)) G_jk(c)`,

with

`G_jk(c)=2[(1-c²){c(F_jF_k)' +(j+k+2)F_jF_k}-2F_jF_k]`.

## Theorem — the radial-resonant angular projection vanishes

The source radial power is `r^(-(j+k+2))`. A pressure harmonic `r^(-(L+1))P_L(c)` is radially resonant with this source precisely when `L=j+k-1`, since its Laplacian has radial power `r^(-(L+3))`.

By the parity assumptions, `F_jF_k` has parity `(-1)^(j+k)`. Differentiation reverses parity, multiplication by `c` reverses it again, and the factors `1-c²` and constants preserve parity. Thus `G_jk` has parity `(-1)^(j+k)`. But `P_(j+k-1)` has the opposite parity `(-1)^(j+k-1)`. Therefore

`∫_{-1}^1 G_jk(c) P_(j+k-1)(c) dc = 0`.

The coefficient of the resonant logarithmic pressure term is exactly this projection divided by `2L+1`, so it vanishes. Hence parity-matched toroidal correction-correction interactions do not generate a logarithmic pressure term at their own radial resonance.

## Exceptional degree -1 background

The base field `V=a/r²` corresponds to radial index `j=1` but angular factor `F_1=1`, which is even rather than odd. It does not satisfy the parity hypothesis. Its cross stress with `U_l=aF(c)r^(-(l+1))` produces the NS-56 functional

`h_l[F]=2l(l-1)/(2l-1) * (f_l - ((2l+1)/(2l-3)) f_(l-2))`,

which is generally nonzero and can force the resonant logarithmic pressure coefficient. Thus the exceptional base/correction interaction is not contradicted by the parity theorem.

## Consequence for rational-twist compatibility

Rational rotational monodromy has invariant `m=0,n=0` modes at every angular degree. The parity theorem says that, within the parity-matched toroidal correction family, correction-correction cross terms cannot cancel a radial-resonant log coefficient at `L=j+k-1`, because that coefficient is absent in each such pair separately. The NS-61 obstruction for the degree -1 background/correction channel therefore remains a genuine compatibility burden unless other channels (poloidal, non-axisymmetric, or parity-breaking terms) contribute.

## Limitations

This is a selection rule for the stated homogeneous toroidal cross interactions. It does not exclude cancellation by other vector components, by correction profiles with mixed parity, by non-axisymmetric terms, or by time-dependent mode coupling that changes the parity assumptions. It does not construct a DSS profile or prove blow-up.

## Validation

Run `python3 -B research/test_ns62_toroidal_parity_resonance_selection.py`. The checker uses exact rational Legendre polynomials to verify the double-divergence formula's parity, the vanishing resonant projection for a range of `(j,k)`, and the nonzero NS-56 base/correction witness. The all-degree result follows from parity and orthogonality, not from the finite test range.
