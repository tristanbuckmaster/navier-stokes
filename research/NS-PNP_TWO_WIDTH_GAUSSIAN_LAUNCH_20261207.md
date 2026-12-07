# Independent Gaussian widths: canonical pressure and exact launch search

Date: 2026-12-07 UTC. Task: `NS-PNP-TWO-WIDTH-LAUNCH-20261207-0626`.
Base: `2995ce1f2f4a648d14ffe2c4a9a4ca2dfebc3d36`.
Evidence: R1 exact initial-data formulas, with an independent analytic
derivation of pressure and viscosity and original-stress arithmetic checks.
The finite inventory and directed intervals are reproducible. **No numerical
or analytic persistence duration, global shape optimum, or blow-up is proved.**

## 1. Result and why the second width matters

The equal-width Gaussian family has a negative full pressure/swirl source.
That sign restriction is a property of that family, not a universal pressure
obstruction. Independent meridional and swirl widths give the explicit
admissible initial datum

\[
\eta_0=16e^{-q},\qquad \psi_0=256r^2z e^{-6q},\qquad q=r^2+z^2,
\]

with viscosity one and velocity convention
`ur=-psi_z/r, uz=psi_r/r, utheta=r*eta`. Its **canonical** pressure gives

\[
255<P_0=\langle p_r/r-\eta^2\rangle_4<256,\qquad
8700<f_0=m'_0-m_0^2<8701,
\]

\[
10.36<m_0<10.37,\qquad
\langle A^2\rangle_4=1376,\qquad
\langle p_r/r\rangle_{4,\mathrm{meridional}}=1920/7.
\]

Here `A=ur/r` and the subscript `4` denotes normalization by the lifted
quartic swirl density on `R^5`. These are initial values on the actual local
Navier--Stokes solution, with the full viscosity included. Positivity of
pressure at time zero is not propagated by a Gaussian ansatz.

A separate fixed-parameter search, `nu=beta=1,b=128,c=512`, considers exactly
the 64 width ratios `a/beta=j/4`, `j=1,...,64`. It certifies three different
winners. The decimals below describe the exact rational enclosures stored
in the receipt; they are not used for sign or ranking decisions.

| Ratio `a/beta` | Reason for inclusion | `m0` | `f0` | `f0/m0^2` | Conditional linear threshold |
| --- | --- | ---: | ---: | ---: | ---: |
| `1` | Equal-width comparison | 117.234361 | 1281.645332 | 0.093252 | 0.008280083 |
| `5/4` | Smallest conditional threshold on the grid | 98.830814 | 10119.460688 | 1.036031 | 0.007957235 |
| `2` | Simple two-width comparison | 61.932778 | 19236.171137 | 5.015076 | 0.008560122 |
| `9/4` | Largest absolute initial excess on the grid | 53.6870912, exact | 19486.355894 | 6.760688 | 0.008945284 |
| `14` | Largest relative initial excess on the grid | 1.324330 | 698.127055 | 398.054130 | 0.062769388 |

The conditional threshold assumes the initial excess remains a lower bound;
that assumption is **unproved**. In particular the large relative score at
ratio `14` does not give the best duration target. The positive-pressure
datum above uses `b=16`, so it is outside this fixed-`b=128` grid.

## 2. Theorem, domain, and admissibility

Take `nu,a,beta,b>0` and real `c`. On physical `R^3` set

\[
\eta=be^{-\beta q},\qquad
\psi=\frac c2 r^2z e^{-a q},
\]

\[
u^r=-\frac c2r(1-2az^2)e^{-a q},\quad
u^z=cz(1-ar^2)e^{-a q},\quad
u^\theta=br e^{-\beta q}.
\tag{1}
\]

The meridional Cartesian vector is
`c exp(-a q)(-x(1-2az^2)/2,-y(1-2az^2)/2,z(1-ar^2))`;
the swirl vector is `b exp(-beta q)(-y,x,0)`. Both are smooth through the
axis, Schwartz, and divergence-free. They are pointwise orthogonal and
have finite kinetic energy

\[
E_0=\frac{7c^2}{64a}\left(\frac\pi{2a}\right)^{3/2}
  +\frac{b^2}{4\beta}\left(\frac\pi{2\beta}\right)^{3/2}.
\tag{2}
\]

