# Renormalized energy–dilation cancellation for critical self-similar tails

**Date:** 2026-12-05  
**Status:** exact leading-order identity and conditional renormalized limit; not a profile-existence theorem.  
**Relation:** refinement of `CUTOFF_PROFILE_ENERGY_IDENTITY.md`, especially its leading dilation-flux calculation.

## 1. Setup

Let `W(s,y)` be a smooth divergence-free solution of the three-dimensional unforced similarity-profile equation, periodic in `s` up to a fixed orthogonal spatial isometry. Let `chi in C_c^infinity([0,infinity))` be radial, equal to one on `[0,1]` and zero on `[2,infinity)`, and put `chi_R(r)=chi(r/R)`.

The localized energy identity in `CUTOFF_PROFILE_ENERGY_IDENTITY.md` contains the two terms

\[
-\frac14 E_R(s)-\frac14 D_R(s),
\qquad
E_R=\int \chi_R^2|W|^2\,dy,
\qquad
D_R=\int |W|^2 y\cdot\nabla(\chi_R^2)\,dy.
\]

The purpose here is to keep these two terms together. Treating the dilation flux `D_R` as an independent error misses a leading cancellation.

## 2. Leading-order cancellation

Assume a uniform angular far-field expansion
\[
W(s,r\theta)=r^{-1}A(s,\theta)+o(r^{-1})
\]
as `r to infinity`, uniformly for `s` in one period and `theta in S^2`. Define
\[
M(s)=\int_{\mathbb S^2}|A(s,\theta)|^2\,d\theta,
\quad
I_\chi=\int_0^\infty\chi(\rho)^2\,d\rho,
\quad
J_\chi=\int_0^\infty\rho(\chi(\rho)^2)'\,d\rho.
\]

Spherical coordinates and `r=R rho` give
\[
E_R(s)=R I_\chi M(s)+o(R),
\qquad
D_R(s)=R J_\chi M(s)+o(R).
\]
Integration by parts, using compact support and `chi(0)=1`, yields
\[
J_\chi=[\rho\chi(\rho)^2]_0^\infty-I_\chi=-I_\chi.
\]
Therefore
\[
\boxed{E_R(s)+D_R(s)=o(R).}
\]
In particular, the order-`R` contribution of the truncated kinetic energy cancels exactly with the order-`R` similarity-dilation flux in the localized identity:
\[
-\tfrac14 E_R-\tfrac14D_R=o(R).
\]

This is the expected cancellation for a degree-`-1` velocity tail. The order-`R` dilation flux is real, but it is not by itself an obstruction: it cancels the order-`R` part of `E_R`.
## 3. Finite renormalized limit under a sharper remainder

Suppose, more strongly, that for some delta > 1,
\[
W(s,r\theta)=r^{-1}A(s,\theta)+O(r^{-1-\delta})
\]
uniformly in s and theta. Then
\[
r^2|W(s,r\theta)|^2-|A(s,\theta)|^2=O(r^{-\delta}),
\]
which is integrable in dr dtheta at infinity.

Set
\[
F_\chi(\rho)=\chi(\rho)^2+\rho(\chi(\rho)^2)'.
\]
Since the integral of F_chi from zero to infinity is [rho chi(rho)^2] at the endpoints, it is zero. The leading angular term can therefore be subtracted exactly:
\[
E_R+D_R
=\int_{\mathbb S^2}\int_0^\infty
\big(r^2|W(s,r\theta)|^2-|A(s,\theta)|^2\big)
F_\chi(r/R)\,dr\,d\theta.
\]
The function F_chi is bounded and tends pointwise to one at every fixed radius. Dominated convergence therefore gives the finite, cutoff-independent limit
\[
\mathcal R(s)=\lim_{R\to\infty}(E_R+D_R)
=\int_{\mathbb S^2}\int_0^\infty
\big(r^2|W(s,r\theta)|^2-|A(s,\theta)|^2\big)\,dr\,d\theta.
\]

The threshold delta > 1 is substantive. The same pointwise remainder estimate only gives E_R+D_R = O(log R) when delta = 1, and O(R^(1-delta)) when 0 < delta < 1. With only an o(r^-1) velocity remainder and no rate, one gets the leading o(R) cancellation but not necessarily a finite limit.

## 4. Period-averaged necessary identity

Assume additionally the bounds W = O(r^-1), nabla W = O(r^-2), and q = O(r^-2), uniformly over one similarity period. In the finite-radius localized identity:

- the convection flux is O(R^-1);
- the pressure flux is O(R^-1);
- the diffusion cross term is O(R^-1);
- the integral of chi_R^2 |nabla W|^2 converges to ||nabla W(s)||_2^2;
- periodicity up to an orthogonal isometry makes the period average of E_R'(s) equal to zero.

Consequently, if the renormalized limit above exists, period averaging and then taking R to infinity yields
\[
\boxed{
\frac1P\int_0^P\mathcal R(s)\,ds
=4\nu\,\frac1P\int_0^P\|\nabla W(s)\|_2^2\,ds.
}
\]
Here nu = 1 is the normalization in the cited cutoff identity; the displayed factor nu records the general-viscosity version. Thus the renormalized far-field energy must have a strictly positive period average for a nonconstant profile.

This is a necessary condition under the stated stronger asymptotic assumptions. It is not a contradiction and does not construct a profile.

## 5. Research consequences

1. Any asymptotic or interval certificate should evaluate E_R and D_R together, not attempt to discard D_R separately.
2. A leading r^-1 A(s,theta) tail automatically cancels the order-R part of the similarity energy term.
3. A finite cutoff-independent remainder requires more than the upper bound |W| <= C/r; one sufficient condition is a uniform O(r^-1-delta) remainder with delta > 1.
4. If the certificate supplies only a weaker tail, a logarithmic or sublinear renormalization must be analyzed explicitly.
5. The positive renormalized identity is a candidate-profile consistency check, complementary to the period-averaged enstrophy identity in PERIODIC_SELF_SIMILAR_ENSTROPHY_BALANCE.md.

## 6. Exact coefficient regression

The script check_profile_dilation_energy_cancellation.py verifies J_chi = -I_chi using exact rational polynomial integration for both a cubic and the quintic cutoff used in CUTOFF_PROFILE_ENERGY_IDENTITY.md. This checks the cutoff coefficients, not the far-field expansion or existence of a Navier-Stokes profile.

**Conclusion:** the critical r^-1 tail does not leave an uncancelled order-R energy obstruction. The kinetic-energy truncation and similarity-dilation flux cancel at leading order. Under a sufficiently strong next-order decay, the remaining finite part is cutoff-independent and is fixed by the period-averaged enstrophy.
