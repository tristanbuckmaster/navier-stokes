# Logarithmic-density angular tail criterion for strong-L3 divergence

**Date:** 2026-12-06
**Status:** exact conditional lemma; no Navier–Stokes profile or certificate is constructed.

## 1. Motivation

A pointwise lower bound on every sufficiently large sphere is stronger than necessary to force failure of strong L3. The polar-coordinate identity only needs a positive amount of angular mass on a set of radii having positive lower density in logarithmic radius.

For a measurable vector field W on {|y|>R0}, define
[
A(r)=int_{S^2}|rW(romega)|^3,domega.
]
Then
[
int_{R_0<|y|<R}|W(y)|^3,dy
=int_{R_0}^{R} A(r),rac{dr}{r}.
]

## 2. Logarithmic-density lemma

Let a*>0, and let E be a measurable subset of [R0,infinity). Suppose
[
A(r)ge a_*quad	ext{for a.e. }rin E,
]
and
[
delta_*:=liminf_{R	oinfty}
rac{int_{R_0}^{R}1_E(r),dr/r}{log(R/R_0)}>0.
]
Then
[
oxed{liminf_{R	oinfty}
rac{int_{R_0<|y|<R}|W(y)|^3,dy}{log(R/R_0)}
ge a_*delta_*>0.}
]
In particular, W is not in L3 outside R0.

**Proof.** By polar coordinates and nonnegativity,
[
int_{R_0<|y|<R}|W|^3dy
=int_{R_0}^{R}A(r)rac{dr}{r}
ge a_*int_{R_0}^{R}1_E(r)rac{dr}{r}.
]
Divide by log(R/R0) and take the lower limit. QED.

This strictly weakens the hypothesis A(r)>=a* for almost every sufficiently large r: it permits arbitrarily large gaps in radius, provided the good radii retain positive logarithmic density.

## 3. Geometric-shell corollary

Fix q>1, set R_n=R0 q^n, and define
[
m_n=int_{R_n}^{R_{n+1}}A(r)rac{dr}{r}.
]
If m_n>=m*>0 for every n>=n0, then
[
int_{R_0<|y|<R_N}|W|^3dyge (N-n_0)m_*,
]
and therefore
[
liminf_{N	oinfty}
rac{int_{R_0<|y|<R_N}|W|^3dy}{log(R_N/R_0)}
gerac{m_*}{log q}.
]
More generally, if the set of indices with m_n>=m* has lower asymptotic density theta>0, the right-hand side becomes theta m*/log(q).

This is a shell-average statement; it does not require a pointwise-in-radius lower bound.

## 4. Relevance to DSS certificate audits

The existing angular-tail criterion uses a nonzero strong L3(S2) leading coefficient, which yields a lower bound on A(r) at essentially every large radius. The present criterion allows a weaker certificate datum: positive logarithmic density of radii, or a positive lower density of geometric shells, on which angular mass is present.

For a candidate profile, define
[
m_n(s)=int_{q^nR_0}^{q^{n+1}R_0}
int_{S^2}|rW(s,romega)|^3,domega,rac{dr}{r}.
]
A uniform positive lower bound for m_n(s*) on all sufficiently large shells at one phase is enough to rule out strong L3 for that profile. Transfer to the physical solution still requires a separate convergence estimate in a topology strong enough to preserve the shell lower bound. Pointwise DSS alone does not provide that estimate.

This result does not imply weak-L3 is unbounded. An r^-1 upper tail is compatible with weak-L3 membership. Nor does strong-L3 divergence alone prove blow-up: it only blocks arguments that assume a finite strong-L3 norm.

## 5. Exact-rational finite-window checker

The companion checker evaluates lower bounds for logarithmic interval measure using
[
log x=2operatorname{artanh}rac{x-1}{x+1}
=2sum_{k=0}^{infty}rac{z^{2k+1}}{2k+1},
quad z=rac{x-1}{x+1}in[0,1).
]
Every finite partial sum is a rational lower bound. This makes finite-window arithmetic reproducible without floating point. The checker is an arithmetic regression only: it cannot certify the analytic hypothesis A(r)>=a* or an asymptotic lower-density hypothesis.

## 6. Application gates

1. Define A(r) using the candidate's exact profile normalization and domain.
2. Obtain a rigorous lower bound on angular mass over a measurable set of radii or geometric-shell integrals.
3. Prove positive lower logarithmic density; a finite sample of good shells is not enough.
4. For time-dependent profiles, state whether the bound is at one phase or uniformly over a phase set. Do not infer uniformity from pointwise DSS.
5. Verify that physical similarity reconstruction transfers the shell lower bound; profile convergence in a weaker topology may not suffice.
6. Keep this obstruction separate from certificate existence, profile existence, and the profile-to-blow-up implication.

**Conclusion.** Positive logarithmic density of angular L3 mass forces logarithmic divergence of the strong spatial L3 norm. This is a weaker, quantitative tail obstruction that can be tested against sparse-shell certificate data. It is conditional and does not construct a singular Navier–Stokes solution.
