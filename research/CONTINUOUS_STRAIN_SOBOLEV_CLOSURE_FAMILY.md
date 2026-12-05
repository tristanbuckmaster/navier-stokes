# Continuous Sobolev closure family for strain-excess moments

**Date:** 2026-12-05  
**Status:** conditional necessary profile inequalities for smooth decaying similarity-periodic profiles; not a profile construction or blow-up theorem.

## 1. Moment lower bound

For every real \(m\ge2\), the all-orders threshold argument gives
\[
\overline{\int(\lambda-\tfrac14)_+^m|\Omega|^2}
\ge \frac{(\nu A)^m}{B^{m-1}}.
\tag{1}
\]

## 2. Pointwise matrix reduction

For trace-free symmetric \(S\) in three dimensions,
\[
(\lambda)_+^2\le\frac23|S|_F^2.
\]
Since \(|\Omega|^2\le2|\nabla W|_F^2\), \(|S|_F\le|\nabla W|_F\), and \((\lambda-1/4)_+\le(\lambda)_+\),
\[
(\lambda-\tfrac14)_+^m|\Omega|^2
\le 2(\tfrac23)^{m/2}|\nabla W|_F^{m+2}.
\tag{2}
\]

## 3. Interpolation for 2 <= m <= 4

Set \(p=m+2\in[4,6]\). The exact interpolation parameter between \(L^2\) and \(L^6\) is
\[
\theta=\frac{4-m}{2(m+2)},\qquad
\frac1{m+2}=\frac\theta2+\frac{1-\theta}{6}.
\]
Therefore
\[
\|\nabla W\|_{m+2}^{m+2}
\le \|\nabla W\|_2^{(4-m)/2}
      \|\nabla W\|_6^{3m/2}.
\]
Use the sharp scalar Sobolev inequality through Kato and Plancherel,
\[
\|\nabla W\|_6\le C_S\|\Delta W\|_2,
\qquad C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Writing \(X_* =\max_s\|\nabla W(s)\|_2\) and \(Y_* =\max_s\|\Delta W(s)\|_2\), (2) implies
\[
\overline{\int(\lambda-\tfrac14)_+^m|\Omega|^2}
\le
2(\tfrac23)^{m/2}C_S^{3m/2}
X_*^{(4-m)/2}Y_*^{3m/2}.
\]
Combining with (1):
\[
\boxed{
\frac{(\nu A)^m}{B^{m-1}}
\le
2(\tfrac23)^{m/2}C_S^{3m/2}
X_*^{(4-m)/2}Y_*^{3m/2},
\qquad 2\le m\le4.
}
\tag{3}
\]

The endpoints recover the quadratic and quartic Sobolev closures; \(m=3\) recovers the cubic closure. The continuum interpolates between an estimate involving both \(X_*\) and \(Y_*\) and the pure \(Y_*\) endpoint at \(m=4\).

## 4. Scope and limitations

All inequalities are conditional on the smoothness, decay, periodicity and exact averaged enstrophy identity of the candidate profile. They are necessary profile constraints only. They do not construct a profile, establish dynamical accessibility, prove stability, or imply unforced finite-time blow-up. The scalar whole-space Sobolev step must be modified appropriately for periodic domains and their low-frequency modes.

## 5. Reproducibility

Run `python3 -B research/check_continuous_strain_sobolev_closure.py`. The checker verifies interpolation exponents at rational sample orders and consistency of the endpoint exponents. It does not verify analytic profile hypotheses or a numerical certificate.
