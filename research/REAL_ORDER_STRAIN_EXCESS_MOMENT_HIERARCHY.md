# Real-order strain-excess moment hierarchy

**Date:** 2026-12-05  
**Status:** conditional necessary inequalities for smooth similarity-periodic profiles; not a profile construction or blow-up theorem.

## 1. Continuous-order moment lower bound

Assume the notation and hypotheses of `SOBOLEV_STRAIN_MOMENT_CLOSURE.md`, in particular
\[
\overline{\int \Omega\cdot S\Omega}=\nu A+\tfrac14B,
\qquad A,B>0.
\]
Let \(\lambda=\lambda_{\max}(S)\). Rayleigh's inequality gives, for every \(s\ge0\),
\[
F(s):=\overline{\int(\lambda-\tfrac14-s)_+|\Omega|^2}
\ge \nu A-sB.
\]
For any real \(q>0\), multiply by \(s^{q-1}\) and integrate from zero to \(\delta>0\). Tonelli applies because the integrand is nonnegative. For \(y\ge0\),
\[
\int_0^\delta s^{q-1}(y-s)_+\,ds
\le \int_0^y s^{q-1}(y-s)\,ds
=\frac{y^{q+1}}{q(q+1)}.
\]
The right-hand side of the integrated threshold inequality is
\[
\int_0^\delta s^{q-1}(\nu A-sB)\,ds
=\frac{\nu A}{q}\delta^q-\frac{B}{q+1}\delta^{q+1}.
\]
It follows that
\[
\overline{\int(\lambda-\tfrac14)_+^{q+1}|\Omega|^2}
\ge (q+1)\nu A\delta^q-qB\delta^{q+1}.
\]
The right side is maximized at \(\delta=\nu A/B\), giving the continuous-order hierarchy
\[
\boxed{
\overline{\int(\lambda-\tfrac14)_+^{q+1}|\Omega|^2}
\ge \frac{(\nu A)^{q+1}}{B^q},
\qquad q>0.
}
\tag{1}
\]
No global pointwise strain cap is used. The cases \(q=1,2\) recover the quadratic and cubic moment lower bounds, respectively.

## 2. Pointwise reduction to the full gradient

Since \(S\) is trace-free,
\[
(\lambda)_+^2\le\tfrac23|S|_F^2.
\]
Also \(|\Omega|^2=2|K|_F^2\le2|\nabla W|_F^2\) and \(|S|_F\le|\nabla W|_F\). Thus for every \(q>0\),
\[
(\lambda-\tfrac14)_+^{q+1}|\Omega|^2
\le 2(\tfrac23)^{(q+1)/2}|\nabla W|_F^{q+3}.
\tag{2}
\]
Combining (1) and (2) yields a family of necessary profile constraints.

## 3. Sobolev closure for \(0<q\le3\)

Set \(p=q+3\). For \(3<p\le6\), interpolate between \(L^2\) and \(L^6\):
\[
\|f\|_p^p\le
\|f\|_2^{(6-p)/2}\|f\|_6^{3(p-2)/2}.
\]
For \(f=|\nabla W|\), Kato's inequality, the sharp scalar Sobolev inequality, and Plancherel give
\[
\|\nabla W\|_6\le C_S\|\Delta W\|_2,
\qquad C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
With \(X_* =\sup_s\|\nabla W(s)\|_2\) and \(Y_* =\sup_s\|\Delta W(s)\|_2\), (2) gives
\[
\overline{\int(\lambda-\tfrac14)_+^{q+1}|\Omega|^2}
\le
2(\tfrac23)^{(q+1)/2}C_S^{3(q+1)/2}
X_*^{(3-q)/2}Y_*^{3(q+1)/2}.
\]
Therefore
\[
\boxed{
\frac{(\nu A)^{q+1}}{B^q}
\le
2(\tfrac23)^{(q+1)/2}C_S^{3(q+1)/2}
X_*^{(3-q)/2}Y_*^{3(q+1)/2},
\quad 0<q\le3.
}
\tag{3}
\]
At \(q=2\), this reproduces the cubic closure. At \(q=1\), it gives a valid but generally weaker quadratic estimate than the sharper symmetric/skew product argument already recorded in `SOBOLEV_STRAIN_MOMENT_CLOSURE.md`.

## 4. Scope and limitations

- Equation (1) is a continuous family of necessary weighted-moment bounds derived from the same averaged enstrophy identity.
- Equation (3) uses only the stated global-in-space, uniform-in-time Sobolev quantities; it does not infer them from a numerical grid.
- The endpoint \(q=3\) uses \(L^6\) directly. For \(q>3\), the exponent \(p=q+3\) exceeds six, so this particular \(L^2\)-to-\(L^6\) interpolation no longer closes; higher derivative information would be required.
- These are profile constraints, not existence, stability, or finite-time blow-up results.

## 5. Reproducibility

Run: `python3 -B research/check_real_order_strain_excess_hierarchy.py`

The checker verifies the rational interpolation exponents and optimizer algebra at representative rational orders. The real-order integral identity is proved analytically above; finite tests are not a substitute for that proof.
