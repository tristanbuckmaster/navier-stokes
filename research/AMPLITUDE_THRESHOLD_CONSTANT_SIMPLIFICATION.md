# Simplified exact amplitude threshold

**Date:** 2026-12-05

**Status:** algebraic simplification of the conditional periodic-profile bound; not a blow-up theorem.

The periodic-profile enstrophy estimate, evaluated at a similarity-time maximum, gives
\[
X_* \ge C_{GN}^{-3}
\left(\nu r^{1/2}+\frac14r^{-3/2}\right),
\qquad r=\frac{Y_*}{X_*}>0,
\]
where \(X_*=\max_s\|\nabla W(s)\|_2\), \(Y_*=\|\Delta W(s_*)\|_2\), and \(C_{GN}\) is the constant in the stated Gagliardo–Nirenberg inequality.

Define
\[
f(r)=\nu r^{1/2}+\frac14r^{-3/2}.
\]
Then
\[
f'(r)=\frac{\nu}{2}r^{-1/2}-\frac38r^{-5/2}.
\]
The unique critical point satisfies
\[
r_*^2=\frac{3}{4\nu}.
\]
It is the global minimum because \(f(r)\) diverges as \(r\downarrow0\) and as \(r\to\infty\), and
\[
f''(r_*)>0.
\]

Set \(x=\sqrt{r_*}\). The stationary relation is
\[
\nu=\frac{3}{4x^4}.
\]
Therefore
\[
f(r_*)=\nu x+\frac{1}{4x^3}
=\frac{3}{4x^3}+\frac{1}{4x^3}
=x^{-3}
=\left(\frac{4\nu}{3}\right)^{3/4}.
\]
The threshold consequently has the simpler exact form
\[
\boxed{
\max_s\|\nabla W(s)\|_2
\ge
\frac{1}{C_{GN}^{3}}
\left(\frac{4\nu}{3}\right)^{3/4}.
}
\]

This is algebraically identical to the expanded coefficient in PERIODIC_PROFILE_AMPLITUDE_THRESHOLD.md. The simplification makes the viscosity dependence transparent and is easier to audit.

The result remains conditional on the profile smoothness, similarity-time periodicity, spatial decay, integration-by-parts hypotheses, and the stated Gagliardo–Nirenberg inequality. It does not construct a profile. A numerical exclusion threshold additionally requires a rigorous value of \(C_{GN}\) for the exact vector and full-Hessian norm convention used.
