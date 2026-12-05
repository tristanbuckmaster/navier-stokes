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

## 6. Shifted-tail refinement using the threshold itself

The unshifted Cauchy–Schwarz estimate discards the fact that (X>c) on the event whose probability is being bounded. Retain that information. Put (p=\mu(X>c)), (Y=X-c>0) on this event, and (delta=\kappa-c>0). Since (X\ge0),
[
\mathbb E X\le c+\mathbb E[Y\mathbf1_{X>c}],
qquad
\mathbb E[Y\mathbf1_{X>c}]\ge\delta.
]
Moreover,
[
Q\ge\mathbb E[X^2\mathbf1_{X>c}]
=c^2p+2c\mathbb E[Y\mathbf1_{X>c}]
 +\mathbb E[Y^2\mathbf1_{X>c}]
\ge c^2p+2c\delta+\frac{\delta^2}{p},
]
where the last step is Cauchy–Schwarz on the event (X>c). Thus every admissible (p) must satisfy
[
c^2p^2+(2c\delta-Q)p+\delta^2\le0.
]
For (c>0), define (A=Q-2c\delta) and (Delta=A^2-4c^2\delta^2). Whenever the moment hypotheses are feasible, the lower root gives
[
p\ge\frac{A-\sqrt{\Delta}}{2c^2}
=\frac{2\delta^2}{A+\sqrt{\Delta}}.
]
For (c=0), this reduces to the previous bound (p\ge\delta^2/Q). The refined combined estimate is the maximum of this shifted-moment bound and the support-cap bound (\delta/(M-c)).

For the exact example (\kappa=3/4,c=1/4,Q=1), the old second-moment bound is (1/4), while the shifted quadratic is positive at (p=1/3) and negative at (p=3/8); hence its lower root lies strictly between those values. This is a genuine improvement of the abstract moment inference, not a PDE estimate: a useful Navier–Stokes conclusion still requires a valid upper bound on the same enstrophy-weighted (Q), including spatial tails and the full similarity period.

Reproduce with `python3 -B research/check_strain_superlevel_second_moment.py`. The regression uses exact rational signs to bracket the algebraic lower root; it does not rely on floating-point root evaluation.
