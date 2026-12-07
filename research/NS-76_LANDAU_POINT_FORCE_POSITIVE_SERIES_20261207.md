# NS-76 — Exact positive series and sharp elementary bounds for the Landau point force

**Status:** analytic series identity with exact-rational enclosure regressions.
**Scope:** the distributional force carried by the classical stationary Landau profile, for viscosity-scaled velocity on \(\mathbb R^3\setminus\{0\}\).
**Evidence:** R1 analytic identity and bounds; R2 exact-rational series-enclosure regression.

## 1. Point-force coefficient

In the normalization \(\nu=1\), Korolev–Šverák give the Landau profile's distributional equation
\[
-\Delta U+\operatorname{div}(U\otimes U)+\nabla P
=\beta(A)e_3\delta_0,
\]
where, for \(A>1\),
\[
\beta(A)=16\pi\left(A+\frac{A^2}{2}\log\frac{A-1}{A+1}
+\frac{4A}{3(A^2-1)}\right).
\]
For the viscosity-\(\nu\) convention \(-\nu\Delta u+u\cdot\nabla u+\nabla p=F\), scaling \(u=\nu U\), \(p=\nu^2P\) gives the force coefficient \(\nu^2\beta(A)\).

## 2. Positive series representation

Set \(x=A^{-1}\in(0,1)\). Since
\[
\log\frac{A-1}{A+1}=\log\frac{1-x}{1+x}=-2\operatorname{artanh}x,
\qquad
\operatorname{artanh}x=\sum_{n=0}^{\infty}\frac{x^{2n+1}}{2n+1},
\]
substitution and cancellation of the \(x^{-1}\) terms give
\[
\boxed{\frac{\beta(A)}{16\pi}
=\sum_{n=1}^{\infty}\left(\frac43-\frac1{2n+1}\right)x^{2n-1}.}
\]
Every coefficient is strictly positive. The first terms are
\[
\frac{\beta(A)}{16\pi}
=\frac1A+\frac{17}{15A^3}+\frac{25}{21A^5}
+\frac{37}{35A^7}+\cdots.
\]
This proves \(\beta(A)>0\) for every \(A>1\) without a numerically delicate cancellation between the logarithm and rational terms.

## 3. Two-sided bounds and tail certificate

For every \(n\ge1\),
\[
1=\frac43-\frac13\le c_n:=\frac43-\frac1{2n+1}<\frac43.
\]
Therefore
\[
\boxed{\frac{16\pi}{A}<\beta(A)
<\frac{64\pi A}{3(A^2-1)}.}
\]
The left inequality is strict because all terms after the first are positive; the right is strict because every \(c_n<4/3\).

For a truncation through \(n=N\), with \(N\ge0\), define
\[
S_N(x)=\sum_{n=1}^{N}c_nx^{2n-1},\quad S_0=0.
\]
The positive remainder obeys the explicit exact enclosure
\[
 c_{N+1}x^{2N+1}
\le \sum_{n>N}c_nx^{2n-1}
\le \frac{4x^{2N+1}}{3(1-x^2)}.
\]
The checker uses rational arithmetic for these bounds and verifies monotonicity/positivity of the coefficients and the first coefficients. It does not evaluate the logarithm with floating-point arithmetic.

## 4. Interpretation for the blow-up programme

The Landau field is not an unforced smooth finite-energy solution: its distributional equation contains a nonzero point force for every finite \(A>1\), and its \(r^{-1}\) homogeneity is singular at the origin and not in global \(L^2\). This note quantifies the forcing defect rather than removing it. The lower bound shows that the point force cannot vanish at any finite parameter; the upper/lower bounds show \(\beta(A)\to0\) as \(A\to\infty\), but that limiting regime does not itself produce a regular finite-energy profile. A time-dependent DSS construction or a rigorously matched smooth core must solve a different PDE problem and cannot inherit the Landau profile's stationary distributional equation as if it were unforced.

**Not proved:** no smooth unforced profile, no finite-energy core/outer matching, no finite-time singularity, and no validation of the Alpöge–Buckmaster certificate.

## References

A. Korolev and V. Šverák, *On the large-distance asymptotics of steady state solutions of the Navier–Stokes equations in 3D exterior domains*, Ann. Inst. H. Poincaré Anal. Non Linéaire 28 (2011), 303–313, especially equations (1.4), (3.1)–(3.5), DOI: https://doi.org/10.1016/j.anihpc.2011.01.003.
