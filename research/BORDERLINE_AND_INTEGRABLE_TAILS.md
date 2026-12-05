# Borderline and integrable two-term cutoff tails

**Date:** 2026-12-05
**Depends on:** `CUTOFF_PROFILE_ENERGY_IDENTITY.md`, `TWO_TERM_RENORMALIZED_CUTOFF_ASYMPTOTICS.md`.
**Status:** conditional asymptotic classification; no profile existence or blow-up conclusion.

Let (h(ho)=(hochi(ho)^2)'), where (chi=1) on ([0,1]), vanishes on ([2,infty)), and is smooth. Suppose on (r\ge r_0),
[
W(r,\theta)=r^{-1}A(\theta)+r^{-1-\delta}B(\theta)+o(r^{-1-\delta}),
]
uniformly in angle, with enough remainder control to integrate the expansion. The cross term in (r^2|W|^2) is (2r^{-\delta}A\cdot B).

The radial coefficient is
[
I_\delta(R;r_0)=\int_{r_0}^{2R}r^{-\delta}h(r/R)\,dr
=R^{1-\delta}\int_{r_0/R}^{2}\rho^{-\delta}h(\rho)\,d\rho.
]

## Case 1: (0<\delta<1)

As derived in the companion note,
[
I_\delta(R;r_0)=\delta R^{1-\delta}\int_0^2\rho^{-\delta}\chi(\rho)^2\,d\rho+o(R^{1-\delta}).
]
The first renormalized correction grows sublinearly and its sign is set by the angular correlation (\int_{S^2}A\cdot B\).

## Case 2: the borderline (\delta=1)

Integration by parts gives the exact identity
[
I_1(R;r_0)=-1+\int_{r_0/R}^{2}\frac{\chi(\rho)^2}{\rho}\,d\rho
=\log(R/r_0)+C_\chi+o(1),
]
where
[
C_\chi=-1+\int_1^2\frac{\chi(\rho)^2}{\rho}\,d\rho.
]
Thus the first cross correction is logarithmic:
[
2\log R\int_{S^2}A\cdot B\,d\theta+O(1).
]
If the angular correlation vanishes, the cross-term logarithm cancels, but the quadratic $r^{-2\delta}|B|^2$ contribution must still be checked: its own threshold is $\delta=1/2$. The combined drift functional and this second threshold are derived in the companion note TWO_TERM_RENORMALIZED_CUTOFF_ASYMPTOTICS.md. The finite constant also depends on the cutoff and on the matching radius convention.

## Case 3: (\delta>1)

The integral is dominated by finite radii rather than the far-field scale. In particular,
[
I_\delta(R;r_0)\longrightarrow
\int_{r_0}^{\infty}r^{-\delta}\,dr
=\frac{r_0^{1-\delta}}{\delta-1},
]
because (h(r/R)=1) for (r\le R) and the transition annulus contributes (O(R^{1-\delta})). Hence the cross term is (O(1)), and its limiting value is not determined by the far-field coefficient alone: the interior profile and the exact onset of the asymptotic expansion matter.

## Consequence

The asymptotic regimes are distinct:
- (0<\delta<1): a growing (R^{1-\delta}) correction, with an explicit cutoff coefficient;
- (\delta=1): a logarithmic correction;
- (\delta>1): a finite-radius-dominated (O(1)) correction.

Therefore one cannot extrapolate the (0<\delta<1) formula through (\delta=1), nor infer a sign for the finite remainder when (\delta>1). A candidate blow-up profile must supply the actual decay exponent, angular cross-correlation, and uniform remainder estimates before this diagnostic can be used.

## Verification note

The accompanying exact-rational script checks the integration-by-parts identities for the borderline coefficient and the leading finite-radius asymptotic in the integrable regime. The full radial-mass expansion, including the quadratic coefficient and finite-part energy identity, is developed in TWO_TERM_RENORMALIZED_CUTOFF_ASYMPTOTICS.md. These scripts check only one-dimensional cutoff algebra, not a Navier–Stokes profile.
