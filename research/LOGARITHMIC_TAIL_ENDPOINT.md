# Logarithmic homogeneous-tail endpoint in the localized similarity-energy identity

**Date:** 2026-12-05
**Status:** exact conditional endpoint asymptotics
**Scope:** the borderline exponent \(\alpha=d/2\); not a standalone regularity theorem.

## Setup

Use the radial cutoff \(\chi_R(r)=\chi(r/R)\), where \(\chi=1\) for \(0\leq r\leq1\), \(\chi=0\) for \(r\geq2\), and \(\chi\) is smooth between. Define
[
E_R=\int_{\mathbb R^d}\chi_R^2|W|^2\,dy,\qquad
D_R=\int_{\mathbb R^d}|W|^2y\cdot\nabla(\chi_R^2)\,dy.
]
Assume the uniform angular asymptotic
[
W(r\theta)=r^{-d/2}A(\theta)+o(r^{-d/2})
]
with enough domination to pass to the radial asymptotics.

## Endpoint calculation

The radial energy density is
\[
r^{d-1}|W|^2\sim r^{d-1}r^{-d}|A(\theta)|^2
=r^{-1}|A(\theta)|^2.
\]
Consequently,
[
E_R=\log R\int_{S^{d-1}}|A|^2\,d\theta+o(\log R).
]

The dilation cutoff derivative is supported only in the annulus \(R\leq r\leq2R\). Its radial coefficient is
[
\int_1^2(\chi^2)'(\rho)\,d\rho
=\chi(2)^2-\chi(1)^2=-1.
]
Thus
[
D_R=-\int_{S^{d-1}}|A|^2\,d\theta+o(1),
qquad D_R=o(\log R).
]

For the d-dimensional similarity-profile energy identity, the localized similarity-transport and amplitude contribution is
[
\frac{(2-d)E_R-D_R}{4}.
]
Dividing by \(\log R\), its exact leading coefficient is therefore
[
\boxed{\frac{2-d}{4}\int_{S^{d-1}}|A|^2\,d\theta.}
]

In dimension three this is
[
-\frac14\log R\int_{S^2}|A|^2\,d\theta+o(\log R).
]
Unlike the subcritical power-tail case \(\alpha=1\), the logarithmic endpoint does not exhibit leading energy/dilation cancellation in three dimensions.

## Interpretation and limitations

- For \(d=3\), a nonzero angular tail produces a negative logarithmic drift contribution. If all remaining terms in the localized period-averaged identity are uniformly \(o(\log R)\), the identity forces \(A=0\). Establishing those remainder bounds is a separate proof obligation.
- For \(d=2\), the logarithmic coefficient of the combined drift vanishes; the finite-order terms must be examined.
- A global \(r^{-d/2}\) tail gives logarithmically infinite profile kinetic energy. It therefore cannot be silently treated as an \(L^2_y\) profile. Whether a truncated or matched intermediate asymptotic can occur is a different question.
- The result does not estimate pressure, nonlinear, viscous, or time-dependent remainder terms. It is not by itself a contradiction, profile construction, or blow-up result.

## Reproduction

Run `python3 research/check_logarithmic_tail_endpoint.py`. Exact rational arithmetic checks the annular dilation coefficient and the dimension-dependent logarithmic drift coefficient.
