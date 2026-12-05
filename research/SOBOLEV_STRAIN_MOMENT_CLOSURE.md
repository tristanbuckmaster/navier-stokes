# Sobolev closure of the strain-excess second-moment constraint

**Date:** 2026-12-05
**Status:** conditional necessary profile inequality; not a profile construction or blow-up theorem.

## 1. Lower moment constraint

Let \(W\) be a smooth divergence-free 3D similarity-periodic profile satisfying the polynomial decay assumptions that justify the pointwise enstrophy identity. Set
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\quad
K=\tfrac12(\nabla W-\nabla W^{\mathsf T}),\quad
\Omega=\nabla\times W,\quad
\lambda=\lambda_{\max}(S).
\]
Use
\[
A=\overline{\|\nabla\Omega\|_2^2},\qquad
B=\overline{\|\Omega\|_2^2}>0,
\]
and assume the averaged vorticity identity
\[
\overline{\int\Omega\cdot S\Omega}=\nu A+\tfrac14B.
\]
For every cutoff \(\delta>0\), integrate the threshold inequality
\(\overline{\int(\lambda-\tfrac14-s)_+|\Omega|^2}
\ge\nu A-sB\) over \(0\le s\le\delta\). Pointwise, for \(y\ge0\),
\[
\int_0^\delta(y-s)_+\,ds
=\begin{cases}y^2/2,&y\le\delta,\\
\delta y-\delta^2/2,&y>\delta,
\end{cases}
\le y^2/2.
\]
Tonelli therefore bounds the full second moment from below without assuming a global strain cap:
\[
\frac12\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\ge\nu A\delta-\frac12B\delta^2.
\]
Maximizing the right-hand side at \(\delta=\nu A/B\) gives the following optimized strain-excess moment inequality:
\[
\boxed{\quad
\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\ge\frac{\nu^2 A^2}{B}.
\quad} \tag{1}
\]

## 2. Pointwise trace-free matrix estimate

Since \(\nabla\cdot W=0\), the symmetric matrix \(S\) is trace-free. If its eigenvalues are \(\lambda_1,\lambda_2,\lambda_3\) and \(\lambda=\lambda_{\max}(S)\), then
\[
\lambda_1+\lambda_2+\lambda_3=0,\qquad
\lambda_2^2+\lambda_3^2\ge\tfrac12(\lambda_2+\lambda_3)^2
=\tfrac12\lambda_1^2.
\]
Thus
\[
(\lambda)_+^2\le\tfrac23|S|_F^2.
\]
The skew matrix \(K\) satisfies \(|K|_F^2=|\Omega|^2/2\), and the orthogonal decomposition \(\nabla W=S+K\) gives
\[
|\nabla W|_F^2=|S|_F^2+\tfrac12|\Omega|^2.
\]
Writing \(s=|S|_F^2\) and \(k=|\Omega|^2/2\), we obtain
\[
(\lambda-\tfrac14)_+^2|\Omega|^2
\le\tfrac23s(2k)
=\tfrac43sk
\le\tfrac13(s+k)^2
=\tfrac13|\nabla W|_F^4,
\]
where \(4sk\le(s+k)^2\) was used. This improves the elementary curl bound by exploiting both incompressibility and the trace-free strain constraint.

## 3. Sobolev interpolation

Let
\[
X(s)=\|\nabla W(s)\|_2,\qquad
Y(s)=\|\Delta W(s)\|_2,\qquad
X_*=\max_s X(s),\quad Y_*=\max_sY(s).
\]
The sharp scalar Sobolev inequality and Kato's inequality give
\[
\|\nabla W\|_6\le C_S\|\nabla^2W\|_2,
\qquad C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
For a divergence-free decaying field, Plancherel gives
\(\|\nabla^2W\|_2=\|\Delta W\|_2\). Interpolating \(L^2\) and \(L^6\),
\[
\|\nabla W\|_4^4
\le\|\nabla W\|_2\|\nabla W\|_6^3
\le C_S^3 X(s)Y(s)^3.
\]
Integrating the pointwise estimate and averaging over one period yields
\[
\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\le \frac{C_S^3}{3}\overline{X(s)Y(s)^3}
\le\frac{C_S^3}{3}X_*Y_*^3.
\]

Combining with (1) gives the certificate-checkable necessary condition
\[
\boxed{\quad
\frac{\nu^2 A^2}{B}
\le\frac{C_S^3}{3}X_*Y_*^3
=\frac{4}{9\sqrt3\,\pi^2}X_*Y_*^3.
\quad} \tag{2}
\]

Equivalently,
\[
X_*Y_*^3\ge\frac{9\sqrt3\,\pi^2}{4}\frac{\nu^2A^2}{B}.
\]

## 4. Interpretation and limitations

- This closes the optimized strain-excess second moment by a Sobolev upper bound involving only peak \(L^2\) norms of \(\nabla W\) and \(\Delta W\).
- A validated profile certificate with upper bounds for \(X_*,Y_*\) and a lower bound for \(A^2/B\) can be checked against (2); violation excludes the candidate from this profile class.
- The estimate is necessary, not sufficient. Satisfying it does not construct a profile or prove blow-up.
- The global-in-space and uniform-in-time profile hypotheses, the pointwise enstrophy identity, and all Sobolev/Plancherel steps must hold for the actual candidate.
- The estimate does not infer an \(L^\infty\) strain cap from \(L^2\) data; it uses the integrated strain-excess moment and Sobolev interpolation instead.

## 5. Exact-rational companion

Run:
\`python3 research/check_sobolev_strain_moment_closure.py\`

The companion checks the trace-free eigenvalue bound, the symmetric/skew decomposition, the product inequality, and the interpolation exponents on exact rational examples. It checks algebraic ingredients, not the analytic profile hypotheses or a numerical certificate.

A sharper period-average closure is proved in `SOBOLEV_STRAIN_MOMENT_TIME_AVERAGE_SHARPENING.md`. It uses the exact identities `average(X^2)=B` and `average(Y^2)=A` to replace the coarser `X_* Y_*^3` bound by the sharp minimum `min(X_* Y_* A, Y_*^2 sqrt(A B))`, yielding a separate lower bound on the peak Laplacian norm.