Use the unforced classical Navier--Stokes solution with this initial datum,
the canonical whole-space pressure `p=RiRj(ui uj)` up to an irrelevant
constant, and the radial lift to four radial dimensions plus `z`. Define

\[
Z=\int_{\mathbb R^5}\eta^4,
\quad \langle H\rangle_4=Z^{-1}\int_{\mathbb R^5}H\eta^4,
\quad m=-\langle A\rangle_4,\quad \Pi=p_r/r,
\quad P=\langle\Pi-\eta^2\rangle_4.
\]

At time zero `Z=b^4(pi/(4beta))^(5/2)>0`. The assumption `b>0` excludes
the zero-normalizer endpoint; algebraic limits at `b=0` do not define the
quartic observer. No boundary or external forcing is present.

Write

\[
\theta=\frac a\beta,\quad
\alpha=\frac{64}{(\theta+4)^{7/2}},\quad
R=\left(\frac2{\theta+2}\right)^{5/2},\quad
\kappa=\left(\frac23\right)^{5/2}.
\]

The exact launch formulas are

\[
\boxed{m_0=\alpha c,\qquad
\langle A^2\rangle_4=c^2R\frac{3\theta^2+8\theta+16}{16(\theta+2)^2},}
\tag{3}
\]

\[
\boxed{\langle\Pi\rangle_4
=c^2R\frac{7\theta^2-24\theta-48}{28(\theta+2)^2}
+\frac{4b^2}{5}\kappa,\qquad
P_0=c^2R\frac{7\theta^2-24\theta-48}{28(\theta+2)^2}
-\frac{b^2}{5}\kappa,}
\tag{4}
\]

\[
\boxed{\mathcal V_0=-\frac{70\nu\beta\theta}{\theta+4}m_0,}
\tag{5}
\]

\[
\boxed{f_0=m'_0-m_0^2
=c^2R\frac{175\theta^2+296\theta+592}{112(\theta+2)^2}
-\frac{b^2}{5}\kappa-7m_0^2
-\frac{70\nu\beta\theta}{\theta+4}m_0.}
\tag{6}
\]

Thus `m'_0=f_0+m_0^2`. Formula (4) includes the complete canonical pressure,
with no unspecified favorable-pressure hypothesis.

## 3. Moments and complete viscous contribution

The Gaussian weighting for `A` has rate `s=a+4beta`; for `A^2` it has
rate `2a+4beta`. Under an isotropic five-dimensional Gaussian of rate `s`,
`E z^2=1/(2s)`, `E z^4=3/(4s^2)`, `E q=5/(2s)`, and
`E(z^2 q)=7/(4s^2)`. Applying these to
`A=-(c/2)(1-2az^2)exp(-a q)` proves (3).

The lifted equations and the physical incompressibility identity give

\[
D_t\eta=\nu\Delta_5\eta-2A\eta,\qquad
D_tA=\nu\Delta_5A-A^2+\eta^2-\Pi,\qquad
\operatorname{div}_5U=2A.
\]

Writing `N=integral A eta^4` and integrating these equations gives

