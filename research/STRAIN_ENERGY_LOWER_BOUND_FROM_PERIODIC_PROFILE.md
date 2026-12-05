# Strain-energy lower bound forced by periodic-profile vorticity balance

**Date:** 2026-12-05  
**Status:** conditional necessary estimate; not an existence or blow-up theorem.  
**Target:** smooth, spatially decaying, similarity-time-periodic profiles for unforced 3D Navier–Stokes on R^3.

## 1. Start from the exact vorticity balance

Let Ω = curl W and let S = (∇W + ∇Wᵀ)/2 be the symmetric strain tensor. The periodic-profile identity established in VORTICITY_PROFILE_ENSTROPHY_BALANCE.md is
[
\operatorname{avg}_s\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy
=\nu\,\overline{A}+\tfrac14\overline{B},
]
where A(s) = ||∇Ω(s)||₂², B(s) = ||Ω(s)||₂², and an overline denotes average over one similarity period. The antisymmetric part of ∇W contributes zero to ΩᵢΩⱼ∂ⱼWᵢ.

Assume the profile is nontrivial, so Ā,B̄ are positive.

## 2. Bound stretching by the strain L2 norm

At each similarity time, Hölder and the 3D Gagliardo–Nirenberg inequality give
[
\int \Omega\cdot S\Omega
\le \|S\|_2\,\|\Omega\|_4^2
\le C_{GN}^2\|S\|_2\,B^{1/4}A^{3/4},
]
where C_GN is the constant in
[
\|f\|_4\le C_{GN}\|f\|_2^{1/4}\|\nabla f\|_2^{3/4}.
]
Suppose additionally that sup_s ||S(s)||₂ ≤ M. Averaging and applying Hölder in similarity time yields
[
\nu\overline A+\tfrac14\overline B
\le C_{GN}^2 M\,\overline B^{1/4}\overline A^{3/4}.
]
Consequently,
[
M\ge
\frac{\nu\overline A+\overline B/4}
{C_{GN}^2\overline B^{1/4}\overline A^{3/4}}.
]

Set r = Ā/B̄ > 0. The scale-free form is
[
M\ge C_{GN}^{-2}\frac{\nu r+1/4}{r^{3/4}}.
]
The right side has its global minimum at r = 3/(4ν), where
[
M\ge C_{GN}^{-2}(4\nu/3)^{3/4}.
]

This is a necessary lower bound on the uniform-in-s strain L2 norm of any nontrivial profile in the stated class. A candidate family with a certified upper bound below this threshold cannot satisfy the periodic vorticity balance.

## 3. What this does and does not say

- It converts the signed mean-stretching requirement into a quantitative lower bound on a natural strain norm.
- It uses the full 3D interpolation exponent and the time-periodic identity; omitting the similarity-drift contribution would give the wrong constant and threshold.
- It is conditional on spatial decay, periodicity, nontriviality, and a uniform bound on ||S(s)||₂.
- It is not a universal obstruction: a singularity profile may fail the uniform strain hypothesis or lie outside this profile class.
- The value of C_GN must be fixed with the exact norm convention before numerical use. The exact-rational script checks the optimization algebra, not the analytic value of the sharp Sobolev constant.

## 4. Reproducibility

Run: python3 research/check_strain_energy_lower_bound.py

The script verifies with rational arithmetic that (νr+1/4)r^(-3/4) is minimized at r=3/(4ν), and that the minimum equals (4ν/3)^(3/4). It does not estimate C_GN or evaluate any candidate profile.
