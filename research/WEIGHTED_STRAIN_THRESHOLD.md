# Necessary weighted strain threshold for periodic self-similar profiles

**Date:** 2026-12-05  
**Status:** exact conditional consequence of the periodic enstrophy identity; not a profile existence or blow-up theorem.

## 1. Setup

Let $W(s,y)$ be a smooth, divergence-free, spatially decaying solution of the three-dimensional unforced self-similar profile equation
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0.
\]
Assume $W$ is periodic in $s$ with period $S>0$ and all integrations by parts below are justified. Define
\[
G(s)=\|\nabla W(s)\|_2^2,\quad
D(s)=\|\Delta W(s)\|_2^2,\quad
\sigma(s)=\|\nabla W(s)\|_\infty.
\]
The previously derived enstrophy identity is
\[
\tfrac12G'(s)+\nu D(s)+N(s)+\tfrac14G(s)=0,
\]
where
\[
N(s)=\int_{\mathbb R^3}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy.
\]
Period averaging removes $G'$ and gives
\[
-\langle N\rangle=\nu\langle D\rangle+\tfrac14\langle G\rangle.
\]

## 2. Pointwise cubic bound

For a matrix $A=\nabla W(y)$, write the cubic contraction as
\[
C(A)=\sum_{i,j,k} A_{jk}A_{ik}A_{ji}
=\langle AA^{\mathsf T},A\rangle_F.
\]
The equality follows by summing first over $k$:
$\sum_k A_{jk}A_{ik}=(AA^{\mathsf T})_{ji}$.
The general Frobenius estimate is $|C(A)|\leq\|A\|_F^3$. Incompressibility gives a sharper three-dimensional estimate. Decompose $A=S+\Omega$, where $S=(A+A^{\mathsf T})/2$ is symmetric and trace-free, and $\Omega=(A-A^{\mathsf T})/2$ is skew-symmetric. Cyclicity of trace gives
\[
C(A)=\operatorname{tr}(AA^{\mathsf T}A)
=\operatorname{tr}(S^3)-\operatorname{tr}(S\Omega^2).
\]
In three dimensions write $\Omega^2=\xi\xi^{\mathsf T}-|\xi|^2I$. Since $\operatorname{tr}S=0$, this gives $-\operatorname{tr}(S\Omega^2)=-\xi^{\mathsf T}S\xi$. For trace-free symmetric $S$ with eigenvalues $\lambda_1+\lambda_2+\lambda_3=0$, constrained optimization of $\sum_i\lambda_i^3=3\lambda_1\lambda_2\lambda_3$ at fixed $\sum_i\lambda_i^2$ gives
\[
|\operatorname{tr}(S^3)|\leq\frac{\|S\|_F^3}{\sqrt6}.
\]
Also, for any eigenvalue $\lambda_i$, the other two sum to $-\lambda_i$, so their squared sum is at least $\lambda_i^2/2$. Thus
\[
\|S\|_{op}\leq\sqrt{\frac23}\|S\|_F.
\]
Put $a=\|S\|_F$ and $b=|\xi|^2$. Then
\[
|C(A)|\leq\frac{a^3}{\sqrt6}+\sqrt{\frac23}ab
=\frac{a(a^2+2b)}{\sqrt6}
\leq\frac{(a^2+2b)^{3/2}}{\sqrt6}
=\frac{\|A\|_F^3}{\sqrt6},
\]
where $\|A\|_F^2=\|S\|_F^2+\|\Omega\|_F^2=a^2+2b$. Equality is attained at $A=\operatorname{diag}(2,-1,-1)$, so the constant is sharp for trace-free real $3\times3$ matrices.

