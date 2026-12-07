# Gaussian meridional/swirl data with a positive Q5 Riccati excess

Date: 2026-12-07 UTC. Task: `NS-11-GAUSSIAN-MERIDIONAL-LAUNCH-20261207-0557`.
Base: `06caf16f333955de4093850b92609e154bbc2596`.
Evidence: R1 explicit admissible initial datum, canonical pressure and exact
initial derivative, with independent original-stress Fourier reproduction.
The positive excess persists qualitatively on the actual local solution.
**No quantitative persistence time or finite-time blow-up is proved.**

## 1. Concrete result

Use viscosity `nu=1`. In cylindrical coordinates let

\[
\eta_0=128e^{-(r^2+z^2)},\qquad
\psi_0=256r^2z e^{-(r^2+z^2)},
\]

\[
u_0^r=-\psi_{0,z}/r,
\qquad u_0^z=\psi_{0,r}/r,
\qquad u_0^\theta=r\eta_0.
\tag{1}
\]

These are smooth, divergence-free, axisymmetric finite-energy initial
data on `R^3`, including the axis. On the corresponding local classical
unforced Navier--Stokes solution define the lifted quartic compression

\[
Z(t)=\int_{\mathbb R^5}\eta(t)^4,
\quad A=u^r/r,\quad
m(t)=-\frac{\int_{\mathbb R^5}A(t)\eta(t)^4}{Z(t)}.
\tag{2}
\]

At time zero, with the **canonical pressure of (1)** and the full viscous
term retained, directed rational bounds prove

