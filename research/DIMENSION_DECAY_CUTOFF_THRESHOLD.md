# Dimension-dependent decay threshold for the periodic-profile enstrophy identity

**Date:** 2026-12-05
**Status:** cutoff/decay audit; conditional identity, not a profile construction or blow-up theorem.

## 1. Question

The three-dimensional polynomial-tail audit uses the pointwise profile bounds
\[
|\nabla^j W(s,y)|\lesssim (1+|y|)^{-1-j},\quad j=0,1,2,
\qquad |\nabla q|\lesssim (1+|y|)^{-3}.
\]
How much decay is actually needed for the same period-averaged enstrophy identity in spatial dimension \(d\)?

Consider
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with similarity-time periodicity up to an orthogonal map. Assume, uniformly in \(s\),
\[
|\nabla^j W(s,y)|\le C(1+|y|)^{-\alpha-j},\quad j=0,1,2,
\qquad |\nabla q(s,y)|\le C(1+|y|)^{-2\alpha-1},
\]
for \(d\ge2\) and \(\alpha>0\).

The profile equation implies \(|\partial_sW|\lesssim (1+|y|)^{-\alpha}\). Since \(\alpha>0\), radial integration and the angular derivative estimate normalize the pressure to \(q=O(|y|^{-2\alpha})\), after subtracting its direction-independent limit at infinity.

## 2. Cutoff exponents

Let \(\chi_R(y)=\chi(|y|/R)\). Its transition annulus has volume \(O(R^d)\), with \(|\nabla\chi_R|=O(R^{-1})\) and \(|y\cdot\nabla\chi_R|=O(1)\).

The annular errors in the time, dilation, and amplitude integrations by parts all have the same bound:
\[
O(R^{-1}R^{-\alpha}R^{-\alpha-1}R^d)
=O(R^{d-2\alpha-2}).
\]
The dilation-divergence error has this same exponent:
\[
O(R^0R^{-2\alpha-2}R^d)=O(R^{d-2\alpha-2}).
\]
The nonlinear and pressure cutoff errors have the stronger bound
\[
O(R^{-1}R^{-\alpha}R^{-2\alpha-2}R^d)
=O(R^{d-3\alpha-3}).
\]
Thus every boundary term vanishes if
\[
\boxed{\alpha>\frac{d-2}{2}.}
\]

This condition also gives absolute integrability of \(|\nabla W|^2\). The other bulk terms require only
\[
|\Delta W|^2:\quad \alpha>\frac{d-4}{2},
\qquad
|\nabla W|^3:\quad \alpha>\frac{d-3}{3},
\]
both weaker than the enstrophy threshold for \(d\ge2\). Therefore the enstrophy condition is the controlling one for this proof.

## 3. Resulting identity

Under the stated smoothness, periodicity, decay, pressure normalization, and integration-by-parts hypotheses, the same cutoff argument gives
\[
\int_0^S\left[
\nu\|\Delta W(s)\|_2^2
+\int_{\mathbb R^d}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy
+\frac{4-d}{4}\|\nabla W(s)\|_2^2
\right]ds=0,
\]
where repeated indices are summed.

The coefficient follows from pairing the drift and amplitude terms with \(-\Delta W\):
\[
\frac12\left(1-\frac d2\right)+\frac12=\frac{4-d}{4}.
\]
In three dimensions this is \(+1/4\), matching the existing audit.

## 4. The three-dimensional threshold and its endpoint

For \(d=3\), the sufficient pointwise decay condition becomes
\[
\alpha>\frac12.
\]
The formal profile's \(\alpha=1\) bound lies strictly inside this range. At the endpoint \(\alpha=1/2\), the enstrophy integral and the leading cutoff errors are only \(O(1)\) by these estimates; the argument does not justify discarding them. Endpoint inclusion would require additional cancellation, stronger angular structure, a Lorentz/refined integrability hypothesis, or a separately controlled boundary flux.

This is a proof threshold for this absolute-convergence/cutoff method, not a necessary condition for all possible formulations of the identity.

## 5. Limits

The identity is necessary for profiles in the stated class. It does not prove that such a profile exists, does not show that the cubic stretching term has a forbidden sign, and does not construct a singular solution from smooth finite-energy initial data. The coefficient \((4-d)/4\) changes sign at \(d=4\), but that observation alone is not a regularity or blow-up theorem.