\[
\frac{Z'}Z=6m-12\nu I,\quad I=\langle|\nabla\eta|^2/\eta^2\rangle_4=5\beta/2,
\]

\[
\frac{N'}Z=-7\langle A^2\rangle_4-P
+\nu\langle\Delta_5 A\rangle_4
+4\nu\langle A\Delta_5\eta/\eta\rangle_4.
\]

The initial Gaussian integrals in the last line are exactly

\[
\langle\Delta_5 A\rangle_4=\frac{56a\beta}{a+4\beta}m_0,
\quad
\langle A\Delta_5\eta/\eta\rangle_4
=\frac{\beta m_0}{2}\left(15+\frac{7a}{a+4\beta}\right).
\tag{7}
\]

Differentiating `m=-N/Z` retains the additional term `12nu m I`.
Combining it with both terms in (7) yields exactly (5). This also proves
`m'=m^2+7 Var_4(A)+P+V`; substituting (3)--(5) gives (6).

An independent check uses the centered score
`W/eta^2=80beta^2 q-50beta`, whose quartic weighted mean is zero.
Since `V=-nu <(A+m)W/eta^2>4` and
`<Aq>4/<A>4=(10beta-a)/(4beta(a+4beta))`, the same result (5) follows.
The tests instead differentiate the five-dimensional polynomial Gaussian
before integrating it, independently checking both averages in (7).

## 4. Canonical pressure from the original stress

Let `F=(2+r partial_r)eta^4`. Physical integration by parts, with the
angular measures kept explicit, gives

\[
\langle\Pi\rangle_4=-\frac\pi Z\int_{\mathbb R^3}pF.
\tag{8}
\]

All test fields decay rapidly; the canonical pressure itself need not be
Gaussian or Schwartz. With Fourier convention
`fhat(k)=integral exp(-ik dot x)f(x) dx`, the test transform is

\[
\widehat F=b^4\left(\frac\pi{4\beta}\right)^{3/2}
\frac{k_x^2+k_y^2}{8\beta}e^{-|k|^2/(16\beta)}.
\]

Put `xi=k/sqrt(a)`, `S=xi_x^2+xi_y^2`, and `T=xi_z^2`. Transforming
the original Cartesian meridional stress in (1) and contracting it with
`k_i k_j` gives the common factor
`c^2(pi/(2a))^(3/2)exp(-|k|^2/(8a))` times

\[
Q_m(S,T)=\frac{S^2T-12S^2+ST^2-8ST+48S-32T^2+128T}{1024}.
\tag{9}
\]

The pressure transform has the additional multiplier `-1/|k|^2`.
In Parseval's pairing (8), the combined Gaussian gives `xi` coordinate
variance `v=8beta/(a+2beta)=8/(theta+2)`. Its elementary moments give

\[
\mathbb E_v\left[\frac{S Q_m}{S+T}\right]
=\frac{v^3}{128}-\frac{13v^2}{112}+\frac v8.
\tag{10}
\]

For example the inverse-radius monomial rule in three dimensions is

\[
\mathbb E_v\frac{\xi_x^{2i}\xi_y^{2j}\xi_z^{2k}}{|\xi|^2}
=v^{i+j+k-1}
\frac{(2i-1)!!(2j-1)!!(2k-1)!!}{2(i+j+k)+1}.
\]

The complete Parseval/normalizer prefactor relative to `c^2 R` is
`(theta+2)/4`. Combining it with (10) gives the meridional coefficient
in (4). The pure-swirl stress and its test have matching width `beta`,
so their pressure average remains `(4b^2/5)kappa`.

The cross-convection vector
`(u_mer dot grad)u_swirl+(u_swirl dot grad)u_mer` is purely azimuthal
with axisymmetric coefficient. Its divergence is zero. Hence the
double divergence of the cross stress is zero and canonical cross
pressure vanishes for **any two widths**. The tests additionally
contract every cross-stress Fourier component and obtain zero exactly.

The meridional pressure changes sign at
`theta=(12+4sqrt(30))/7`, approximately `4.844`. It is strictly positive
above that threshold for `c!=0`. Total `P` is positive precisely when
the positive meridional contribution exceeds `b^2 kappa/5`. For the
seed in Section 1,

\[
R=1/32,\quad \alpha=4\sqrt{10}/625,\quad
m_0^2=1073741824/10000000,\quad
P_0=1920/7-(256/5)\kappa,\quad \mathcal V_0=-42m_0.
\]

The exact radical receipt proves the displayed strict bounds, with
`f0` approximately `8700.8762438302` and `P0` approximately
`255.7058809775`.

## 5. Exact finite search and conditional duration comparisons

The checker represents every input and coefficient by `Fraction`.
For positive rational `x` and integer precision `d`, it sets
`j=isqrt(floor(x*10^(2d)))`; then `[j/10^d,(j+1)/10^d]` encloses
`sqrt(x)`, with a collapsed interval when the root is exact. All signs
and rankings use directed rational endpoints. No floating-point value
is rationalized or accepted as proof.

The explicit grid is `j/4`, `j=1,...,64`; it does not include every
positive shape ratio or vary the other parameters. Each claimed maximum
requires its lower endpoint to exceed every competing upper endpoint.
For the duration comparator, the direction is reversed and all positive
eligibility decisions must be certified. Ambiguous comparisons fail closed.
The generated JSON stores the entire inventory, individual enclosures,
winners and competitor bounds, and false persistence/blow-up flags.

For `m0>0,f0>0`, define only as a **conditional diagnostic**

\[
h_{\rm lin}=\frac2{m_0+\sqrt{m_0^2+4f_0/3}}.
\tag{11}
\]

If the actual same-trajectory excess were at least `f0` through a duration
`h>h_lin`, the linear Picone witness `phi=1-t/h` would give the
incompatible finite-continuation bound `m0<=1/h-f0*h/3`. Neither this
premise nor such a duration is established by an initial receipt.

There are two convenient exact future targets:

* At `a/beta=5/4,nu=beta=1,b=128,c=512`, the receipt gives
  `m0>494/5` and `f0>10119`. Proving `f(t)>=10119` on the actual smooth
  trajectory through `h=1/125` would give the witness cost
  `125-10119/375=12252/125`, below `494/5` by `98/125`.
* For the positive-pressure seed `a=6,beta=nu=1,b=16,c=512`, the receipt
  gives `m0>259/25` and `f0>8700`. Proving `f(t)>=8700` through `h=1/59`
  would give the cost `59-8700/177=581/59`, below `259/25` by `756/1475`.
  Its threshold in (11) is approximately `0.0168679334`.

These conditional inequalities presuppose the quartic observer is defined
on the same smooth solution. They are persistence goals, not achieved
evolution bounds. Positive initial swirl and ordinary local regularity
give a nonzero qualitative interval, without specifying its length.

The relative objective alone is insufficient: `m0` tends to zero as
`theta` tends to infinity. For fixed nonzero `b/c`, the adverse swirl term
eventually dominates and `f0` becomes negative. If swirl amplitude also
tends to zero sufficiently quickly, a large positive `f0/m0^2` can coexist
with `f0` tending to zero and an increasing conditional duration. This is
why the receipt reports absolute excess, relative excess, and duration
separately. Spatial NS scaling multiplies `a,beta,b,c` by `lambda^2`,
`m0` by `lambda^2`, `f0` by `lambda^4`, and durations by `lambda^-2`;
it does not improve a dimensionless persistence gap.

## 6. Validation, dependencies, and remaining gap

```bash
python3 -B research/test_q5_two_width_gaussian_launch.py
python3 -B -OO research/test_q5_two_width_gaussian_launch.py
python3 -B research/q5_two_width_gaussian_launch.py
git diff --check
```

The 11 tests check original velocity divergence, full Cartesian stress
contraction at unequal widths, cross-pressure cancellation, the pressure
test transform, direct lifted Laplacian moments, all viscous terms,
equal-width reduction, rational radical enclosures, all three finite-grid
objectives, the positive-pressure seed, conditional Picone margins,
scaling, invalid/degenerate inputs, and exact receipt replay. The 64-case
search took approximately `0.02` CPU seconds locally; it is not a measured
CPU bottleneck and no Zig port or fleet workload was needed.

The prior single-width launch is pinned at
published head `26283fa9dcc6810b716a58a7ad722d6a262e14e3` (PR #1630), in
`NS-11_GAUSSIAN_MERIDIONAL_POSITIVE_LAUNCH_20261207.md`. Equations (3)--(6)
reduce to its coefficients at `a=beta`. Its Section 6 supplies the
high-Sobolev continuity argument for the quartic observer; the same bounded
reflection projection and identity `Delta3(v h)=v Delta5 h`, for the
planar vector `v=(x,y,0)` or `v=(-y,x,0)`, apply to (1).
For physical `u in C_t H8 intersect C1_t H6`, the lifted `eta,A` have the
same temporal/Sobolev regularity, hence `Z,N,m` are `C1` while `Z>0`.
No preservation of a Gaussian shape or Schwartz decay is used.

The standard whole-space local solution theory is an external dependency:
T. Kato, *Strong Lp-solutions of the Navier--Stokes equation in Rm,
with applications to weak solutions*, Math. Z. 187 (1984), 471--480,
[primary scan](https://gdz.sub.uni-goettingen.de/fulltext/PPN266833020_0187/00000479?_format=xml).
The pressure-test normalization can also be compared with
`NS-11_PRESSURE_TEST_STRESS_DUALITY_20261207.md` at
published head `f2cc52390c41451897d647f98416431f33cf8a69` (PR #1624); the required identity and
pressure calculation are reproduced here.

Independent mathematical review derived the pressure coefficient and
the entire viscosity without reading the implementation. The remaining
decisive implication is quantitative control of the full excess on the
same evolving solution for a sufficient duration. Neither positive
canonical pressure at launch nor a finite shape-search winner supplies it.
