# Quartic strain-excess moment: pure Laplacian closure

**Date:** 2026-12-05  
**Status:** conditional necessary inequality for smooth similarity-periodic profiles; not a profile construction or blow-up theorem.

## 1. Cap-free quartic lower moment

Assume the averaged vorticity identity and notation of SOBOLEV_STRAIN_MOMENT_CLOSURE.md:
\[
\overline{\int\Omega\cdot S\Omega}=\nu A+\tfrac14B,
\qquad A,B>0.
\]
For every \(s\ge0\), the Rayleigh inequality gives
\[
\overline{\int(\lambda-\tfrac14-s)_+|\Omega|^2}
\ge\nu A-sB.
\]
Multiply by \(s^2\) and integrate over \(0\le s\le\delta\). Since
\[
\int_0^\delta s^2(y-s)_+\,ds
\le\int_0^y s^2(y-s)\,ds=\frac{y^4}{12},
\]
Tonelli yields
\[
\frac1{12}\overline{\int(\lambda-\tfrac14)_+^4|\Omega|^2}
\ge\frac13\nu A\delta^3-\frac14B\delta^4.
\]
The right side is maximized at \(\delta=\nu A/B\), giving
\[
\boxed{
\overline{\int(\lambda-\tfrac14)_+^4|\Omega|^2}
\ge\frac{\nu^4A^4}{B^3}.
}
\tag{1}
\]
The truncated-integral argument requires no global pointwise strain cap.

## 2. Pointwise estimate and Sobolev endpoint

Trace-freeness of \(S\) gives
\[
(\lambda)_+^2\le\frac23|S|_F^2.
\]
Since \(|S|_F\le|\nabla W|_F\) and \(|\Omega|^2\le2|\nabla W|_F^2\),
\[
(\lambda-\tfrac14)_+^4|\Omega|^2
\le 2\left(\frac23\right)^2|\nabla W|_F^6.
\]
The sharp scalar Sobolev inequality and Kato's inequality imply
\[
\|\nabla W\|_6\le C_S\|\nabla^2W\|_2
=C_S\|\Delta W\|_2,
\qquad C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},
\]
where the last equality follows from Plancherel for divergence-free decaying fields. Thus
\[
\overline{\int(\lambda-\tfrac14)_+^4|\Omega|^2}
\le\frac89 C_S^6Y_*^6
=\frac{128}{243\pi^4}Y_*^6.
\]
Combining with (1) yields
\[
\boxed{
\frac{\nu^4A^4}{B^3}
\le\frac{128}{243\pi^4}Y_*^6.
}
\tag{2}
\]

## 3. Interpretation and limitations

- This is a necessary condition for profiles satisfying the smoothness, decay, periodicity, and averaged-enstrophy hypotheses.
- It removes the peak \(L^2\) gradient quantity \(X_*\) entirely, at the cost of a sixth power of the peak Laplacian norm.
- It does not construct a profile, prove stability, or establish finite-time blow-up.
- The Sobolev constant is the sharp scalar three-dimensional constant; Kato and Plancherel are required to apply it to the matrix gradient.
- The exact-rational checker validates the threshold optimization and rational coefficient factors, not the analytic hypotheses or a numerical certificate.

## 4. Reproducibility

Run: python3 research/check_quartic_strain_moment_closure.py
