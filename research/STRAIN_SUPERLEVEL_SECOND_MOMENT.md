# Second-moment refinement of the strain-superlevel enstrophy bound

**Date:** 2026-12-05  
**Status:** exact conditional probability inequality; no new Navier–Stokes profile estimate is claimed.  
**Parent:** `SHARP_STRAIN_SUPERLEVEL_MASS_BOUND.md`.

## 1. Setup

Normalize the enstrophy-weighted measure so that
[
dmu(s,y)=B^{-1}|Omega(y,s)|^2,dy,ds,qquad mu(X)=1,
]
where (B=overline{int|Omega|^2}>0) and (X=lambda_{max}(S)). The profile identity gives
[
mathbb E_mu Xgekappa:=rac14+
u A/B.
]
Suppose (Xle M) almost everywhere, (0le c<kappale M), and a second-moment enclosure is available:
[
mathbb E_mu[X^2]le Q<infty.
]

## 2. Two independent lower bounds

Let (p=mu(X>c)). Since (Xle c) on the complement and (cge0),
[
mathbb E_mu X
=mathbb E[Xmathbf1_{Xle c}]+mathbb E[Xmathbf1_{X>c}]
le c+mathbb E[Xmathbf1_{X>c}].
]
Cauchy–Schwarz gives
[
mathbb E[Xmathbf1_{X>c}]
le (mathbb E[X^2])^{1/2}p^{1/2}
le sqrt{Qp}.
]
Therefore
[
oxed{pgerac{(kappa-c)^2}{Q}.}
]
Independently, the support-cap argument gives
[
oxed{pgerac{kappa-c}{M-c}.}
]
Combining,
[
oxed{
mu(X>c)ge
maxleft{rac{kappa-c}{M-c},rac{(kappa-c)^2}{Q}ight}.
}
]
The second-moment estimate improves the support-only bound precisely when
(Q<(kappa-c)(M-c)). It is not automatically stronger.

## 3. Sharpness and admissibility

The second-moment estimate is a Cauchy–Schwarz consequence and is sharp for abstract data when the positive-threshold tail variable is constant on ({X>c}), while the sub-threshold part saturates (X=c), with compatible mass and moment. The support-cap and second-moment bounds need not be simultaneously sharp for a single distribution. Any claimed improvement for actual profiles must supply a rigorous (Q) bound under the same enstrophy-weighted measure.

A finite-grid maximum or unweighted (L^2) norm is not an admissible substitute for (M) or (Q). The required quantity is
[
Q=B^{-1}overline{int |Omega|^2lambda_{max}(S)^2,dy},
]
including all spatial tails and the full similarity period.

## 4. PDE obligation

The new analytical bottleneck is now explicit: prove a finite, useful upper bound for
(overline{int|Omega|^2|S|_{m op}^2}), preferably in terms of quantities already controlled by the profile equation. The crude estimate
[
Qle B^{-1},|S|_{L^infty_{y,s}}^2
overline{int|Omega|^2}
=|S|_{L^infty_{y,s}}^2
]
is merely the old global strain cap and adds no independent information. Interpolation estimates must preserve the enstrophy weight and must not assume the critical quantity one is trying to bound.

Thus this lemma sharpens the *conditional inference* but does not itself create a new PDE estimate, profile, or blow-up result.

## 5. Reproduction

Run `python3 -B research/check_strain_superlevel_second_moment.py`. The exact-rational regression checks both bounds, the improvement regime, infeasible moments, and the fact that the second-moment estimate can be weaker.
