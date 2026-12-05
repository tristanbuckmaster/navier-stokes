# Real-order strain-excess hierarchy and endpoint reduction

**Date:** 2026-12-05  
**Status:** conditional necessary profile inequalities; extends the moment order to every real \(m>1\), closes the range \(1<m\le4\) by Sobolev interpolation, and reduces the continuous family to two endpoint constraints.  
**Scope:** this is a profile obstruction/diagnostic. It does not construct a profile or prove finite-time blow-up.

## 1. Hypotheses and the threshold inequality

Let \(W(s,y)\) be a smooth, decaying, divergence-free similarity profile, periodic in similarity time \(s\), and define
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\Omega=\nabla\times W,\qquad
\lambda=\lambda_{\max}(S).
\]
Let the overbar denote the average over one similarity period, together with spatial integration. Set
\[
A=\overline{\|\nabla\Omega\|_2^2},\qquad
B=\overline{\|\Omega\|_2^2},
\]
and assume \(A,B>0\), all expressions below are finite, and the averaged vorticity-enstrophy identity holds:
\[
\overline{\int \Omega\cdot S\Omega}
=\nu A+\tfrac14B,\qquad \nu>0.
\]
Rayleigh's inequality \(\Omega\cdot S\Omega\le\lambda|\Omega|^2\) implies, for every \(z\ge0\),
\[
G(z):=\overline{\int(\lambda-\tfrac14-z)_+|\Omega|^2}
\ge \nu A-zB.
\tag{1}
\]

## 2. Moment hierarchy for every real order \(m>1\)

The threshold integration extends below order two. The exact requirement is \(m>1\), because \(z^{m-2}\) must be integrable at \(z=0\).

For \(y\ge0\), direct integration gives
\[
\int_0^\delta z^{m-2}(y-z)_+\,dz
\le \int_0^y z^{m-2}(y-z)\,dz
=\frac{y^m}{m(m-1)}.
\tag{2}
\]
Multiply (1) by \(z^{m-2}\), integrate from \(0\) to \(\delta>0\), and use Tonelli on the nonnegative left-hand integrand. With \(y=(\lambda-\tfrac14)_+\), (2) yields
\[
\frac1{m(m-1)}
\overline{\int(\lambda-\tfrac14)_+^m|\Omega|^2}
\ge
\frac{\nu A\,\delta^{m-1}}{m-1}
-\frac{B\,\delta^m}{m}.
\]
Therefore
\[
\boxed{
\overline{\int(\lambda-\tfrac14)_+^m|\Omega|^2}
\ge m\nu A\delta^{m-1}-(m-1)B\delta^m,
\qquad m>1.
}
\tag{3}
\]
The derivative of the right side is
\[
m(m-1)\delta^{m-2}(\nu A-B\delta).
\]
It is positive for \(0<\delta<\nu A/B\) and negative for \(\delta>\nu A/B\). Thus the unique maximum occurs at \(\delta_*=\nu A/B\), giving
\[
\boxed{
\overline{\int(\lambda-\tfrac14)_+^m|\Omega|^2}
\ge\frac{(\nu A)^m}{B^{m-1}},
\qquad m>1.
}
\tag{4}
\]
The endpoint \(m=1\) is excluded from the integral proof: the weight \(z^{-1}\) is not integrable at zero. The limiting inequality as \(m\downarrow1\) may nevertheless be taken after combining (4) with the continuous Sobolev upper bound below.

## 3. Sobolev closure for \(1<m\le4\)

Trace-freeness of \(S\) in three dimensions gives
\[
(\lambda_+)^2\le\tfrac23|S|_F^2.
\]
Writing \(\nabla W=S+K\) with \(K\) skew-symmetric, we have \(|S|_F\le|\nabla W|_F\) and \(|\Omega|^2=2|K|_F^2\le2|\nabla W|_F^2\). Hence for every \(m>1\),
\[
(\lambda-\tfrac14)_+^m|\Omega|^2
\le 2(\tfrac23)^{m/2}|\nabla W|_F^{m+2}.
\tag{5}
\]

Put \(p=m+2\). For \(1<m\le4\), \(3<p\le6\), and interpolation between \(L^2\) and \(L^6\) gives
\[
\|f\|_p^p
\le \|f\|_2^{(6-p)/2}\|f\|_6^{3(p-2)/2}.
\]
Kato's inequality, the sharp scalar Sobolev inequality in \(\mathbb R^3\), and Plancherel imply
\[
\|\nabla W\|_6\le C_S\|\Delta W\|_2,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Define
\[
X_*=\sup_s\|\nabla W(s)\|_2,\qquad
Y_*=\sup_s\|\Delta W(s)\|_2.
\]
Combining (4) and (5), and then using interpolation, gives the continuous family
\[
\boxed{
\frac{(\nu A)^m}{B^{m-1}}
\le
2(\tfrac23)^{m/2}C_S^{3m/2}
X_*^{(4-m)/2}Y_*^{3m/2},
\qquad 1<m\le4.
}
\tag{6}
\]
At \(m=4\), the \(X_*\) exponent vanishes. As \(m\downarrow1\), the limiting necessary inequality is
\[
\nu A\le
2\sqrt{\tfrac23}\,C_S^{3/2}X_*^{3/2}Y_*^{3/2}.
\tag{7}
\]
Equation (7) is obtained by continuity of the two sides of (6), not by asserting that the singular \(m=1\) threshold integral exists.

## 4. A two-endpoint reduction of the whole continuous family

The all-orders Sobolev condition can be compressed without losing information. Put
\[
C_0=\sqrt{\tfrac23}\,C_S^{3/2},\qquad
\rho=\frac{\nu A/B}{C_0\sqrt{Y_*^3/X_*}},\qquad
\kappa=\frac{B}{2X_*^2}.
\]
Since
\[
2(\tfrac23)^{m/2}C_S^{3m/2}
X_*^{(4-m)/2}Y_*^{3m/2}
=2X_*^2\left(C_0\sqrt{Y_*^3/X_*}\right)^m,
\]
(6) is equivalent to
\[
\kappa\rho^m\le1\qquad\text{for every }1<m\le4.
\tag{8}
\]
For fixed \(\rho>0\), the function \(m\mapsto\rho^m\) is monotone:
- if \(0<\rho\le1\), its supremum on \(1<m\le4\) is the limit \(\rho\) as \(m\downarrow1\);
- if \(\rho\ge1\), its maximum is \(\rho^4\) at \(m=4\).

Consequently the entire continuous family (8) is equivalent to the single endpoint condition
\[
\boxed{\kappa\max\{\rho,\rho^4\}\le1.}
\tag{9}
\]
This is an exact reduction, not an approximation. It says that intermediate moment orders cannot be the uniquely strongest member of this particular Sobolev-closed family: the controlling constraint is the \(m\downarrow1\) limit when \(\rho\le1\), and the quartic \(m=4\) endpoint when \(\rho\ge1\).

## 5. Reproducibility and limitations

Run python3 -B research/check_real_order_strain_excess_hierarchy.py.

The checker:
- uses exact rational arithmetic for integer-order moment optimization;
- checks the derivative sign factor and interpolation exponents at rational real-order samples without evaluating irrational fractional powers as binary floats;
- checks the two-endpoint reduction on rational test cases.

The inequalities are conditional on the smoothness, decay, period averaging, averaged enstrophy identity, and finite Sobolev norms stated above. They are necessary profile constraints only. They do not construct a profile, establish its dynamical accessibility, prove stability, or imply Navier–Stokes blow-up.
