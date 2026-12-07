# Exact Legendre functional for general toroidal cross-stress resonances

Date: 2026-12-07. Evidence: R1 exact analytic identity; R2 exact-rational polynomial regression.

## Setup

Let `a=(-y,x,0)`, `c=z/r`, and consider two axisymmetric toroidal homogeneous fields

`U_j = a F_j(c) r^(-(j+1))`,
`U_k = a F_k(c) r^(-(k+1))`,

with integer radial indices `j,k>=1`. Put `S(c)=F_j(c)F_k(c)` and `N=j+k`. The symmetric cross stress is

`T_ik = 2 a_i a_k S(c) r^(-(N+2))`.

A direct cylindrical-coordinate differentiation gives

`∂i∂k T_ik = r^(-(N+2)) G(c)`,

`G(c)=2[(1-c²){c S'(c)+(N+2)S(c)}-2S(c)]`.

The radial-resonant pressure harmonic has degree `L=N-1`, because `r^(-(L+1))P_L` has Laplacian proportional to `r^(-(L+3))P_L`.

## Theorem — exact two-coefficient resonance functional

For `L=j+k-1>=2`, let `S(c)=sum_{m>=0}s_m P_m(c)`. The coefficient of `P_L` in `G` is

`h_L = 2L(L-1)/(2L-1) * (s_L - ((2L+1)/(2L-3)) s_(L-2))`.

Equivalently, the resonant projection depends only on the two Legendre coefficients of the angular product `F_jF_k` at degrees `L` and `L-2`.

## Proof

The Legendre coefficient is

`h_L=(2L+1)/2 * integral_{-1}^1 G(c)P_L(c) dc`.

Substitute `G` and integrate the `c(1-c²)S'` term by parts. The boundary term vanishes. The adjoint angular factor simplifies to

`(1-c²)[L P_L-cP_L']`.

Using `(1-c²)P_L'=L(P_(L-1)-cP_L)` and `cP_(L-1)=(L P_L+(L-1)P_(L-2))/(2L-1)`, obtain

`(1-c²)[L P_L-cP_L'] = L(L-1)/(2L-1) * (P_L-P_(L-2))`.

Orthogonality, `integral P_m²=2/(2m+1)`, then yields the displayed two-coefficient formula.

## Consequences

1. **NS-56 recovery.** For the exceptional degree -1 background `V=a/r²`, take `j=1`, `F_j=1`, `k=l`, `F_k=F`. Then `S=F`, `L=l`, and the formula is exactly the NS-56 functional.
2. **NS-62 parity theorem.** If `F_j` and `F_k` have parities `(-1)^j` and `(-1)^k`, then `S` has parity `(-1)^(j+k)`, while both `P_L` and `P_(L-2)` have parity `(-1)^(j+k-1)`. Thus `s_L=s_(L-2)=0` and the resonant coefficient vanishes.
3. **Mixed-parity cancellation is explicit.** If either profile contains the opposite parity, the two coefficients `s_L` and `s_(L-2)` are the only possible contributions to this radial resonance. A multi-channel compatibility calculation can therefore be reduced to exact algebraic constraints on these coefficients.

## Scope

This is an exact identity for the stated axisymmetric toroidal homogeneous cross stress. It does not include poloidal or non-axisymmetric vector components, other radial exponents, pressure feedback, or the full nonlinear Navier–Stokes profile equation. It does not establish that all resonances can be cancelled, nor does it construct a DSS profile or prove blow-up.

## Validation

Run `python3 -B research/test_ns63_general_toroidal_resonance_functional.py`. The checker compares the direct polynomial double divergence against the two-coefficient formula for rational polynomial profiles, verifies NS-56 recovery, and checks NS-62 parity cancellation exactly.
