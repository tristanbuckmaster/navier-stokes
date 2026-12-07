# Twisted DSS leading-tail rigidity: the inverse-radius vector must be fixed by the orthogonal monodromy

Date: 2026-12-07  
Status: exact conditional asymptotic rigidity lemma; no profile is constructed.

Let the degree-one poloidal radial coefficient be a vector A(s,r), and suppose it obeys the projected profile equation
\[
\partial_s A-\nu L_1A+N+\tfrac12(rA)_r+H=0,
\qquad L_1A=A_{rr}+4r^{-1}A_r,
\tag{1}
\]
where N and H are the degree-one radial coefficients of the nonlinear term and canonical pressure gradient. Assume a fixed orthogonal DSS action
\[
A(s+P,r)=Q A(s,r),\qquad Q^TQ=I.
\tag{2}
\]

## Tail hypotheses

On one similarity-time period, assume uniformly in s that
\[
A(s,r)=\frac{c(s)}r+O(r^{-1-\delta}),\quad
\partial_sA=\frac{c'(s)}r+O(r^{-1-\delta}),
\]
for some δ>0, with differentiated radial remainders sufficient to give
\[
L_1A=O(r^{-3})+O(r^{-3-\delta}),\quad
(rA)_r=O(r^{-1-\delta}).
\]
Assume also the nonlinear-plus-pressure coefficient satisfies
\[
N(s,r)+H(s,r)=O(r^{-3})
\]
uniformly over the period. This last condition is consistent with a smooth inverse-radius velocity tail whose gradient is O(r^-2), but must be verified for the canonical pressure of the actual profile.

## Rigidity conclusion

Multiply (1) by r and let r tend to infinity. Every term except r∂_sA tends to zero under the stated hypotheses, while r∂_sA tends to c'(s). Hence
\[
c'(s)=0.
\]
Thus c(s) is constant in similarity time. The twisted recurrence (2) then implies
\[
\boxed{Qc=c.}
\]
The leading inverse-radius vector must lie in the fixed subspace of the orthogonal monodromy. In particular:
- a quarter-turn about an axis permits only a tail coefficient parallel to that axis;
- a reflection permits only coefficients in its fixed plane;
- an orthogonal action with no fixed vector forces the entire degree-one r^-1 coefficient to vanish.

This is also the leading-order compatibility condition behind the monodromy term in the period-averaged defect identity: a non-fixed r^-1 coefficient would create an O(r^-1) endpoint mismatch, which cannot be balanced by O(r^-3) viscosity, convection and pressure terms.

## Scope

The result is conditional on a differentiable uniform tail expansion and the O(r^-3) nonlinear/pressure projection. A velocity upper bound O(r^-1) alone does not establish these assumptions. The lemma does not rule out subleading twisted tails, other angular modes, or a pressure term with a slower tail. It is not a blow-up proof; it is a falsifiable restriction on any candidate twisted DSS profile.
