# Critical-tail remainder rate: leading cancellation is not a bounded-remainder theorem

**Date:** 2026-12-05  
**Status:** rigorous asymptotic counterexample to an inference; conditional diagnostic, not a blow-up construction.  
**Branch:** `research/critical-tail-remainder-rate-20261205`

## Question

The existing localized profile-energy audit shows cancellation of the two order-\(R\) terms when a velocity tail has leading form
[
W(r,	heta)=r^{-1}A(	heta)+o(r^{-1}).
]
Does this asymptotic statement alone imply that the residual localized energy after cancellation is bounded as the cutoff radius tends to infinity?

**No.** The little-o remainder can contribute an unbounded sublinear term. A quantitative decay rate, a signed cancellation, or a separate integrability estimate is required.

## Explicit divergence-free example

Fix a nonzero constant vector (ainmathbb R^3), and for (r>e) define
[
W(y)=g(r),a	imesrac{y}{r},qquad
g(r)=rac1rleft(1+rac1{log r}ight).
]
The field is tangential and has zero surface divergence, so (
ablacdot W=0) away from the origin. It can be smoothly modified inside a fixed ball without changing its tail.

It satisfies
[
W=r^{-1}A(	heta)+o(r^{-1}),qquad

abla W=O(r^{-2}),
]
with (A(	heta)=a	imes	heta). Yet its radial energy density has the asymptotic factor
[
r^2g(r)^2
=1+rac2{log r}+rac1{(log r)^2}.
]
Consequently,
[
int_{e<|y|<R}|W|^2,dy
=C_aleft(R+rac{2R}{log R}
+O!left(rac{R}{(log R)^2}ight)ight),
]
for a constant (C_a>0) (the displayed remainder may be sharpened by the logarithmic-integral expansion). The excess over the leading (C_aR) term is unbounded, despite being (o(R)).

Thus cancellation of the leading linear term does not control the remaining term.

## Rate condition that repairs this specific gap

If the remainder obeys a uniform bound
[
W-r^{-1}A=O(r^{-1-epsilon})
quad	ext{for some }epsilon>0,
]
then the cross-term in the shell energy is bounded by a constant multiple of
[
int_1^R r^2(r^{-1})(r^{-1-epsilon}),dr
=int_1^R r^{-epsilon},dr.
]
This is (O(R^{1-epsilon})) for (0<epsilon<1), (O(log R)) for (epsilon=1), and (O(1)) for (epsilon>1). In particular, a positive power rate gives sublinear error, but does **not** automatically give a bounded error unless the rate is at least (epsilon>1), or an additional angular/signed cancellation is proved.

For the logarithmic example, the cross-term is of order (R/log R), so no positive power rate is available.

## Consequence for the Navier–Stokes profile audit

1. Keep the leading order-(R) cancellation as a valid coefficient identity under its stated uniform critical-tail assumptions.
2. Do not infer convergence, boundedness, or a finite whole-space energy identity from that cancellation alone.
3. Track the remainder in the localized energy, dilation flux, pressure flux, convection and diffusion separately.
4. The profile theorem must supply a rate or a cancellation/integrability mechanism strong enough to control the remainder. If it supplies only little-o, the residual may still diverge.
5. This is a gap diagnosis, not evidence for or against existence of the candidate blow-up profile.

## Verification

`check_critical_tail_remainder_rate.py` numerically evaluates the radial energy excess for increasing radii and checks that the ratio to (R) tends to zero while the excess itself grows. The analytic calculation above is the proof; the script is a regression illustration only.
