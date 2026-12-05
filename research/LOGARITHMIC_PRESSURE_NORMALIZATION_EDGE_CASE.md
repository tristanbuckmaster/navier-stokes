# Pressure normalization at the two-dimensional logarithmic endpoint

**Date:** 2026-12-05  
**Status:** technical correction to the dimension-uniform logarithmic cutoff discussion; no effect on its three-dimensional specialization.

## 1. Issue

At the critical power \(\alpha=(d-2)/2\), the proposed pressure-gradient bound is
\[
|\nabla q(y)|\lesssim |y|^{-2\alpha-1}(\log|y|)^{-2\beta}.
\]
For \(d>2\), hence \(\alpha>0\), radial integration from infinity gives
\[
q(y)-q_\infty=O(|y|^{-2\alpha}(\log|y|)^{-2\beta}),
\]
after showing the angular limit is constant.

For \(d=2\), however, \(\alpha=0\), and the radial integral is logarithmic:
\[
\int_r^\infty \frac{ds}{s(\log s)^{2\beta}}
=\frac{(\log r)^{1-2\beta}}{2\beta-1},
\qquad \beta>\tfrac12.
\]
Thus the stated gradient bound yields only
\[
q(y)-q_\infty
=O((\log|y|)^{1-2\beta}),
\]
not \(O((\log|y|)^{-2\beta})\). The angular limit is still constant because
\[
|\nabla_{\mathbb S^{d-1}}q(r,\theta)|
\le r|\nabla q(r,\theta)|
=O((\log r)^{-2\beta})\to0.
\]

## 2. Pressure cutoff remains harmless

In \(d=2\), the pressure cutoff term on an annulus of radius \(R\) is bounded by
\[
R^2\,\|q\|_{L^\infty(annulus)}
\,R^{-1}\,R^{-2}(\log R)^{-\beta}
=O(R^{-1}(\log R)^{1-3\beta}),
\]
which tends to zero for every \(\beta>1/2\).

Therefore the logarithmic endpoint cutoff argument can still work in dimension two, but its pressure remainder has a different logarithmic factor from the dimension-uniform expression. The pressure estimate should be stated piecewise or the direct pressure decay should be added as a separate hypothesis.

## 3. Three-dimensional relevance

For \(d=3\), \(\alpha=1/2>0\), so the radial pressure estimate retains the claimed form
\[
q=O(r^{-1}(\log r)^{-2\beta}),
\]
and the pressure cutoff error is
\[
O(R^{-3/2}(\log R)^{-3\beta}).
\]
The three-dimensional conclusion \(\beta>1/2\) is unaffected.

This is a correction to the general-dimensional pressure-gauge bookkeeping, not a refutation of the three-dimensional cutoff argument and not a blow-up result.
