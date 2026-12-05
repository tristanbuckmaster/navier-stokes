# All-orders strain-excess moment hierarchy

**Date:** 2026-12-05  
**Status:** conditional necessary inequalities for smooth similarity-periodic profiles; not a profile construction or blow-up theorem.

## 1. Starting identity

Assume the averaged vorticity-enstrophy identity
\[
\overline{\int \Omega\cdot S\Omega}=\nu A+\tfrac14B,
\qquad A,B>0,
\]
with \(S\) symmetric trace-free, \(\lambda=\lambda_{\max}(S)\), and period averages understood. Rayleigh's inequality gives, for every \(s\ge0\),
\[
G(s):=\overline{\int(\lambda-\tfrac14-s)_+|\Omega|^2}
\ge \nu A-sB.
\tag{1}
\]

## 2. All real orders m >= 2

For any real \(m\ge2\) and cutoff \(\delta>0\), multiply (1) by \(s^{m-2}/\Gamma(m-1)\) and integrate from zero to \(\delta\). Tonelli's theorem applies because the integrand on the left is nonnegative. For every \(y\ge0\),
\[
\frac1{\Gamma(m-1)}\int_0^\delta s^{m-2}(y-s)_+\,ds
\le \frac{y^m}{\Gamma(m+1)}.
\]
Consequently,
\[
\frac1{\Gamma(m+1)}
\overline{\int(\lambda-\tfrac14)_+^m|\Omega|^2}
\ge
\frac{\nu A\,\delta^{m-1}}{\Gamma(m)}
-\frac{B\,\delta^m}{m\Gamma(m-1)}.
\]
Multiplying by \(\Gamma(m+1)\) and using \(\Gamma(m+1)=m\Gamma(m)\) gives
\[
\overline{\int(\lambda-\tfrac14)_+^m|\Omega|^2}
\ge m\nu A\delta^{m-1}-(m-1)B\delta^m.
\tag{2}
\]
The right-hand side is maximized at \(\delta=\nu A/B\), yielding
\[
\boxed{
\overline{\int(\lambda-\tfrac14)_+^m|\Omega|^2}
\ge \frac{(\nu A)^m}{B^{m-1}},
\qquad m\ge2.
}
\tag{3}
\]

No global pointwise strain cap is needed for this hierarchy. The cases \(m=2\) and \(m=3\) recover the quadratic and cubic estimates in the preceding research notes.

## 3. Equality and interpretation

The estimate follows from integrating a family of threshold inequalities. Equality in the integrated estimate would require simultaneous sharpness in the Rayleigh/enstrophy inequality and saturation of the truncated-integral bound over the relevant range; this is a restrictive condition, not an asserted property of any Navier–Stokes profile.

The family supplies necessary lower bounds on every strain-excess moment of order at least two. It does not by itself give an upper bound, construct a profile, prove dynamical accessibility, or establish finite-time blow-up. Combining (3) with independent Sobolev upper bounds may yield profile-exclusion criteria, but each such combination requires its own hypotheses and proof.

## 4. Reproducibility

Run `python3 -B research/check_all_orders_strain_excess_moments.py`. The checker verifies the exact polynomial threshold integral, the coefficient identity and the optimizer for integer orders 2 through 16 using rational arithmetic. It does not verify the analytic profile hypotheses or a numerical certificate.
