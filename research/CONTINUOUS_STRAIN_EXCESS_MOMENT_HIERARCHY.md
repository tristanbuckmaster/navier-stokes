# Continuous strain-excess moment hierarchy (p in [2,4])

**Date:** 2026-12-05  
**Status:** conditional necessary inequalities for smooth similarity-periodic profiles; no profile construction and no blow-up theorem.

## 1. Starting identity and threshold family

Assume the hypotheses and notation of \`SOBOLEV_STRAIN_MOMENT_CLOSURE.md\`, including
\[
\overline{\int \Omega\cdot S\Omega}=\nu A+\tfrac14B,\qquad A,B>0.
\]
For \(s\geq0\), the Rayleigh bound gives
\[
\overline{\int(\lambda-\tfrac14-s)_+|\Omega|^2}\geq \nu A-sB.
\]
For any real \(p\geq2\), multiply by \(s^{p-2}\) and integrate over \(0\leq s\leq\delta\). For \(y\geq0\),
\[
\int_0^\delta s^{p-2}(y-s)_+\,ds
\leq\int_0^y s^{p-2}(y-s)\,ds
=\frac{y^p}{p(p-1)}.
\]
Tonelli therefore yields
\[
\frac1{p(p-1)}\overline{\int(\lambda-\tfrac14)_+^p|\Omega|^2}
\geq \frac{\nu A}{p-1}\delta^{p-1}-\frac{B}{p}\delta^p.
\]
The right side is maximized at \(\delta=\nu A/B\). Hence
\[
\boxed{\overline{\int(\lambda-\tfrac14)_+^p|\Omega|^2}
\geq \frac{(\nu A)^p}{B^{p-1}},\qquad p\geq2.}\tag{1}
\]

## 2. Sharp algebraic pointwise factor from strain/vorticity splitting

Write \(s=|S|_F^2\), \(k=|K|_F^2=|\Omega|^2/2\), and \(G^2=|\nabla W|_F^2=s+k\). Trace-freeness gives \(\lambda_+^2\leq(2/3)s\). Thus
\[
(\lambda)_+^p|\Omega|^2
\leq 2(2/3)^{p/2}s^{p/2}k.
\]
For fixed \(G\), maximize \(s^{p/2}k\) over \(s,k\geq0\), \(s+k=G^2\). Setting \(x=s/G^2\), the maximum of \(x^{p/2}(1-x)\) occurs at \(x=p/(p+2)\), with value
\[
\left(\frac p{p+2}\right)^{p/2}\frac2{p+2}.
\]
Therefore
\[
\boxed{
(\lambda-\tfrac14)_+^p|\Omega|^2
\leq C_p|\nabla W|_F^{p+2},\quad
C_p=\frac4{p+2}\left(\frac{2p}{3(p+2)}\right)^{p/2}.
}\tag{2}
\]
This recovers the sharper quadratic coefficient \(C_2=1/3\), rather than the coarser curl-only bound.

## 3. Sobolev closure for 2 <= p <= 4

Let \(X(s)=\|\nabla W(s)\|_2\), \(Y(s)=\|\Delta W(s)\|_2\), and let \(X_*,Y_*\) be their time suprema. For \(2\leq p\leq4\), set
\[
\theta=\frac{3p}{2(p+2)}\in[3/4,1].
\]
Interpolation between \(L^2\) and \(L^6\) gives
\[
\|\nabla W\|_{p+2}^{p+2}
\leq X^{(4-p)/2}\|\nabla W\|_6^{3p/2}.
\]
Using the sharp scalar Sobolev constant
\[
C_S=\frac{2^{2/3}}{\sqrt3\pi^{2/3}},\qquad
\|\nabla W\|_6\leq C_S\|\Delta W\|_2,
\]
via Kato's inequality and Plancherel for divergence-free decaying fields, (1) and (2) imply
\[
\boxed{
\frac{(\nu A)^p}{B^{p-1}}
\leq C_p C_S^{3p/2}
X_*^{(4-p)/2}Y_*^{3p/2},\quad 2\leq p\leq4.
}\tag{3}
\]
At \(p=4\), the low-order factor disappears:
\[
\boxed{
\frac{\nu^4A^4}{B^3}
\leq \frac{32}{243} C_S^6Y_*^6.
}\tag{4}
\]

The p=4 endpoint is the strongest endpoint in this family with respect to eliminating \(X_*\), but it does not automatically give a stronger obstruction: the left side and profile assumptions must be compared on the same normalization.

## 4. Interpretation and limitations

- These are necessary inequalities conditional on the smoothness, decay, periodicity, and averaged enstrophy identity assumed above.
- The threshold integration is valid even when \(\nu A-sB\) becomes negative; the pointwise inequality remains true and is integrated as written.
- The Sobolev inequality is applied to the scalar magnitude \(|\nabla W|\), using Kato's inequality. The endpoint p=4 uses only the \(L^6\) Sobolev bound.
- The exact-rational checker verifies algebraic optimization and interpolation exponents for p=2,3,4. It does not verify the PDE identity, profile hypotheses, sharp Sobolev theorem, or existence of a profile.
- No conclusion about finite-time blow-up follows without constructing an admissible profile and proving the nonlinear perturbation and initial-data matching steps.

## 5. Reproducibility

Run:
\`python3 -B research/check_continuous_strain_moment_hierarchy.py\`
