# Smooth DSS decay gives a finite one-period weighted-strain moment

**Date:** 2026-12-05  
**Status:** conditional consequence of the smooth-profile predicate; not a profile-existence or blow-up proof.  
**Parent:** weighted strain second-moment estimate for the unforced DSS profile.

## 1. Definitions and hypotheses

Let \(W(s,y)\) be a smooth divergence-free DSS profile on \(\mathbb R^3\), with period \(P>0\) up to an orthogonal rotation. Define
\[
\Omega=\nabla\times W,\qquad
S=\frac{\nabla W+\nabla W^\mathsf T}{2},
\]
and the enstrophy and palinstrophy quantities
\[
B_s=\|\Omega(s)\|_2^2=\|\nabla W(s)\|_2^2,\qquad
D_s=\|\nabla\Omega(s)\|_2^2=\|\Delta W(s)\|_2^2.
\]
The equalities use \(\nabla\cdot W=0\) and the homogeneous \(L^2\) Fourier identities.

Assume the uniform spatial derivative bounds appearing in the smooth profile predicate:
\[
|\nabla W(s,y)|\le C_1(1+|y|)^{-2},\qquad
|\nabla^2W(s,y)|_F\le C_2(1+|y|)^{-3}.
\tag{1}
\]
The constants are uniform in \(s\).

## 2. Explicit uniform enstrophy bound

Using spherical coordinates and the exact beta integral,
\[
\begin{aligned}
B_s
&=\|\nabla W(s)\|_2^2\\
&\le 4\pi C_1^2\int_0^\infty\frac{r^2}{(1+r)^4}\,dr\\
&=\frac{4\pi}{3}C_1^2.
\end{aligned}
\]
Thus
\[
\boxed{\sup_s B_s\le B_*:=\frac{4\pi}{3}C_1^2.}
\tag{2}
\]

## 3. Explicit uniform palinstrophy bound

By the Fourier identity
\[
\|\Delta W(s)\|_2^2=\|\nabla^2W(s)\|_2^2
\]
for square-integrable second derivatives. Therefore
\[
\begin{aligned}
D_s
&=\|\Delta W(s)\|_2^2\\
&\le 4\pi C_2^2\int_0^\infty\frac{r^2}{(1+r)^6}\,dr\\
&=\frac{2\pi}{15}C_2^2.
\end{aligned}
\]
Hence
\[
\boxed{\sup_s D_s\le D_*:=\frac{2\pi}{15}C_2^2.}
\tag{3}
\]
The same bound applies when palinstrophy is written directly as \(\|\nabla^2W\|_2^2\), since these are equal global \(L^2\) quantities.

## 4. Weighted strain second moment

For a symmetric matrix, \(|\lambda_{\max}(S)|\le |S|_F\). Hölder therefore gives
\[
\int_{\mathbb R^3}|\Omega|^2\lambda_{\max}(S)^2\,dy
\le \|\Omega\|_4^2\|S\|_4^2.
\]
Let
\[
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}
\]
be the sharp Sobolev constant in \(\|F\|_6\le C_S\|\nabla F\|_2\) on \(\mathbb R^3\). Interpolation between \(L^2\) and \(L^6\), followed by the vector/tensor Kato inequality, gives
\[
\|F\|_4^2\le C_S^{3/2}
\|F\|_2^{1/2}\|\nabla F\|_2^{3/2}.
\]
Applying this to \(\Omega\) and \(S\), and using
\[
\|\Omega\|_2^2\le B_s,\quad
\|S\|_2^2\le B_s,\quad
\|\nabla\Omega\|_2^2=D_s,\quad
\|\nabla S\|_2^2\le D_s,
\]
yields the explicit constant
\[
\boxed{
\int_{\mathbb R^3}|\Omega(s,y)|^2
\lambda_{\max}(S(s,y))^2\,dy
\le C_S^3 B_s^{1/2}D_s^{3/2}
=\frac{4}{3\sqrt3\,\pi^2}B_s^{1/2}D_s^{3/2}.
}
\tag{4}
\]
Combining (2) and (3),
\[
\boxed{
\sup_s\int_{\mathbb R^3}|\Omega|^2
\lambda_{\max}(S)^2\,dy
\le C B_*^{1/2}D_*^{3/2}<\infty.
}
\tag{5}
\]

## 5. One-period integrability

In particular, for every \(s_0\),
\[
\begin{aligned}
\int_{s_0}^{s_0+P}\int_{\mathbb R^3}
|\Omega|^2\lambda_{\max}(S)^2\,dy\,ds
&\le C\int_{s_0}^{s_0+P}B_s^{1/2}D_s^{3/2}\,ds\\
&\le CP B_*^{1/2}D_*^{3/2}<\infty.
\end{aligned}
\tag{6}
\]
Thus the smooth-profile derivative tails supply the one-period time-integrability of the weighted strain second moment; no separate assumption that \(D_s^{3/2}\) is integrable on a DSS period is needed.

**Important scope distinction:** DSS repeats the period. Equation (6) proves finiteness on each period, not finiteness of the integral over all \(s\in\mathbb R\) or over infinitely many future periods. If a downstream argument needs an infinite-time integral, an additional decay or cancellation mechanism is required.

## 6. What this closes, and what it does not

This closes the temporal-integrability sub-obligation for a one-period weighted-strain estimate, conditional on the uniform first- and second-derivative bounds in the smooth-profile predicate.

It does not prove those derivative bounds for the weak certificate profile, construct the DSS profile, verify the missing numerical certificate, or establish the stability theorem. The weak-to-smooth upgrade remains upstream and must be independently proved.

**Conclusion:** once the smooth DSS profile predicate is available, the weighted strain second moment is uniformly bounded in similarity time and integrable over one DSS period with an explicit bound depending only on \(C_1,C_2,P\) and the explicit sharp Sobolev constant.
