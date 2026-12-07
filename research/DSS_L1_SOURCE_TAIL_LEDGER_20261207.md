# DSS degree-one poloidal source/trace ledger

**Date:** 2026-12-07
**Status:** exact conditional mode calculation with a rational regression; no profile existence or blow-up claim.
**Parent:** `DSS_L1_PERIOD_AVERAGED_PROFILE_SOURCE_IDENTITY_20261207_GPT62.md`.

## 1. Exact radial mode identity

For a smooth divergence-free degree-one poloidal mode
[
W_{1p}=f(s,r)(acdotomega)omega
+g(s,r)
abla_S(acdotomega),
qquad g=f+rac r2 f_r,
]
the radial profile equation is
[
f_s-
u(f_{rr}+4r^{-1}f_r)+n_1
+rac12(rf)_r+(q_1)_r=0.
]
For a genuinely periodic profile, averaging over one similarity period gives
[
(rar f)'=2
u(ar f''+4r^{-1}ar f')
-2(ar n_1+ar q_1').
]
Define (S=ar n_1+ar q_1'). The degree-one full-ball momentum defect is
[
ar M_R^{(1p)}=-rac{2pi}{3}R^3(Rar f(R))'a
=-rac{4pi}{3}R^3{
u(ar f''+4R^{-1}ar f')-S}a.
]
Thus the boundary trace is governed by the *combined* viscous and nonlinear-plus-pressure source, not by the bulk Laplacian norm alone.

## 2. Power-law coefficient ledger

For (f(r)=c r^alpha), direct differentiation gives
[
(rf)'=(alpha+1)c r^alpha,
qquad
f''+4r^{-1}f'=alpha(alpha+3)c r^{alpha-2}.
]
The source required by the averaged equation is therefore
[
S_{m req}(r)=

ualpha(alpha+3)c r^{alpha-2}
-rac{alpha+1}{2}c r^alpha.
]
The scalar momentum defect (suppressing (2pi/3) and the direction (a)) is
[
D_R=-R^3(Rf(R))'=-(alpha+1)cR^{alpha+3}.
]

For the degree-(-1) leading tail, (alpha=-1), the drift and defect vanish identically, while
[
Delta_{m radial}f=-2c r^{-3},qquad
S_{m req}=-2
u c r^{-3}.
]
This identifies the exact (r^{-3}) nonlinear-plus-pressure coefficient required to balance the viscous contribution in the averaged mode equation. It does **not** show that the canonical pressure and nonlinear term of a candidate profile attain that coefficient.

For a subleading term (f=a r^{-1-delta}), (delta>0),
[
(rf)'=-delta a r^{-1-delta},
]
[
f''+4r^{-1}f'=(1+delta)(delta-2)a r^{-3-delta},
]
[
D_R=delta aR^{2-delta},
]
and
[
S_{m req}=

u(1+delta)(delta-2)a r^{-3-delta}
+rac{delta}{2}a r^{-1-delta}.
]
The source required by the profile equation therefore has a leading drift-matching term of order (r^{-1-delta}). For this fixed power tail, that term reproduces the nonvanishing or growing trace defect; it does not cancel it. A vanishing full-ball defect still requires delta>2, or a separately proved cancellation in the complete trace identity involving other modes and flux terms.

## 3. Two different decay gates

The square of the radial Laplacian tail is integrable at infinity exactly when
[
int^infty r^2 r^{-6-2delta},dr<infty,
qquad delta>-rac32,
]
for this particular radial Laplacian expression. However, the conditional *drift-remainder* (L^2) gate used in the tail-to-(H^2) argument concerns
[
mathcal L R=	frac12(R+rR_r)=O(r^{-1-delta}),
]
and requires
[
int^infty r^2r^{-2-2delta},dr<infty
quadLongleftrightarrowquad delta>rac12.
]
The degree-one full-ball trace defect vanishes only if (delta>2) for a nonzero pure power coefficient. At (delta=2) it is constant; for (0<delta<2) it grows.

Therefore the conditional interval (1/2<delta<2) passes the drift (L^2) gate but fails the momentum-trace gate. These are different functionals and cannot be substituted for one another.

## 4. What the new regression adds

`check_dss_l1_source_tail_ledger_20261207.py` uses exact rational arithmetic to test:
- the general signed power exponent formulas for the radial Laplacian, drift, source and trace;
- the degree-(-1) leading-tail coefficient;
- the subleading defect coefficient for several rational (delta);
- the distinct (delta>1/2) bulk-drift and (delta>2) boundary-trace thresholds;
- the non-vanishing borderline defect at (delta=2).

The test is an algebraic regression, not an interval certificate or PDE computation.

## 5. Next mathematical obligation

For the actual candidate profile, compute the period-averaged (l=1) coefficient of
[
S=igl((Wcdot
abla)Wigr)_{1,r}+partial_r q_1
]
using the canonical pressure reconstruction and all admissible harmonic modes. Determine whether its (r^{-1-delta}) coefficient cancels the subleading drift contribution and whether its (r^{-3}) coefficient matches the leading Landau-type viscous coefficient. The proof must state the angular action if DSS is periodic only up to rotation.

Until this coefficient is derived from the profile hypotheses, the trace limit remains open. No conclusion about existence or nonexistence of the Alpöge–Buckmaster profile follows from this ledger.
