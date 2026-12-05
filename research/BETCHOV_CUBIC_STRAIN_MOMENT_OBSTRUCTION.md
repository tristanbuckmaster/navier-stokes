# Betchov cubic-strain obstruction for backward DSS profiles

**Date:** 2026-12-05  
**Status:** conditional necessary estimate; no profile or singular solution is constructed.  
**Target:** smooth, unforced, backward discretely self-similar profiles on R³.

## 1. Hypotheses and notation

Let \(W(y,s)\) be divergence-free, smooth, and DSS-periodic up to a fixed
rotation, \(W(s+S_0,y)=QW(s,Q^{-1}y)\). Thus the scalar norms and spatial
integrals below are \(S_0\)-periodic. Assume uniform spatial decay
\(W=O(|y|^{-1})\), \(\nabla W=O(|y|^{-2})\), and enough additional regularity
for the displayed integrals and boundary terms. Set
\[
G=\nabla W,\quad S=\tfrac12(G+G^{\mathsf T}),\quad
R=\tfrac12(G-G^{\mathsf T}),\quad \Omega=\nabla\times W.
\]
Use the period average \(\overline{g}=S_0^{-1}\int_0^{S_0}g(s)\,ds\), and
\[
A=\overline{\|\nabla\Omega\|_2^2}>0,\qquad
B=\overline{\|\Omega\|_2^2}>0,
\]
\[
X(s)=\|\nabla W(s)\|_2,\quad Y(s)=\|\Delta W(s)\|_2,\quad
X_*=\sup_sX(s),\quad Y_*=\sup_sY(s).
\]
Use the backward similarity convention
\[
u(t,x)=(T-t)^{-1/2}W(s,y),\quad
s=-\log(T-t),\quad y=x/\sqrt{T-t},
\]
so the velocity profile equation is
\[
\partial_sW+\tfrac12W+\tfrac12(y\cdot\nabla)W
+(W\cdot\nabla)W+\nabla P=\nu\Delta W.
\]
The curl identity
\[
\nabla\times((y\cdot\nabla)W)
=(y\cdot\nabla)\Omega+\Omega
\]
is essential. In components,
\[
\varepsilon_{ijk}\partial_j(y_\ell\partial_\ell W_k)
=\varepsilon_{i\ell k}\partial_\ell W_k
+y_\ell\partial_\ell(\varepsilon_{ijk}\partial_jW_k),
\]
which is exactly \(\Omega_i+(y\cdot\nabla)\Omega_i\). The vorticity equation is therefore
\[
\partial_s\Omega+\Omega+\tfrac12(y\cdot\nabla)\Omega
+(W\cdot\nabla)\Omega-(\Omega\cdot\nabla)W
=\nu\Delta\Omega.
\]
Dot with \(\Omega\), integrate in space, and use incompressibility and
decay to obtain, with \(B(s)=\|\Omega(s)\|_2^2\) and
\(A(s)=\|\nabla\Omega(s)\|_2^2\),
\[
\int\Omega\cdot S\Omega\,dy
=\nu A(s)+\tfrac14B(s)+\tfrac12\frac{d}{ds}B(s).
\]
Averaging over one DSS period eliminates the derivative and gives
\[
\overline{\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy}
=\nu A+\tfrac14B. \tag{1}
\]
The Fourier/Plancherel identities give \(\overline{X^2}=B\) and
\(\overline{Y^2}=A\).

## 2. Betchov identity with the required boundary condition

For each fixed \(s\), incompressibility and sufficient decay imply
\[
\int_{\mathbb R^3}\operatorname{tr}(A_0^3)\,dy=0. \tag{2}
\]
A useful divergence form is
\[
\operatorname{tr}(A_0^3)
=\partial_j\left(
W_i(A_0)_{jk}(A_0)_{ki}
-\tfrac12W_j\operatorname{tr}(A_0^2)
\right).
\]
The flux is \(O(|y|^{-5})\), so its integral over a sphere of radius \(R\)
is \(O(R^{-3})\) and vanishes as \(R\to\infty\). On a periodic domain the
boundary flux cancels instead.

