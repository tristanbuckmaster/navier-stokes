# An explicit finite-length pure-swirl datum with positive quartic launch

Task: `NS-11-EXPLICIT-PURE-SWIRL-20261207-0640`. Date: 2026-12-07 UTC.
Base: `fd03f0d1f1d19048015df7f9c9aa712bc2db4818`.
Evidence: derived analytic theorem with exact-rational coefficient checks.
**This proves an initial derivative, not finite-time blowup.**

## 1. Explicit result

Put `s=x²+y²`, and choose the exact constants

\[
L=10^{13},\qquad S=\frac{5116873305}{4}.
\]

Define on physical `R³`

\[
\eta_0(x,y,z)=\sqrt S\,e^{-s/2-z^2/(2L^2)}
\sqrt{10+4s+81s^5+(9-4s)\cos z},
\qquad u_0=(-y\eta_0,x\eta_0,0).
\tag{1}
\]

For every viscosity `nu>0`, (1) is a smooth divergence-free finite-energy
initial datum for the unforced Navier--Stokes equations on `R³`. Its
quartic lifted compression, with canonical pressure, satisfies

\[
m_4(0)=0,\qquad
\boxed{m_4'(0)>\frac54\sqrt{\frac23}>1.}
\tag{2}
\]

The axial scale is intentionally extremely conservative. The proof uses
analytic estimates and a few rational moments; no grid of length `L` is
constructed and no large numerical simulation is needed. This explicit
choice removes the unspecified sufficiently-large-length parameter in the
companion pure-swirl positive-launch construction. It does not produce an
efficient blowup candidate or an explicit persistence time.

The square-root bracket is bounded below by1: its two extreme values in
`cos z` are `1+8s+81s⁵` and `19+81s⁵`. Thus it never vanishes. All its
derivatives and inverse powers needed in differentiating the square root
are bounded by polynomials in `x,y`; Gaussian factors then make `eta0` and
`u0` Schwartz. Dependence on `s` gives smoothness through the axis, and
`div(-y eta0,x eta0,0)=0` directly. Energy and all Sobolev norms are finite
for this fixed finite `L` and `S`, though no smallness is asserted.

## 2. The pure-swirl acceleration identity

Let `X in R⁴`, `r=|X|`, and use the usual radial lift plus `z` in `R⁵`.
For a pure-swirl initial velocity, set `f=eta0²`, `A=u^r/r`, and

\[
T=(-\partial_z^2)(-\Delta_5)^{-1},\qquad
\widehat{Tf}(\xi,\zeta)=\frac{\zeta^2}{|\xi|^2+\zeta^2}\widehat f(\xi,\zeta).
\]

The canonical pressure satisfies `Delta3 p=(2+r partial_r)f`.
Writing `Pi=p_r/r` and differentiating gives `Delta5 Pi=Delta4 f`,
hence `Pi-f=-Tf`. To fix the harmonic ambiguity, apply the physical
Leray projection to the Schwartz acceleration forcing `(x,y,0)f`.
Its planar component is in physical `L²`; the identity
`||A_t||²_L2(R5)=pi||(x,y,0)A_t||²_L2(R3)` places the scalar radial
acceleration in lifted `L²`. The multiplier `Tf` also lies there, so
their harmonic difference is zero. In particular `Pi=f-A_t` is in
lifted `L²`; pressure itself need not be Schwartz. The radial equation
gives `A_t=f-Pi` initially because `A=0`,
its spatial derivatives and meridional drift vanish. Therefore

\[
\boxed{m_4'(0)=-\frac{\int_{R^5}f^2Tf}{\int_{R^5}f^2}.}
\tag{3}
\]

The denominator is strictly positive. The viscosity term is exactly zero
at this initial pure-swirl slice; it is not discarded from an evolving
equation. Standard high-Sobolev local existence yields the actual classical
solution and its initial derivative. The companion Gaussian launch note
in [PR1630](https://github.com/MatthewUtzig/navier-stokes/pull/1630) supplies
the bounded physical-to-lift Sobolev argument showing these normalized
observables are continuously differentiable locally. It implies some
qualitative positive interval after (2), with no computable duration here.

Unlike its quartic analogue, the quadratic weighted launch is
`m2'(0)=-<f,Tf>/integral f<0` for this datum, since `T` is nonnegative
self-adjoint and `f` depends nontrivially on `z`. This distinction prevents
extrapolation of a quadratic energy sign to the quartic observer.

## 3. Quantitative modulation estimate

First take `S=1`. On `R⁴`, write

\[
h=e^{-r^2},\quad b=(9-4r^2)e^{-r^2}=(1-\Delta_4)h,
\quad a=(10+4r^2+81r^{10})e^{-r^2}.
\]

Let `phi(t)=exp(-t²)`. Then

\[
f_L(X,z)=\phi(z/L)[a(X)+b(X)\cos z],\qquad a>|b|\ge0.
\]

Use unitary Fourier transforms. For `rho=|xi|>0`, the multiplier
`M(rho,q)=q²/(rho²+q²)` obeys

\[
M(\rho,q)\le\frac{|q|}{2\rho},\qquad
|\partial_q M(\rho,q)|\le\rho^{-1}.
\tag{4}
\]

The first follows from `rho²+q²>=2rho|q|`. For the second, after
`t=|q|/rho`, `2t/(1+t²)²<=1`; subtracting gives the nonnegative
polynomial `t⁴+2(t-1/2)²+1/2`.

Pull back `z=L t`. The unmodulated term has multiplier `M(rho,zeta/L)`;
the two modulated terms have multipliers `M(rho,±1+zeta/L)` after removing
their phase. At frequency±1 the multiplier applied to `b` is exactly `h`.
Plancherel and (4), followed by the triangle inequality for the two
half-amplitude complex exponentials, give

\[
\|[T f_L](X,Lt)-\phi(t)h(X)\cos(Lt)\|_{L^2_{X,t}}
\le\frac{\|\phi'\|_2}{L}
\left(\frac12\|a\|_{\dot H^{-1}(R^4)}
+\|b\|_{\dot H^{-1}(R^4)}\right).
\tag{5}
\]

No high-frequency cutoff or pointwise Fourier approximation is used.
The `rho=0` set has measure zero. The norms are finite by the next bound.

In dimension4 Hardy's inequality has constant1:
`||v/r||2<=||grad v||2`. One direct proof expands
`0<=||grad v+(X/r²)v||2²=||grad v||2²-||v/r||2²` for smooth compactly
supported functions, then passes by density. Duality therefore gives

\[
\|g\|_{\dot H^{-1}(R^4)}\le\|r g\|_2.
\tag{6}
\]

Since `a>=|b|`,
`||f_L(X,Lt)²||2<=4||a²||2||phi²||2`. Pair (5) with this squared field:
the error in `L^-1 integral f_L² T f_L` is at most

\[
\frac{4\|a^2\|_2}{L}
\left(\frac12\|ra\|_2+\|rb\|_2\right)
\|\phi^2\|_2\|\phi'\|_2.
\tag{7}
\]

## 4. Exact main term and finite-L bound

Write `C3=integral phi³=sqrt(pi/3)`. Direct Gaussian Fourier integration
of the remaining cosines gives the main term divided by `C3`:

\[
I_{abh}(1+e^{-L^2/3})
+(I_{a^2h}+3I_{b^2h}/4)e^{-L^2/12}
+\frac14 I_{b^2h}e^{-3L^2/4}.
\]

In particular, its upper bound is

\[
I_{abh}+(I_{a^2h}+I_{b^2h})e^{-L^2/12}.
\tag{8}
\]

Here every `I` is its indicated `R⁴` integral; `I_abh<0` lets us drop
its additional negative oscillatory contribution. Since `e^-x<=1/x`
for `x>0`, the exponential in (8) is at most `12/L²`.

The radial measure is `dX=pi² s ds`. Polynomial multiplication and
`integral s^j exp(-k s) ds=j!/k^(j+1)` give exactly:

| Quantity divided by pi² | Exact value |
|---|---:|
| integral a b h | -10/27 |
| integral (a²+b²)h | 13334063/27 |
| integral a² | 1023374661/16 |
| integral a⁴ | 8394348333752417604465/67108864 |
| integral r²a² | 3069735701/8 |
| integral r²b² | 21/4 |

For the last three square-root norms, strict integer upper bounds after
removing their factor `pi` are respectively `11184165`, `19589`, and `3`.
The temporal norm ratio
`||phi²||2 ||phi'||2/C3=sqrt(3)/2^(3/4)` is less than2.
Consequently (7), after division by `pi² C3`, is bounded above by

\[
\frac{8(11184165)(19589/2+3)}{L}
=\frac{876614852700}{L}.
\]

Combining this with (8) proves the all-finite-L analytic estimate

\[
\boxed{\frac{\int f_L^2 T f_L}{L\pi^2\sqrt{\pi/3}}
\le-\frac{10}{27}
+\frac{12(13334063/27)}{L^2}
+\frac{876614852700}{L}.}
\tag{9}
\]

For the exact integer `L=10^13`, the right-hand side is

\[
-\frac{190828497442749999959997811}
{675000000000000000000000000}<-\frac14.
\]

This is an exact finite-length inequality, not a sampled asymptotic sign.
The loose bound at `L=10^12` is positive and supplies no conclusion; the
checker retains that negative control instead of promoting it.

## 5. Normalize the launch above one

Set `A2=1023374661/16` and `C2=sqrt(pi/2)`. Positivity and `a>=|b|` give

\[
0<\int f_L^2\le4L\pi^2 C2 A2.
\]

Equations (3) and (9) now give, for the unscaled datum,

\[
m_4'(0)>\frac{\sqrt{2/3}}{16A2}.
\]

Replacing `f_L` by `S f_L` multiplies this derivative by `S`, because
the numerator is cubic and the denominator quadratic. Our explicit choice
`S=20 A2=5116873305/4` therefore gives (2). The squared final lower bound
is exactly `25/24>1`. The initial meridional velocity remains zero.

## 6. Verification, dependencies and remaining gap

```bash
python3 -B research/test_q5_explicit_pure_swirl_launch.py
python3 -B -OO research/test_q5_explicit_pure_swirl_launch.py
python3 -B research/q5_explicit_pure_swirl_launch.py
```

Six tests check the independent radial-resolvent polynomial, every exact
moment, strict root caps, finite-L negativity, amplitude scaling arithmetic,
the insufficient smaller length, invalid inexact parameters and the stored
receipt. They operate on small integers/Fractions and do not run a PDE grid.
The complete analytic argument above is necessary: tests of the constants
alone do not prove the multiplier identity or the Navier--Stokes statement.

The companion pure-swirl construction supplies the qualitative long-cylinder
limit and the opposite quadratic/quartic initial signs. This note reproduces
the identities it needs and makes the length explicit. Standard classical
whole-space local existence is an external analytic dependency; no global
existence assumption or shape-preserving ansatz is made.

The missing implication remains a quantitative same-trajectory bound long
enough to force a scalar blowup contradiction. Here `m4(0)=0`; continuity
gives some later positive compression but no useful duration, coefficient
budget, recurrence, or singularity. This theorem rules out a universal
nonpositive quartic pure-swirl launch assertion. It does not rule out global
regularity or prove finite-time breakdown.
