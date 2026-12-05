# Homogeneous power-tail coefficients in the localized similarity-energy identity

**Date:** 2026-12-05
**Status:** exact conditional asymptotic identity
**Scope:** dimension (d), velocity tail (W(r\theta)=r^{-\alpha}A(\theta)+o(r^{-\alpha})); not a profile construction.

## Setup

Let
[
E_R=int_{\mathbb R^d}\chi_R(r)^2|W(y)|^2\,dy,\qquad
D_R=int_{\mathbb R^d}|W(y)|^2\,y\cdot\nabla(\chi_R^2)\,dy,
]
where \(\chi_R(r)=\chi(r/R)\), with \(\chi\) smooth, one near the origin, and compactly supported.

Assume, uniformly in angle (and similarity time when present),
[
W(r\theta)=r^{-\alpha}A(\theta)+o(r^{-\alpha}),
]
with sufficient domination to justify the radial asymptotics and integration by parts. Put \(\gamma=d-2\alpha\). For \(\gamma>0\), the truncated energy has divergent leading scale \(R^\gamma\).

## Exact coefficient relation

Writing
[
C_\alpha=\int_0^\infty \rho^{d-1-2\alpha}\chi(\rho)^2\,d\rho,
]
the leading terms are
[
E_R=R^\gamma C_\alpha\int_{S^{d-1}}|A|^2\,d\theta+o(R^\gamma).
]
The dilation flux has radial coefficient
[
\int_0^\infty \rho^{\gamma}(\chi^2)'(\rho)\,d\rho
=-\gamma C_\alpha,
]
and therefore
[
D_R=-\gamma E_R+o(R^\gamma).
]

For the three-dimensional Navier–Stokes similarity profile equation, the localized similarity-transport and amplitude terms contribute \(-\tfrac14(E_R+D_R)\). In general dimension (d), the combined coefficient is
[
\frac{(2-d)E_R-D_R}{4}
=\frac{2-d+\gamma}{4}E_R
=\frac{1-\alpha}{2}E_R.
]

Thus the leading drift cancellation occurs exactly at the velocity-tail exponent \(\alpha=1\), independently of dimension, provided \(d-2\alpha>0\). In dimension three this is the critical \(r^{-1}\) tail. The cancellation is not an arbitrary feature of one cutoff polynomial: it follows from radial integration by parts for every admissible smooth compactly supported radial cutoff.

## Endpoint and scope cautions

- At \(d-2\alpha=0\), the radial energy is logarithmic; the power-law formula above does not apply and requires a separate endpoint expansion.
- For \(d-2\alpha<0\), the far-field kinetic energy is integrable, so there is no divergent \(R^{d-2\alpha}\) term to cancel.
- The angular amplitude may vanish or have additional structure; the formula is conditional on the stated asymptotic and domination hypotheses.
- This calculation does not control pressure, convection, diffusion, or the next-order tail. It is not a profile existence theorem or a blow-up result.

## Reproduction

Run `python3 research/check_homogeneous_tail_dilation_coefficients.py`. Exact rational arithmetic checks representative dimensions and exponents, including the critical three-dimensional cancellation and the logarithmic endpoint exclusion.
