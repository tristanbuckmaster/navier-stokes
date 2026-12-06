# Exact logarithmic coefficient for a nonzero inverse-radius DSS tail

**Date:** 2026-12-06  
**Status:** conditional asymptotic lemma; no certificate verification, profile existence, or blow-up theorem is claimed.  
**Purpose:** sharpen the endpoint obstruction by identifying the exact coefficient of the strong-L3 logarithmic divergence.

## Theorem

Let \(W:\mathbb R^3\setminus B_{R_0}\to\mathbb R^3\) satisfy, uniformly in \(\theta\in\mathbb S^2\),
\[
W(r\theta)=r^{-1}A(\theta)+E(r,\theta),\qquad
|E(r,\theta)|\le C r^{-1-\delta}
\]
for some \(\delta>0\), with \(A\in L^3(\mathbb S^2;\mathbb R^3)\cap L^\infty\). Then
\[
\boxed{\lim_{R\to\infty}
\frac{1}{\log R}\int_{R_0<|y|<R}|W(y)|^3\,dy
=\int_{\mathbb S^2}|A(\theta)|^3\,d\theta.}
\tag{1}
\]
In particular, if \(A\ne0\) in \(L^3(\mathbb S^2)\), then \(W\notin L^3(\mathbb R^3)\).

## Proof

For vectors \(a,b\in\mathbb R^3\), the mean-value theorem applied to \(F(z)=|z|^3\) gives
\[
\big||a+b|^3-|a|^3\big|
\le 3(|a|+|b|)^2|b|
\le C_*(|a|^2|b|+|a||b|^2+|b|^3).
\]
Set \(a=r^{-1}A(\theta)\), \(b=E(r,\theta)\). Boundedness of \(A\) and the remainder estimate imply
\[
\big||W(r\theta)|^3-r^{-3}|A(\theta)|^3\big|
\le C_1 r^{-3-\delta}
\]
for \(r\ge\max(R_0,1)\), after increasing \(C_1\) to absorb the faster \(r^{-3-2\delta}\) and \(r^{-3-3\delta}\) terms. Polar coordinates therefore give
\[
\begin{aligned}
\int_{R_1<|y|<R}|W|^3dy
&=\int_{\mathbb S^2}|A(\theta)|^3d\theta
  \int_{R_1}^R\frac{dr}{r}+O\!\left(\int_{R_1}^Rr^{-1-\delta}dr\right)\\
&=\left(\int_{\mathbb S^2}|A|^3d\theta\right)\log(R/R_1)+O(1).
\end{aligned}
\]
The bounded inner annulus \(R_0<|y|<R_1\) contributes only a constant. Dividing by \(\log R\) proves (1).

## Consequences and distinctions

1. **Exact strong-L3 obstruction.** A nonzero leading angular coefficient forces logarithmic divergence, with coefficient exactly \(\|A\|_{L^3(\mathbb S^2)}^3\). This is stronger than merely finding a positive-measure cone on which a lower bound holds.
2. **No cancellation by a faster remainder.** Every error term is radially integrable after multiplication by the polar Jacobian. The coefficient cannot be changed by an \(O(r^{-1-\delta})\) remainder.
3. **Weak-L3 remains compatible.** The same upper bound gives \(|W(y)|\lesssim |y|^{-1}\), hence a weak-L3 bound. Strong-L3 divergence does not imply weak-L3 divergence.
4. **Endpoint criterion.** This supplies the profile-side non-L3 hypothesis in LOCAL_L3_ENDPOINT_DIVERGENCE_FROM_DSS_TAIL.md, provided the certificate actually establishes a nonzero \(A\) and the uniform remainder estimate. The separate weak-continuity and physical-time transfer hypotheses in that endpoint lemma remain necessary.
5. **No automatic contradiction.** The Escauriaza–Seregin–Šverák criterion concerns strong \(L^\infty_tL^3_x\), not merely weak-L3. A logarithmically divergent profile norm is compatible with failure of that regularity criterion; it neither proves nor disproves the proposed construction.

## Certificate audit interface

For a candidate profile, the proof-critical data are:

- an explicit angular coefficient \(A(\theta)\);
- a certified strictly positive lower bound for \(\int_{\mathbb S^2}|A|^3\);
- a uniform pointwise or suitable certified \(L^3_\theta\) remainder bound with exponent \(\delta>0\);
- uniformity over the similarity-time phase used in the physical-time transfer.

A numerical plot or sampled angular grid is not a certificate of the positive integral. A valid interval enclosure or an analytic lower bound is required.

**Conclusion:** the leading inverse-radius tail has a sharp, explicit logarithmic strong-L3 coefficient. The result is conditional on a nonzero certified angular tail and a genuinely faster uniform remainder.