\[
\boxed{117<m(0)<118,\qquad
15025<m'(0)<15026,\qquad
1281<m'(0)-m(0)^2<1282.}
\tag{3}
\]

There is a nonzero interval `[0,delta]` on the actual local solution on
which `Z>0`, `m>117` and `m'-m^2>1281`. Section 6 proves this by
high-Sobolev continuity without assuming that the velocity stays Schwartz
or that its shape stays Gaussian. The argument provides **no numerical
lower bound on delta**.

The new information is the canonical-pressure launch derivative and
strict excess for an actual admissible datum outside the excluded
zero-meridional pure-swirl family. The Gaussian streamfunction itself is
standard and already occurs in open PR #396, which studies a different
rational-core swirl and a prescribed-pressure residual. This note does
not assert a new streamfunction or merge that residual ansatz. It solves
the pressure-Poisson pairing for the Gaussian-swirl initial field below.

## 2. A four-parameter family and admissibility

Let `nu,b,beta>0` and `c` real. Set

\[
g=e^{-\beta(r^2+z^2)},\quad
\eta=bg,\quad \psi=\frac c2r^2zg,
\]

\[
u^r=-\frac c2r(1-2\beta z^2)g,\quad
u^z=cz(1-\beta r^2)g,\quad u^\theta=brg.
\tag{4}
\]

In Cartesian physical coordinates this is the polynomial Gaussian

\[
u=g\left(-\frac c2x(1-2\beta z^2)-by,
          -\frac c2y(1-2\beta z^2)+bx,
          cz(1-\beta(x^2+y^2))\right).
\tag{5}
\]

Thus there is no axis singularity. The streamfunction formula gives
`(r u^r)_r/r+u^z_z=0`; the swirl is also divergence-free. Formula (5)
is Schwartz and belongs to every physical `H^k`. Meridional and swirl
velocities are pointwise orthogonal. Direct Gaussian integration gives

\[
\boxed{E(0)=\frac12\int_{\mathbb R^3}|u|^2
=\left(\frac\pi{2\beta}\right)^{3/2}
\frac1\beta\left(\frac{7c^2}{64}+\frac{b^2}{4}\right).}
\tag{6}
\]

For (1), `beta=nu=1,c=512,b=128`, so
`E(0)=32768 (pi/2)^(3/2)`. Its magnitude is finite; no small-data
assumption is imposed. NS spatial scaling can change this energy while
preserving the sign of the dimensionally scaled launch excess.

Standard local well-posedness for smooth Sobolev data gives a unique
classical unforced solution on some interval. For the function-space
argument below one can take
`u in C([0,T0];H^8(R^3)) intersect C^1([0,T0];H^6(R^3))`, after
shortening the interval. Rotation invariance and uniqueness preserve
axisymmetry. This local existence statement is a standard external
dependency, not established by the Gaussian algebra; see Kato's
whole-space local theory [4]. No lower bound for `T0` is used here.

The requirement `b>0` is important: at `b=0`, the normalizer `Z` is zero
and (2) is undefined. Some formulas have an algebraic limit as `b` tends
to zero, but the zero-swirl endpoint is not a valid quartic observer.

## 3. Exact lifted moments and the viscous term

Introduce two fixed dimensionless Gaussian ratios

\[
\chi=\left(\frac45\right)^{5/2},\qquad
\kappa=\left(\frac23\right)^{5/2}=\frac{4\sqrt6}{27},\qquad
\alpha=\frac25\chi=\frac{64\sqrt5}{625}.
\]

In the five-dimensional lift,

\[
Z=b^4\left(\frac\pi{4\beta}\right)^{5/2},\quad
A=-\frac c2(1-2\beta z^2)g.
\]

The Gaussian with exponent `5beta` has axial variance `1/(10beta)`;
the one with exponent `6beta` has variance `1/(12beta)`. Hence

\[
\boxed{m_0=\alpha c,\quad
\langle A^2\rangle_4=\frac{3c^2}{16}\kappa,\quad
\operatorname{Var}_4(A)=\frac{3c^2}{16}\kappa-\alpha^2c^2.}
\tag{7}
\]

Also

\[
I=Z^{-1}\int\eta^2|\nabla\eta|^2=\frac{5\beta}{2},\qquad
\frac W{\eta^2}=80\beta^2|X|^2-50\beta,
\tag{8}
\]

where `W` is the centered curvature expression from the merged quartic
receiver. Its exact whole-viscosity identity is

\[
\mathcal V=-\nu\left\langle (A+m)\frac W{\eta^2}\right\rangle_4.
\]

The score `W/eta^2` has zero weighted mean. Gaussian moments in (8)
then give

\[
\boxed{\mathcal V_0=-\frac{28}{5}\nu\beta c\chi
=-14\nu\beta m_0.}
\tag{9}
\]

No viscous term is discarded. An independent direct differentiation of
the normalized moments is recorded in Section 5.

## 4. Canonical pressure from the original Cartesian stress

Pressure is determined by

\[
p=\sum_{i,j}R_iR_j(u_i u_j),\qquad -\Delta p=\partial_i\partial_j(u_i u_j),
\quad \Pi=p_r/r.
\tag{10}
\]

For `F=(2+r partial_r)eta^4`, physical/lifted integration by parts gives

\[
\langle\Pi\rangle_4=-\frac\pi Z\int_{\mathbb R^3}pF.
\tag{11}
\]

The pressure-test identity is derived in [2]; it also follows directly
by testing `grad p` against `(x eta^4,y eta^4,0)`. All fields in the
test are rapidly decaying, so the axis/infinity boundary terms vanish.
The canonical pressure need not itself be Gaussian or Schwartz.

Spatial rescaling reduces this calculation to `beta=1`. Use Fourier
convention `fhat(k)=integral exp(-ik dot x) f(x) dx`. Write

\[
s=k_x^2+k_y^2,\quad t=k_z^2,\quad q^2=s+t.
\]

Divide the stress transform by the common Gaussian factor
`(pi/2)^(3/2) exp(-q^2/8)`. Direct differentiation of that Gaussian
transforms every monomial of (5). For unit meridional and swirl
amplitudes, contraction with `k_i k_j` gives, respectively,

\[
Q_m=\frac{s^2t-12s^2+st^2-8st+48s-32t^2+128t}{1024},
\quad Q_s=\frac s4,\quad Q_{ms}=0.
\tag{12}
\]

Here `Q_ms` is the sum of both cross stresses, not one off-diagonal
entry. Its vanishing is independently checked from all Cartesian
components. It also follows by reflecting a meridional/axisymmetric
field, which reverses the swirl sign while leaving scalar axisymmetric
pressure unchanged. Thus there is no term proportional to `bc`.

The pressure transform is the negative of this contraction divided by
`q^2`. The test transform is

\[
\widehat F=b^4(\pi/4)^{3/2}\frac s8e^{-q^2/16}.
\]

Apply Parseval and normalize by `Z=b^4 pi^(5/2)/32`. If `E_G` denotes
expectation under the isotropic Gaussian with coordinate variance `8/3`,
the exact remaining normalization is

\[
\boxed{\frac{\langle\Pi\rangle_4}{\kappa}
=\frac34\,\mathbb E_G\left[
\frac s{q^2}(c^2Q_m+b^2Q_s)\right].}
\tag{13}
\]

For reproducibility, every required inverse-radius moment is rational:
with `a,b,d` nonnegative integers and `n=a+b+d`,

\[
\mathbb E_G\left[\frac{k_x^{2a}k_y^{2b}k_z^{2d}}{|k|^2}\right]
=\left(\frac83\right)^{n-1}
\frac{(2a-1)!!(2b-1)!!(2d-1)!!}{2n+1}.
\tag{14}
\]

Odd monomials vanish and `(-1)!!=1`. Formula (14) follows by radial
Gaussian integration and the uniform spherical monomial average.
It is finite also for `n=0` in three dimensions. Substitution of (12)
gives

\[
\mathbb E_G[sQ_m/q^2]=-\frac{65}{189},\qquad
\mathbb E_G[sQ_s/q^2]=\frac{16}{15}.
\]

Consequently

\[
\boxed{\langle\Pi\rangle_4
=\left(-\frac{65c^2}{252}+\frac{4b^2}{5}\right)\kappa,\qquad
P_0=\left(-\frac{65c^2}{252}-\frac{b^2}{5}\right)\kappa.}
\tag{15}
\]

The subtraction uses `\langle eta^2\rangle_4=b^2 kappa`. In this
family the total pressure/swirl source is always negative when `b>0`;
the positive launch excess comes from strain variance overcoming that
source and the entire viscosity. The calculation supplies no favorable
pressure assumption. The master independently reconstructed (12)--(15)
from the original stress, separately from the checker in this branch.

## 5. Full initial derivative and exact strict inequalities

The actual quartic moment identity is

\[
m'=m^2+7\operatorname{Var}_4(A)+P+\mathcal V.
\]

Combining (7), (9), and (15) yields

\[
\boxed{m'_0=
\left(\frac{1063c^2}{1008}-\frac{b^2}{5}\right)\kappa
-6\alpha^2c^2-14\nu\beta\alpha c,}
\tag{16}
\]

\[
\boxed{f_0:=m'_0-m_0^2=
\left(\frac{1063c^2}{1008}-\frac{b^2}{5}\right)\kappa
-7\alpha^2c^2-14\nu\beta\alpha c.}
\tag{17}
\]

As a separate normalization/sign check, let `N=integral A eta^4`.
The lifted PDE and `div_5 U=2A` give directly

\[
\frac{Z'}Z=6m-12\nu I,
\quad
\frac{N'}Z=-7\langle A^2\rangle_4-P
+\nu\langle\Delta_5A\rangle_4
+4\nu\langle A\Delta_5\eta/\eta\rangle_4.
\tag{18}
\]

For (4), the two last spatial averages are
`(112/25)c beta chi` and `(82/25)c beta chi`. Differentiating
`m=-N/Z` gives the coefficient `-28/5` of `nu beta c chi`, agreeing
with (9), and then (16). The checker obtains these averages from
independent Gaussian moments.

For the useful fixed ratio `b=c/4` with `c>0`, put

\[
K=\frac{1313}{1260}\kappa-7\alpha^2
=\frac{1313\sqrt6}{8505}-\frac{28672}{78125}>0.
\]

Then `f_0=c(Kc-14alpha nu beta)`. The exact launch threshold is
`c/(nu beta)>14alpha/K`, which lies strictly between `287` and `288`.
This is a threshold within this specified initial family, not an
evolution criterion. The unit-viscosity choices `c=287,b=287/4` and
`c=288,b=72` have opposite excess signs. The more robust choice in
(1) has excess greater than `1281`.

No floating-point sign test is needed. For example exact squaring proves

\[
\frac{2236067}{10^6}<\sqrt5<\frac{2236068}{10^6},\qquad
\frac{2449489}{10^6}<\sqrt6<\frac{2449490}{10^6}.
\]

Substituting with the correct coefficient signs into (16)--(17) at
`nu=beta=1,b=128,c=512` gives the directed excess bounds

\[
\frac{3041333075968}{2373046875}
<f_0<\frac{21290015980544}{16611328125}.
\]

The left fraction exceeds `1281`; the right is below `1282`.
The same brackets yield (3). The executable receipt uses twelve decimal
places of **rational** square-root brackets obtained by integer square
root, with no floating-point arithmetic. Approximate values for orientation
are `m_0=117.23436078`, `m'_0=15025.54067901`, and `f_0=1281.64533181`.

## 6. Qualitative persistence on the actual local solution

The initial calculation alone must not be propagated by keeping a
Gaussian shape. Instead use the actual high-Sobolev local solution.
Here is an explicit justification that the lifted observables are
continuously differentiable near zero.

Let `R=diag(1,-1,1)` act on physical vectors and coordinates. On
axisymmetric fields the fixed bounded linear projection

\[
w(x)=\tfrac12[u(x)-R u(Rx)]
\]

is exactly the swirl `(-y,x,0)eta`. The complementary reflection
projection followed by the constant planar component projection is
the radial meridional vector `v=(x,y,0)A`. Both operations are bounded
on every physical `H^k` and commute with time differentiation.

For an axisymmetric scalar `h(r,z)` and either planar vector
`a(x,y)=(-y,x,0)` or `(x,y,0)`, Cartesian differentiation gives

\[
\Delta_3(a h)=a\Delta_5h,\qquad
\|\Delta_5^j h\|_{L^2(\mathbb R^5)}^2
=\pi\|\Delta_3^j(a h)\|_{L^2(\mathbb R^3)}^2.
\tag{19}
\]

The identity iterates for integer `j>=0`; the norm factor follows from
the angular measures and `|a|=r`. The usual full-space Fourier
equivalence of `H^(2j)` with the `L^2` and `Delta^j` norms makes these
bounded maps from the projected axisymmetric vector space into the
scalar radial lift. Density or the smooth local solution justifies
(19) beyond Schwartz fields.

It follows from `u in C_t H^8 intersect C^1_t H^6` that

\[
\eta,A\in C_tH^8(\mathbb R^5)\cap C_t^1H^6(\mathbb R^5).
\]

In five dimensions `H^6` embeds into `L^infinity`, and its `L^2` and
`L^infinity` bounds imply `L^4` control. Thus `Z=integral eta^4` and
`N=integral A eta^4` are `C^1`: their derivatives are
`4 integral eta^3 eta_t` and
`integral A_t eta^4+4 integral A eta^3 eta_t`, with continuous
integrable products by Holder. Since `Z(0)>0`, it stays positive on
a smaller interval. Therefore `m=-N/Z` is `C^1`, and `m'-m^2` is
continuous there. The strict bounds at zero give the asserted
nonzero `delta` with `m>117` and `m'-m^2>1281`.

This is a local actual-trajectory conclusion, not a prescribed Gaussian
flow. It gives neither the size of the interval nor a control beyond
it. There is no premise that all of the physical velocity or pressure
retains rapid spatial decay.

## 7. A precise next persistence target

In these unit-normalized coordinates, suppose one could prove on the
same solution, for every smooth time up to `h=1/120`, that

\[
m'(t)-m(t)^2\ge1281.
\tag{20}
\]

Use the linear Picone witness `phi(t)=1-120t`. Finite continuation
through `h` would require

\[
m(0)\le\int_0^h(\phi'^2-1281\phi^2)
=120-\frac{1281}{360}=\frac{13973}{120}<117.
\]

This contradicts (3), with the conservative strict margin `67/120`.
Thus (20) is a concrete sufficient persistence target for this datum.
The statement is conditional: continuity in Section 6 does **not** give
`delta>=1/120`, and no bound (20) has been proved for that duration.
The exact full source to track is the combination of pressure, strain
variance, and viscosity in (17), not just a positive initial derivative
or one separately favorable term.

## 8. Validation, dependencies, and limits

```bash
python3 -B research/test_q5_gaussian_meridional_launch.py
python3 -B -OO research/test_q5_gaussian_meridional_launch.py
python3 -B research/q5_gaussian_meridional_launch.py
git diff --check
```

Nine tests pass. The standard-library checker differentiates the
original polynomial-Gaussian stress in Fourier space, derives (12),
checks the cross term and both pressure coefficients, independently
integrates the physical kinetic energy, checks the normalized moment
derivative and full viscosity, proves the strict inequalities through
rational radicals, checks the `287/288` threshold controls, and verifies
NS scaling. The generated JSON records parameters, all source terms,
directed bounds, and explicit false duration/blow-up flags.

1. Pinned-base `NS-11_CENTERED_CURVATURE_RECEIVER_20261207.md`:
   exact quartic identity and division-free whole-viscosity formula.
2. `NS-11_PRESSURE_TEST_STRESS_DUALITY_20261207.md`, source commit
   `7de58e3802c0fcf219ae62cb812130cc60813d01`: physical/lifted
   pressure-test identity. The necessary normalization and canonical
   pressure calculation are reproduced above rather than assumed.
3. [Open PR #396](https://github.com/MatthewUtzig/navier-stokes/pull/396):
   prior use of the Gaussian meridional streamfunction for a different
   shrinking-core residual audit. It is historical overlap, not a
   dependency proving persistence of the present datum.
4. T. Kato, *Strong Lp-solutions of the Navier--Stokes equation in Rm,
   with applications to weak solutions*, Math. Z. 187 (1984), 471--480,
   [DOI](https://doi.org/10.1007/BF01174182),
   [primary scan](https://gdz.sub.uni-goettingen.de/fulltext/PPN266833020_0187/00000479?_format=xml):
   standard whole-space local solution theory; smooth Sobolev data
   admit the classical high-regularity specialization used here.

The remaining decisive gap is quantitative persistence of the full
same-trajectory Riccati excess long enough to reach the scalar
contradiction. The explicit datum and local interval are an actual
launch result. They do not show a profile persists, a finite-time
singularity occurs, or any global regularity statement is false.
