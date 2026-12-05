# Simplified exact amplitude threshold

**Date:** 2026-12-05  
**Status:** algebraic simplification of the conditional periodic-profile bound; not a blow-up theorem.

The periodic-profile enstrophy estimate gives, at a period maximum and with
(r=Y_*/X_*>0),

[
X_* ge C_{GN}^{-3}
left(
u r^{1/2}+rac14r^{-3/2}ight).
]

The derivative of the expression in parentheses is

[
rac{
u}{2}r^{-1/2}-rac38r^{-5/2}.
]

It vanishes exactly when (r^2=3/(4
u)). Its second derivative at this
point is positive, so this is the unique global minimum (the expression
diverges at both endpoints (r\downarrow0) and (r\to\infty)).

Put (x=sqrt r). At the minimizer,
[

u=rac{3}{4x^4},qquad

u r^{1/2}+rac14r^{-3/2}
=rac{3}{4x^3}+rac{1}{4x^3}
=x^{-3}.
]
Since (x^{-3}=(4
u/3)^{3/4}), the threshold in the previous note has the
simpler exact form

[
oxed{
max_s|
abla W(s)|_2
ge
rac{1}{C_{GN}^3}left(rac{4
u}{3}ight)^{3/4}.
}
]

This is algebraically identical to the expanded coefficient in
`PERIODIC_PROFILE_AMPLITUDE_THRESHOLD.md`. It is easier to audit and makes
the viscosity dependence transparent.

The result remains conditional on the smoothness, periodicity, decay,
integration-by-parts hypotheses and the stated Gagliardo–Nirenberg inequality.
It does not construct a profile. In particular, the numerical value of
(C_{GN}) must be rigorously fixed in the exact vector/Hessian norm
convention before this becomes a numerical exclusion threshold.
