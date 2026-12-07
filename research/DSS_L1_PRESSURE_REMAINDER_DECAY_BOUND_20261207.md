# Quantitative subleading pressure bound after l=1 leading-tail cancellation

**Date:** 2026-12-07  
**Status:** exact conditional estimate; requires differentiated uniform remainder decay. No profile existence or blow-up result is asserted.

## 1. Hypotheses and quadratic-source expansion

Let \(W=W_0+R\), where \(W_0=r^{-1}B(s,\omega)\), with \(B\) tangent and divergence-free on \(S^2\), and assume uniformly over one similarity period
\[
|\nabla W_0|\le C_0r^{-2},\qquad
|\nabla R|\le C_1r^{-2-\delta},\qquad \delta>0.
\]
The exact leading-tail identity in the companion note gives zero degree-one projection for \(\partial_i(W_0)_j\partial_j(W_0)_i\). The remaining source is the cross term plus the quadratic remainder:
\[
S_R=\partial_i(W_0)_j\partial_jR_i
+\partial_iR_j\partial_j(W_0)_i
+\partial_iR_j\partial_jR_i.
\]
By Frobenius Cauchy–Schwarz,
\[
|S_R|\le 2|\nabla W_0||\nabla R|+|\nabla R|^2
\le 2C_0C_1r^{-4-\delta}+C_1^2r^{-4-2\delta}.
\]
Thus its degree-one spherical projection is \(O(r^{-4-\delta})\), uniformly over the period. The derivative bound is essential; pointwise \(R=o(r^{-1})\) alone does not imply this estimate.

## 2. Nonresonant pressure inversion

For \(Y_1=a\cdot\omega\),
\[
\Delta(r^\alpha Y_1)=D_1(\alpha)r^{\alpha-2}Y_1,
\qquad D_1(\alpha)=\alpha(\alpha+1)-2.
\]
At \(\alpha=-2-\delta\),
\[
D_1(-2-\delta)=\delta(\delta+3)>0.
\]
Therefore a degree-one pressure-Poisson source \(c(s)r^{-4-\delta}Y_1\) has the nonresonant particular solution
\[
q_1(s,r)=\frac{c(s)}{\delta(\delta+3)}r^{-2-\delta}Y_1
\]
for the convention \(\Delta q=c(s)r^{-4-\delta}Y_1\). Under \(\Delta p=-S\), use \(c=-S_1\). Its gradient is \(O(r^{-3-\delta})\), so it cannot regenerate an \(r^{-3}\log r\) leading pressure-gradient term.

## 3. Uniformity and limitations

The constants \(C_0,C_1\) must be uniform in similarity time; otherwise the period-averaged projection need not inherit the bound. A DSS orthogonal action preserves the sphere norms but must be accounted for when identifying a fixed degree-one vector coefficient; use the co-rotating frame. The conclusion controls only the leading pressure-Poisson resonance. Harmonic pressure additions and the complete momentum-trace identity remain separate global issues.

## 4. Exact-rational regression

The checker verifies the source-decay exponents and the exact indicial denominator for rational \(\delta>0\), including its vanishing first-order behavior as \(\delta\downarrow0\). This is an algebraic regression, not a numerical profile test.
