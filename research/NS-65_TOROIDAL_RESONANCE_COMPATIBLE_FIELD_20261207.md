# Nontrivial divergence-free toroidal field with no quadratic pressure resonance logarithms

Date: 2026-12-07. Evidence: R1 exact exterior pressure construction; R2 exact-rational polynomial regression.

## Velocity field

Let `a=(-y,x,0)`, `r=|x|`, and `c=z/r`. Consider the nonzero exterior field

`u(x) = a r^(-2) + a P_3(c) r^(-3)` on `R^3 \ {0}`.

Each summand is divergence-free: its scalar amplitude is axisymmetric, while `a` is azimuthal and `a·grad(r)=a·grad(c)=0`. Hence `div u=0`.

The quadratic pressure source is `S=∂i∂j(u_i u_j)`, which splits into three radial powers: base/base (`r^-4`), base/correction (`r^-5`), and correction/correction (`r^-6`). Their pressure resonance degrees are respectively `L=1,2,3`.

## Exact resonance cancellation

For a toroidal cross-stress with radial indices `j,k`, angular product `A(c)`, and multiplicity `m=1` for a self term or `m=2` for a cross term, the source angular polynomial is

`G(c)=m[(1-c²){c A'(c)+(j+k+2)A(c)}-2A(c)]`.

- Base/base: `(j,k)=(1,1)`, `A=1`, resonance `L=1`. `G` is even, so its `P_1` coefficient vanishes.
- Base/correction: `(j,k)=(1,2)`, `A=P_3`, resonance `L=2`. `G` is odd, so its `P_2` coefficient vanishes. Equivalently, the NS-56 functional is zero because the `P_2` and `P_0` coefficients of `P_3` vanish.
- Correction/correction: `(j,k)=(2,2)`, `A=P_3^2`, resonance `L=3`. `A` and `G` are even, so the `P_3` coefficient vanishes.

Thus all three radial-resonant logarithmic pressure coefficients vanish for this nontrivial two-mode field.

## Exact no-log pressure solution

For a source term `r^(-(delta+2)) G_l P_l`, seek `p_l r^(-delta)P_l`. Since

`-Delta(r^(-delta)P_l) = [l(l+1)-delta(delta-1)] r^(-(delta+2))P_l`,

the nonresonant coefficient is

`p_l = G_l/[l(l+1)-delta(delta-1)]`.

At the resonant degree `l=delta-1`, the denominator is zero, but the corresponding `G_l` coefficient has just been shown to vanish. Set the free homogeneous harmonic coefficient to zero. Every remaining Legendre mode has a finite algebraic pressure coefficient. Therefore the full quadratic pressure Poisson equation for this exterior field has a finite sum of power-law pressure terms and requires no logarithmic particular solution.

The checker constructs the exact rational Legendre decomposition for all three stress terms, solves every nonresonant pressure coefficient, and reconstructs the source exactly.

## Interpretation and limitations

This is a counterexample to any claim that rational-twist invariant-mode compatibility alone forces every nonzero axisymmetric toroidal correction to vanish. It also shows why the shared-profile obstruction NS-61 cannot be applied to a general radial-dependent profile hierarchy.

It is only a divergence-free exterior velocity field with a solvable quadratic pressure Poisson equation. It does **not** solve the Navier–Stokes momentum equation: viscosity, time evolution, nonlinear transport balance, core regularity, finite-energy initial data and global matching are not addressed. It is a resonance-compatible test field, not a blow-up solution.

## Validation

Run `python3 -B research/test_ns65_toroidal_resonance_compatible_field.py`. All polynomial, Legendre projection, resonance cancellation and pressure reconstruction identities are checked with exact rational arithmetic.