Since \(\operatorname{tr}S=0\) and
\[
R^2=\tfrac14(\Omega\Omega^{\mathsf T}-|\Omega|^2I),
\]
the matrix decomposition \(A_0=S+R\) gives the pointwise algebraic identity
\[
\operatorname{tr}(A_0^3)
=\operatorname{tr}(S^3)+3\operatorname{tr}(SR^2)
=\operatorname{tr}(S^3)+\tfrac34\Omega\cdot S\Omega.
\]
Combining this with (1) and (2),
\[
\overline{\int\operatorname{tr}(S^3)\,dy}
=-\tfrac34(\nu A+\tfrac14B). \tag{3}
\]

For every trace-free symmetric \(3\times3\) matrix,
\[
|\operatorname{tr}(S^3)|\le \frac1{\sqrt6}|S|_F^3.
\]
Equality occurs for eigenvalues proportional to \((2,-1,-1)\) or
\((-2,1,1)\). Therefore (3) yields the cubic-strain lower bound
\[
\boxed{\quad
\overline{\int |S|_F^3\,dy}
\ge \frac{3\sqrt6}{4}(\nu A+\tfrac14B).
\quad} \tag{4}
\]

## 3. Sobolev upper bound

The symmetric/skew decomposition is orthogonal, so \(|S|_F\le|A_0|_F\).
Interpolation and the sharp three-dimensional Sobolev constant
\[
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}
\]
give, at each \(s\),
\[
\int |S|_F^3
\le\|\nabla W\|_3^3
\le\|\nabla W\|_2^{3/2}\|\nabla W\|_6^{3/2}
\le C_S^{3/2}X(s)^{3/2}Y(s)^{3/2}.
\]
Here the last step uses Kato's inequality and
\(\|\nabla^2W\|_2=\|\Delta W\|_2\), the latter by Plancherel.

## 4. Exact period-average optimization

Normalize \(x=X/X_*\), \(y=Y/Y_*\), and set
\[
a=\overline{y^2}=A/Y_*^2,\qquad
b=\overline{x^2}=B/X_*^2.
\]
Then \(0\le x,y\le1\). Since \(x^{3/2}\le x^{1/2}\) and
\(y^{3/2}\le y^{1/2}\), Hölder with exponents \(4\) and \(4/3\) gives
\[
\overline{x^{3/2}y^{3/2}}
\le\overline{x^{1/2}y^{3/2}}
\le b^{1/4}a^{3/4},
\]
and, symmetrically,
\[
\overline{x^{3/2}y^{3/2}}\le b^{3/4}a^{1/4}.
\]
Thus
\[
\boxed{\quad
\overline{X^{3/2}Y^{3/2}}
\le\min\{X_*A^{3/4}B^{1/4},\;
Y_*A^{1/4}B^{3/4}\}.
\quad} \tag{5}
\]

This minimum is the exact supremum among measurable pairs \(X,Y\) obeying
only the stated pointwise suprema and second moments. If \(b\ge a\), take
\(x=1,\ y=\sqrt{a/b}\) on a time set of measure \(b\), and zero elsewhere.
If \(a\ge b\), take \(y=1,\ x=\sqrt{b/a}\) on a set of measure \(a\), and
zero elsewhere. These distributions attain the corresponding smaller
bound. They are sharpness examples for the scalar optimization, not
assertions about smooth Navier–Stokes profiles.

## 5. Combined necessary peak bounds

