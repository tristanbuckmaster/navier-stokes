# Quartic strain-excess endpoint: pure Laplacian profile bound

**Date:** 2026-12-05  
**Status:** conditional necessary inequality for smooth decaying similarity-periodic profiles; not a profile construction or blow-up theorem.

## 1. Quartic lower moment

Under the averaged enstrophy identity and notation in `ALL_ORDERS_STRAIN_EXCESS_MOMENT_HIERARCHY.md), the all-orders estimate at \(m=4\) gives
\[
\overline{\int(\lambda-\tfrac14)_+^4|\Omega|^2}
\ge \frac{(\nu A)^4}{B^3}.
\tag{1}
\]

## 2. Endpoint Sobolev upper bound

Since \(S\) is trace-free and symmetric in three dimensions,
\[
(\lambda)_+^2\le\frac23|S|_F^2.
\]
Using \(|\Omega|^2\le2|\nabla W|_F^2\), \(|S|_F\le|\nabla W|_F\), and \((\lambda-1/4)_+\le(\lambda)_+\),
\[
(\lambda-\tfrac14)_+^4|\Omega|^2
\le \frac89|\nabla W|_F^6.
\tag{2}
\]
The sharp scalar Sobolev inequality on \(\mathbb R^3\), applied to \(|\nabla W|_F\) via Kato's inequality, gives
\[
\|\nabla W\|_6\le C_S\|\Delta W\|_2,
\qquad C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Thus, with \(Y_* = \max_s\|\Delta W(s)\|_2\),
\[
\overline{\int(\lambda-\tfrac14)_+^4|\Omega|^2}
\le \frac89 C_S^6Y_*^6
=\frac{128}{243\pi^4}Y_*^6.
\tag{3}
\]
Combining (1) and (3) yields
\[
\boxed{
\frac{(\nu A)^4}{B^3}
\le \frac{128}{243\pi^4}Y_*^6.
}
\tag{4}
\]

Unlike the quadratic and cubic interpolation closures, this endpoint estimate contains no \(\|\nabla W\|_2\) factor: it uses the critical \(L^6\) Sobolev endpoint directly.

## 3. Limitations

The estimate is conditional on the smoothness, decay, periodicity and exact averaged enstrophy identity of the candidate profile. It is a necessary profile constraint, not an upper bound on \(Y_*\), a profile-exclusion result, or a dynamical blow-up theorem. Kato, the matrix inequalities and the Sobolev constant must be applied in the stated whole-space setting; periodic-domain versions require the appropriate mean/low-frequency treatment.

## 4. Reproducibility

Run `python3 -B research/check_quartic_strain_endpoint.py`. The checker verifies the exact matrix prefactor and Sobolev-constant simplification. It does not verify the analytic profile hypotheses or a numerical profile certificate.
