# Logarithmic endpoint decay for the periodic-profile enstrophy identity

**Date:** 2026-12-05
**Status:** endpoint refinement of a conditional cutoff identity; not a profile construction or blow-up theorem.

## 1. Critical power tail

The dimension-dependent cutoff audit gives the sufficient strict power-decay condition
\[
\alpha>\frac{d-2}{2}.
\]
At the endpoint \(\alpha=(d-2)/2\), the enstrophy tail is logarithmically divergent under a pure power bound. In three dimensions this is the borderline velocity decay \(|W|\lesssim r^{-1/2}\).

For \(d\ge3\), consider the logarithmically improved bounds, uniformly in similarity time,
\[
|\nabla^jW(s,y)|\le C r^{-(d-2)/2-j}(\log(2+r))^{-\beta},
\quad j=0,1,2,
\]
and
\[
|\nabla q(s,y)|\le C r^{-(d-1)}(\log(2+r))^{-2\beta},
\qquad r=|y|\ge2,
\]
with \(\beta>0\). Assume smoothness, divergence-free velocity, and similarity-time periodicity up to an orthogonal transformation. The profile equation then gives the corresponding bound for \(\partial_sW\), with the same leading velocity decay.

## 2. Exact logarithmic threshold

At the critical power, the radial enstrophy tail is bounded by
\[
\int_2^\infty r^{d-1}
r^{-2((d-2)/2+1)}
(\log r)^{-2\beta}\,dr
=
\int_2^\infty \frac{dr}{r(\log r)^{2\beta}}.
\]
This integral converges if and only if
\[
\boxed{\beta>\frac12.}
\]

The time, dilation, and amplitude cutoff errors have the endpoint order
\[
O((\log R)^{-2\beta}),
\]
which tends to zero for every \(\beta>0\). The nonlinear and pressure cutoff errors retain a strictly decaying power factor \(O(R^{-d/2}(\log R)^{-3\beta})\). The viscous and cubic bulk terms are also integrable when \(\beta>1/2\).

Consequently, \(\beta>1/2\) is sufficient to pass the radial cutoff argument to the limit at the critical power. The same period-averaged identity follows:
\[
\int_0^S\left[
\nu\|\Delta W(s)\|_2^2
+\int_{\mathbb R^d}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy
+\frac{4-d}{4}\|\nabla W(s)\|_2^2
\right]ds=0.
\]

## 3. Three-dimensional interpretation

For \(d=3\), the endpoint class is
\[
|W|\lesssim r^{-1/2}(\log r)^{-\beta},
\qquad
|\nabla^jW|\lesssim r^{-1/2-j}(\log r)^{-\beta}.
\]
The cutoff identity is justified by these absolute-integrability estimates when \(\beta>1/2\). At \(\beta=1/2\), the enstrophy tail diverges like \(\log\log R\); for \(0<\beta\le1/2\), the boundary errors alone decay but the bulk enstrophy is not controlled by this hypothesis. At \(\beta\le0\), even the leading cutoff errors need not vanish.

Thus the strict logarithmic threshold is dictated by bulk enstrophy integrability, not by the leading boundary term.

## 4. Research significance and limits

This refines the power-law endpoint without asserting that a candidate profile exists. It identifies a borderline asymptotic class in which the period-averaged enstrophy identity remains available, and separates two distinct requirements: vanishing cutoff flux (\(\beta>0\)) and finite enstrophy (\(\beta>1/2\)).

The result does not establish the profile-to-solution implication, a finite-energy initial datum, or finite-time blow-up. It is a conditional analytical tool for screening candidate profiles and validating numerical tails.