Combining (4) and (5) gives
\[
\boxed{\quad
\frac{3\sqrt6}{4}(\nu A+\tfrac14B)
\le C_S^{3/2}
\min\{X_*A^{3/4}B^{1/4},\;
Y_*A^{1/4}B^{3/4}\}.
\quad} \tag{6}
\]
Since \(C_S^{3/2}=2/(3^{3/4}\pi)\), define
\[
K=\frac{3\sqrt6}{4C_S^{3/2}}
=\frac{3^{7/4}\sqrt6\,\pi}{8}.
\]
Every profile satisfying the hypotheses must therefore obey both
\[
\boxed{\quad
X_*\ge K\left[
\nu(A/B)^{1/4}+\tfrac14(B/A)^{3/4}
\right],
\quad} \tag{7}
\]
\[
\boxed{\quad
Y_*\ge K\left[
\nu(A/B)^{3/4}+\tfrac14(B/A)^{1/4}
\right].
\quad} \tag{8}
\]
Multiplying (7) and (8) yields
\[
X_*Y_*\ge K^2\left[
\nu^2\frac AB+\frac\nu2+\frac{B}{16A}
\right],
\qquad K^2=\frac{81\sqrt3\,\pi^2}{32}.
\]
By AM--GM,
\[
\nu^2\frac AB+\frac{B}{16A}\ge\frac\nu2,
\]
so there is also a ratio-free obstruction:
\[
\boxed{\quad X_*Y_*\ge
\frac{81\sqrt3\,\pi^2}{32}\,\nu.\quad} \tag{9}
\]

## 6. Corollary: a lower bound on peak strain

Define the peak largest-strain eigenvalue
\[
D_{\mathrm{str}}=\sup_{s,y}\lambda_{\max}(S(s,y)).
\]
For trace-free symmetric \(3\times3\) matrices,
\[
|S|_F^2\le6\lambda_{\max}(S)^2.
\]
Indeed, with \(\lambda_1=D\), \(\lambda_2=t\), and
\(\lambda_3=-D-t\), the convex quadratic
\(D^2+t^2+(D+t)^2\) is maximized on \([-2D,D]\) at an endpoint,
where it equals \(6D^2\).

Incompressibility and decay also give
\[
\int |S|_F^2\,dy
=\tfrac12\int|\nabla W|_F^2\,dy
=\tfrac12\int|\Omega|^2\,dy.
\]
Consequently
\[
\overline{\int |S|_F^3\,dy}
\le \sqrt6D_{\mathrm{str}}\,
\overline{\int |S|_F^2\,dy}
=\frac{\sqrt6}{2}D_{\mathrm{str}}B.
\]
Combining this with (4) yields another necessary condition:
\[
\boxed{\quad
D_{\mathrm{str}}\ge
\frac32\left(\nu\frac AB+\frac14\right).
\quad} \tag{10}
\]
This gives a direct lower bound on the peak strain that can be compared
against a rigorous profile certificate. It is not a bound on an unspecified
paper variable named \(D\); the definition above is the one used here.

## 7. Comparison, use and limitations

The earlier Sobolev-only closure gave
\[
X_*Y_*\ge\frac{9\sqrt3\,\pi^2}{4}\nu^2A/B.
\]
The coefficient of \(\nu^2A/B\) in the new product bound is larger by
the exact factor \(9/8\), and the new bound also contains the positive
similarity-drift terms \(\nu/2+B/(16A)\). Equations (7) and (8) separately
constrain the peak gradient and peak Laplacian norms.

A validated profile certificate can use upper bounds on \(X_*,Y_*\) and
interval bounds on \(A,B\) to test (6)--(9). Supremum bounds must cover the
entire similarity period and spatial domain, with rigorous tails; a finite
grid maximum is not a global certificate.

The conclusion is conditional on (1), the Betchov boundary conditions, and
the stated Sobolev hypotheses. It is a necessary obstruction, not a
sufficient condition, not a construction of a DSS profile, and not a proof
of finite-time blow-up. The exact-rational companion checks the matrix
algebra, trace-free strain inequality, time-average bounds and sharpness
examples; it does not prove the spatial integration-by-parts identity or
validate a candidate numerical profile.

Run:
python3 research/check_betchov_cubic_strain_moment_obstruction.py
