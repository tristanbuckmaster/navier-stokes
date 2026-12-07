# Scope of the axisymmetric toroidal resonance obstruction: shared versus radial-dependent angular profiles

Date: 2026-12-07. Evidence: R1 exact compatibility classification; R2 exact-rational regression.

## The distinction

The NS-61 Parseval obstruction starts from one fixed angular profile `F(c)=sum f_m P_m(c)` and requires

`h_L[F]=0` for every `L>=2`,

where the NS-56/NS-63 functional is

`h_L[F]=2L(L-1)/(2L-1) * (f_L - ((2L+1)/(2L-3)) f_(L-2))`.

This is a shared-profile ansatz: the same coefficient sequence `{f_m}` is tested against every radial resonance index `L`. The resulting recurrence links `f_L` to `f_(L-2)` for all `L`, and its linearly growing even/odd solutions violate Legendre `L2` Parseval unless `F=0`.

That conclusion does not automatically apply to a general radial expansion in which each radial shell has its own angular profile `F_L(c)`.

## Theorem — shell-by-shell compatibility has a large nontrivial kernel

For a fixed resonance index `L>=2`, write

`F_L(c)=sum_m f_m^(L) P_m(c)`.

The compatibility condition is only

`f_L^(L) = ((2L+1)/(2L-3)) f_(L-2)^(L)`.

All other Legendre coefficients are free. In particular, the nonzero smooth polynomial

`F_L(c)=P_(L+1)(c)`

satisfies the condition, as does

`F_L(c)=P_(L-2)(c) + ((2L+1)/(2L-3))P_L(c)`.

Thus each independent radial shell has an infinite-dimensional compatibility kernel. No Parseval contradiction follows when the angular profile is allowed to vary with `L`.

## Consequence for interpretation of NS-61

NS-61 is a valid no-go result for the shared-angular-profile ansatz, or for any model that independently imposes the same `F` across all radial resonance indices. It is not a no-go theorem for a general multi-scale toroidal expansion with profiles `F_L` that vary from shell to shell.

The general multi-shell problem must use the NS-63 product functional and impose the total compatibility equations after summing every pair of radial modes with the same radial exponent. Mixed-parity and cross-channel terms can enter those sums. The resulting coupled system, not the single-profile recurrence, is the correct target for a general hierarchy.

## Validation

Run `python3 -B research/test_ns64_radial_profile_resonance_scope.py`. The exact-rational checker verifies both explicit nonzero polynomial witnesses for every tested `L`, confirms the two-coefficient compatibility equation, and separately verifies the shared-profile recurrence's divergent Parseval partial sums.

No general-profile obstruction, DSS construction, or blow-up theorem is claimed.