Consequently,
\[
|N(s)|\leq\frac1{\sqrt6}\int |\nabla W|^3dy
\leq\frac1{\sqrt6}\|\nabla W(s)\|_\infty
       \int|\nabla W|^2dy
=\frac{\sigma(s)G(s)}{\sqrt6}.
\]
Combining this with the averaged identity yields the strengthened necessary inequality
\[
\boxed{
\langle\sigma G\rangle
\geq\sqrt6\left(\nu\langle D\rangle+\tfrac14\langle G\rangle\right).
}
\]
If $\langle G\rangle>0$, division gives
\[
\boxed{
\frac{\langle\sigma G\rangle}{\langle G\rangle}
\geq\sqrt6\left(\frac14+
\nu\frac{\langle D\rangle}{\langle G\rangle}\right).
}
\]
The left side is the similarity-time average of the $L^\infty$ gradient magnitude weighted by enstrophy. Incompressibility raises the necessary weighted-strain threshold by the sharp matrix factor $\sqrt6$. This remains a necessary condition, not a contradiction or profile existence result.

## 3. Interpretation and limits

This is a necessary condition, not a contradiction. The strain can be large, and the estimate is not known to be incompatible with the profile hypotheses in the paper. It supplies a compact diagnostic for any proposed profile or numerical certificate:

1. Compute $G(s)$, $D(s)$, $\sigma(s)$ over a complete similarity period.
2. Independently compute $N(s)$ from its cubic-gradient expression.
3. Verify the signed period identity and the boxed weighted-strain inequality with outward-rounded error bounds.
4. If a rigorously certified upper bound on $\langle\sigma G\rangle$ lies below a rigorous lower bound on $\sqrt6(\nu\langle D\rangle+\frac14\langle G\rangle)$, that candidate profile is excluded under these hypotheses.
5. Passing the inequality does not establish existence, stability, or a solution from admissible initial data.

The hypotheses are stronger than the bare pointwise critical tail bound $|W(y)|=O(|y|^{-1})$: spatial decay must justify the enstrophy integrations by parts. This result must not be applied to a profile with an uncontrolled far-field boundary term.

## 4. Proof status

The new step beyond the period-averaged enstrophy identity is the sharp trace-free matrix estimate $|C(A)|\leq\|A\|_F^3/\sqrt6$. The finite-dimensional proof is given above; the exact-rational checker exhausts all trace-free 3x3 matrices over {-1,0,1}, but does not replace that proof or establish the continuum integration-by-parts identity. No numerical profile certificate is claimed, and no unforced blow-up theorem follows from this necessary condition.


## 5. Hardy-enhanced threshold (2026-12-05)

The earlier estimate used only \(I\le A^2\), where
\[
I=\int_0^P\int_{\mathbb R^3}(1+|y|)^{-2}|\omega|^2.
\]
There is a second bound. Since \((1+|y|)^{-2}\le |y|^{-2}\), the three-dimensional Hardy inequality gives
\[
I\le\int_0^P\int_{\mathbb R^3}\frac{|\omega|^2}{|y|^2}
\le4B^2.
\]
Combining both bounds with the profile enstrophy identity yields
\[
\Lambda\ge\frac14+\frac{B^2}{A^2},
\qquad
\Lambda\ge\frac14+\frac{A^2}{16B^2}.
\]
Therefore, with \(x=B^2/A^2\),
\[
\boxed{\Lambda\ge\frac14+\max\{x,(16x)^{-1}\}\ge\frac12.}
\]
The minimum occurs at \(x=1/4\). A nonzero strong profile must therefore have weighted strain norm at least \(1/2\), not merely \(1/4\).

For a candidate with a certified upper bound \(\overline\Lambda\), the enstrophy ratio must also satisfy
\[
\frac{1}{16(\overline\Lambda-\frac14)}
\le\frac{B^2}{A^2}
\le\overline\Lambda-\frac14.
\]
If \(\overline\Lambda<1/2\), the candidate is impossible under the stated assumptions. This is a rejection test only; passing it does not establish a profile. Full derivation and the correction to the space-time \(L^4\) estimate are in HARDY_ENHANCED_WEIGHTED_STRAIN_BOUND.md.
