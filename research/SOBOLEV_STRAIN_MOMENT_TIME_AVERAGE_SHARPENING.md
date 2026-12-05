# Sharp time-averaged closure for the Sobolev strain-moment bound

**Date:** 2026-12-05
**Status:** exact necessary inequality under the stated profile hypotheses.
**Scope:** improves the time-averaged Sobolev upper bound; it is not a profile construction or a Navier–Stokes blow-up theorem.

## 1. Setup and exact time-average identities

Let \(W(y,s)\) be a smooth, divergence-free, spatially decaying three-dimensional profile, periodic in similarity time \(s\) with period \(S_0\). Define
\[
\Omega=\nabla\times W,\qquad
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\lambda=\lambda_{\max}(S).
\]
Write \(\overline{g}=S_0^{-1}\int_0^{S_0}g(s)\,ds\), with spatial integrals included when indicated, and set
\[
A=\overline{\|\nabla\Omega\|_2^2}>0,\qquad
B=\overline{\|\Omega\|_2^2}>0.
\]
For each similarity time, put
\[
X(s)=\|\nabla W(s)\|_2,\qquad
Y(s)=\|\Delta W(s)\|_2,
\quad
X_*=\sup_s X(s),\quad Y_*=\sup_sY(s).
\]
Assume \(X_*,Y_*<\infty\).

For a divergence-free decaying field, Plancherel gives the exact identities
\[
\|\nabla W(s)\|_2^2=\|\Omega(s)\|_2^2,\qquad
\|\Delta W(s)\|_2^2=\|\nabla\Omega(s)\|_2^2.
\]
Indeed, on each Fourier mode \(\xi\), \(\xi\cdot\widehat W(\xi)=0\), so
\[
|\xi\times\widehat W|^2=|\xi|^2|\widehat W|^2,\qquad
|\xi|^2|\xi\times\widehat W|^2=|\xi|^4|\widehat W|^2.
\]
Consequently,
\[
\overline{X^2}=B,\qquad \overline{Y^2}=A.
\]
In particular \(0<A/Y_*^2\le1\) and \(0<B/X_*^2\le1\).

## 2. PDE lower bound and Sobolev upper bound

Assume the averaged vorticity-enstrophy identity
\[
\overline{\int\Omega\cdot S\Omega}=\nu A+\tfrac14B
\]
and the decay/integration-by-parts hypotheses needed for it. The integrated threshold argument gives
\[
\boxed{\quad
\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\ge\frac{\nu^2A^2}{B}.
\quad} \tag{1}
\]

The trace-free strain estimate and symmetric/skew decomposition give pointwise
\[
(\lambda-\tfrac14)_+^2|\Omega|^2
\le\tfrac13|\nabla W|_F^4.
\]
Using the sharp three-dimensional Sobolev constant
\[
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},
\]
Kato's inequality, Plancherel and \(L^2\)-\(L^6\) interpolation yield
\[
\int|\nabla W|^4
\le C_S^3\|\nabla W\|_2\|\Delta W\|_2^3.
\]
Thus, with
\[
c_S=\frac{C_S^3}{3}=\frac{4}{9\sqrt3\,\pi^2},
\]
we have
\[
\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\le c_S\,\overline{X\,Y^3}. \tag{2}
\]

## 3. Sharp time-average optimization

Normalize
\[
x(s)=X(s)/X_*,\qquad y(s)=Y(s)/Y_*,
\quad
a=\overline{y^2}=A/Y_*^2,\qquad
b=\overline{x^2}=B/X_*^2.
\]
Then \(0\le x,y\le1\). Two independent inequalities give
\[
\overline{xy^3}\le\overline{y^2}=a
\]
because \(xy^3\le y^2\), and
\[
\overline{xy^3}
\le\sqrt{\overline{x^2}\,\overline{y^6}}
\le\sqrt{ab}
\]
by Cauchy–Schwarz and \(y^6\le y^2\). Therefore
\[
\overline{XY^3}
\le X_*Y_*^3\min\{a,\sqrt{ab}\}
=\boxed{\min\{X_*Y_*A,\;Y_*^2\sqrt{AB}\}}. \tag{3}
\]

This minimum is the exact supremum among all measurable pairs \(X,Y\) satisfying only the four scalar constraints
\[
0\le X\le X_*,\quad0\le Y\le Y_*,
\quad\overline{X^2}=B,\quad\overline{Y^2}=A.
\]
To see sharpness, use the normalized variables. If \(b\ge a\), assign time-mass \(a\) to \((x,y)=(1,1)\), mass \(b-a\) to \((1,0)\), and the rest to \((0,0)\). Then \(\overline{x^2}=b\), \(\overline{y^2}=a\), and \(\overline{xy^3}=a=\min(a,\sqrt{ab})\). If \(b<a\), assign mass \(a\) to \((x,y)=(\sqrt{b/a},1)\) and the rest to \((0,0)\). Then \(\overline{xy^3}=\sqrt{ab}\), again attaining the bound.

These extremizers are measure-theoretic time distributions, not asserted to be smooth Navier–Stokes profiles. The result says that no better upper bound follows from only these scalar moment and supremum data; improving it requires additional profile dynamics or time-regularity information.

## 4. Combined necessary conditions

Combining (1), (2) and (3) gives
\[
\boxed{\quad
\frac{\nu^2A^2}{B}
\le c_S\min\{X_*Y_*A,\;Y_*^2\sqrt{AB}\}.
\quad} \tag{4}
\]
In particular, every profile in this class must satisfy both
\[
\boxed{\quad
X_*Y_*\ge
\frac{9\sqrt3\,\pi^2}{4}\frac{\nu^2A}{B},
\quad} \tag{5}
\]
and
\[
\boxed{\quad
Y_*^2\ge
\frac{9\sqrt3\,\pi^2}{4}\nu^2
\left(\frac AB\right)^{3/2}.
\quad} \tag{6}
\]
The second inequality gives a peak \(L^2\)-Laplacian lower bound without \(X_*\). Both are necessary conditions, not sufficient conditions.

A validated candidate-profile certificate can use rigorous upper bounds for \(X_*,Y_*\), a rigorous lower bound for \(A\), and a rigorous upper bound for \(B\) (with compatible interval arithmetic) to test (4)–(6). Any such test must cover the full similarity period and spatial domain, including justified tails. A finite-grid maximum is not a global supremum certificate.

## 5. Reproducibility and limitations

Run:
python3 research/check_sobolev_strain_moment_time_average.py

The companion uses exact rational arithmetic to check the Fourier-mode identities, both time-average upper bounds, and sharpness of the two normalized extremizers. It does not verify the analytic profile hypotheses, the Sobolev inequality for a candidate, or any numerical certificate.

The only new improvement over the preceding Sobolev closure is the use of the exact period averages \(\overline{X^2}=B\) and \(\overline{Y^2}=A\). It replaces the coarser \(X_*Y_*^3\) upper bound by the sharp minimum in (3), yielding the additional peak-derivative obstruction (6). No finite-time singularity is constructed or proved.
