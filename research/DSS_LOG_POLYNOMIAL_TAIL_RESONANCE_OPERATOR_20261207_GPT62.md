# Log-polynomial DSS tails: exact radial source operator

**Date:** 2026-12-07
**Status:** exact finite-dimensional identity; conditional asymptotic diagnostic, not a profile construction.

## 1. Radial operator in logarithmic coordinates

For the degree-one poloidal radial coefficient, use
\[
S=\nu L_5 f-\frac12(rf)',\qquad
L_5=\partial_r^2+\frac4r\partial_r.
\]
Set \(y=\log r\), and write one tail as
\[
f_{\delta,P}(r)=r^{-1-\delta}P(\log r),
\]
where \(P\) is a polynomial. With \(D=\partial_y\), the identities
\[
r^2L_5=D(D+3),\qquad r\partial_r=D
\]
give the exact formula
\[
\boxed{
S_{\delta,P}
=\nu r^{-3-\delta}(D-2+\delta)(D+1+\delta)P(y)
+\frac12r^{-1-\delta}(\delta-D)P(y).
}
\tag{1}
\]
The two terms have different radial powers. Formula (1) is exact, not merely leading-order notation.

For a finite sum of tails, terms at radial exponent \(r^{-1-\sigma}\) receive drift from the \(\delta=\sigma\) polynomial and viscosity from the \(\delta=\sigma-2\) polynomial:
\[
\boxed{
C_\sigma(y)=\frac12(\sigma-D)P_\sigma(y)
+\nu(D+\sigma-4)(D+\sigma-1)P_{\sigma-2}(y)
-2\nu A\,\mathbf 1_{\{\sigma=2\}}.
}
\tag{2}
\]
Here absent polynomials are zero, and the leading term \(A/r\) is included separately.

## 2. Logarithms change the resonance conditions

For a pure power, the degree-one viscous coefficient vanishes at \(\delta=2\). But for a logarithmic tail \(P(y)=b_0+b_1y+\cdots\), the derivative terms in (1) need not vanish. In particular,
\[
(D)(D+3)P
=P''+3P'
\]
at \(\delta=2\). Thus
\[
L_5(r^{-3}P(\log r))=r^{-5}(P''+3P').
\]
A constant \(P\) is annihilated, while a nonconstant polynomial is generally not.

Likewise the similarity drift is
\[
-\frac12(rf)'=\frac12r^{-3}(2P-P')
\]
for \(\delta=2\). Therefore the constant-tail cancellation \(B_2=2\nu A\) from the pure-power calculation is only the constant-polynomial special case. A log-polynomial correction changes the entire coefficient polynomial and must be matched coefficient by coefficient.

## 3. Finite triangular recurrence

If a proposed finite asymptotic expansion has exponents in a two-step chain and its source is required to vanish at a given power, equation (2) yields the polynomial recurrence
\[
(\sigma-D)P_\sigma
=-2\nu(D+\sigma-4)(D+\sigma-1)P_{\sigma-2}
+4\nu A\,\mathbf 1_{\{\sigma=2\}}.
\tag{3}
\]
This is an identity in the polynomial ring. Since \(\sigma-D\) is invertible on polynomials whenever \(\sigma\ne0\), the recurrence determines \(P_\sigma\) uniquely from the preceding polynomial (and the leading source at \(\sigma=2\)). At \(\sigma=0\), constants lie in the kernel and a compatibility condition is required.

This gives a precise test for whether logarithmic corrections can repair a power-tail source mismatch. It does not establish that the resulting expansion converges, belongs to the required function space, or satisfies the full nonlinear pressure-coupled equation.

## 4. What this adds to the finite-tail hierarchy

The pure-power hierarchy checks only scalar coefficients. Equations (1)–(3) upgrade that test to finite log-polynomial tails, which are especially relevant when pressure or an elliptic inversion produces resonant logarithms. The calculation prevents incorrectly excluding a candidate merely because a pure-power ansatz fails, while also preventing an arbitrary logarithm from being inserted without satisfying the full coefficient recurrence.

## 5. Required checks on an actual DSS candidate

1. Derive its asymptotic exponents and log-polynomial coefficients from the profile equations.
2. Apply (2) to every radial power, including pressure and nonlinear source terms.
3. Check the polynomial recurrence (3) and all resonant compatibility conditions.
4. Separately check momentum-trace decay and the phasewise Floquet boundary defect.
5. For an infinite expansion, prove uniform remainder and differentiated-remainder bounds before passing coefficientwise identities to a limit.

**Scope:** exact linear radial-operator algebra only. No existence of a DSS profile, blow-up, or global-regularity theorem is claimed.
