# Cubic strain-excess moment: a second Sobolev closure

**Date:** 2026-12-05  
**Status:** conditional necessary inequality for smooth similarity-periodic profiles; not a profile construction or blow-up theorem.

## 1. Cubic lower moment from the averaged enstrophy identity

Use the notation and hypotheses of SOBOLEV_STRAIN_MOMENT_CLOSURE.md, in particular
\[
\overline{\int\Omega\cdot S\Omega}=\nu A+\tfrac14B,
\qquad A,B>0.
\]
For every threshold shift \(s\ge0\), Rayleigh's inequality gives
\[
\overline{\int(\lambda-\tfrac14-s)_+|\Omega|^2}
\ge \nu A-sB.
\]
Multiply by \(s\) and integrate from \(0\) to an arbitrary \(\delta>0\). For \(y\ge0\),
\[
\int_0^\delta s(y-s)_+\,ds
\le \int_0^y s(y-s)\,ds=\frac{y^3}{6}.
\]
Tonelli's theorem and the threshold inequality therefore imply
\[
\frac16\overline{\int(\lambda-\tfrac14)_+^3|\Omega|^2}
\ge \frac12\nu A\delta^2-\frac13B\delta^3.
\]
Choose \(\delta=\nu A/B\), the maximizer of the right-hand side. Then
\[
\boxed{
\overline{\int(\lambda-\tfrac14)_+^3|\Omega|^2}
\ge \frac{\nu^3A^3}{B^2}.
}
\tag{1}
\]
This truncated-integral proof does not assume a global pointwise strain cap.

## 2. Pointwise control by the full gradient

Since \(S\) is trace-free,
\[
(\lambda)_+^2\le\frac23|S|_F^2.
\]
Also \(|\Omega|^2=2|K|_F^2\le2|\nabla W|_F^2\), and
\(|S|_F\le|\nabla W|_F\). Consequently,
\[
(\lambda-\tfrac14)_+^3|\Omega|^2
\le (\lambda)_+^3|\Omega|^2
\le 2\left(\frac23\right)^{3/2}|\nabla W|_F^5.
\tag{2}
\]

## 3. Sobolev interpolation

Let
\[
X(s)=\|\nabla W(s)\|_2,\qquad
Y(s)=\|\Delta W(s)\|_2,
\quad X_* =\max_sX(s),\quad Y_* =\max_sY(s).
\]
The interpolation exponents are
\[
\frac1{5}=\frac1{10}\frac1{2}+\frac9{10}\frac1{6},
\qquad
\|\nabla W\|_5^5
\le \|\nabla W\|_2^{1/2}\|\nabla W\|_6^{9/2}.
\]
Using the sharp scalar Sobolev constant
\[
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},
\qquad
\|\nabla W\|_6\le C_S\|\Delta W\|_2,
\]
where Kato's inequality and Plancherel are used as in the quadratic closure, (2) gives
\[
\overline{\int(\lambda-\tfrac14)_+^3|\Omega|^2}
\le 2\left(\frac23\right)^{3/2}C_S^{9/2}
X_*^{1/2}Y_*^{9/2}.
\]
Combining with (1) yields
\[
\boxed{
\frac{\nu^3A^3}{B^2}
\le
2\left(\frac23\right)^{3/2}
\left(\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}\right)^{9/2}
X_*^{1/2}Y_*^{9/2}.
}
\tag{3}
\]

## 4. Interpretation and limitations

- Equation (3) is a necessary condition for a profile satisfying the stated smoothness, decay, periodicity, and enstrophy-identity hypotheses.
- It is independent of a global L-infinity strain cap; the lower moment follows from a truncated threshold integral.
- It is a higher-moment companion to the quadratic closure. It does not by itself exclude a profile, establish stability, or prove blow-up.
- The sharp Sobolev inequality applies to the scalar magnitude |nabla W| via Kato's inequality; Plancherel identifies the L2 norm of the Hessian with the L2 norm of the Laplacian for divergence-free decaying fields.
- The exact-rational checker verifies the threshold optimization and interpolation exponents, not the analytic hypotheses or a numerical profile certificate.

## 5. Reproducibility

Run: python3 research/check_cubic_strain_moment_closure.py
