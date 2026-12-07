# A smooth pure-swirl datum with positive quartic launch

Date: 2026-12-07 UTC. Task: `NS-11-PURE-SWIRL-POSITIVE-LAUNCH-20261207-0634`.
Base: `cc98af0`.
Evidence: R1 exact existence theorem for actual unforced Navier--Stokes
initial data, with exact radial arithmetic checks. No sufficient positive
time duration, singularity, or blow-up conclusion is established.

## 1. Result

The quartic compressive observer can initially increase even when the
initial velocity has **zero meridional component**. The sign restriction
proved for spherically radial profiles and particular two-Gaussian families
does not extend to all smooth decaying pure-swirl profiles.

For `s=r^2`, define radial functions on `R^4`

\[
h=e^{-s},\qquad b_*=(9-4s)e^{-s},\qquad
a_*=(10+4s+81s^5)e^{-s}.
\tag{1}
\]

Here `a_*` and `b_*` are radial envelopes, not Gaussian width or velocity
amplitude parameters. For any finite `L>0` set

\[
F_L(r,z)=e^{-z^2/L^2}\,[a_*(r)+b_*(r)\cos z],\qquad
\eta_{0,L}=\sqrt{F_L},\qquad
u_{0,L}=(-x_2,x_1,0)\eta_{0,L}.
\tag{2}
\]

For every viscosity `nu>0`, there exists a finite `L_0` such that every
`L>L_0` gives a smooth, finite-energy, divergence-free, axisymmetric
Schwartz initial velocity on physical `R^3` whose actual local solution
satisfies

\[
\boxed{m_4(0)=0,\qquad m_4'(0)>0.}
\tag{3}
\]

Here `A=u^r/r`, smoothly extended across the axis, and

\[
Z_p=\int_{\mathbb R^5}|\eta|^p,\qquad
m_p=-Z_p^{-1}\int_{\mathbb R^5}A|\eta|^p,
\tag{4}
\]

for `p` in `{2,4}`, with the radial lift from `(r,z)` to `R^4 x R`. The observer is Eulerian,
global, and attached to this same actual solution. In fact

\[
\boxed{\lim_{L\to\infty}m_4'(0)
=\frac{160}{27631117629}\sqrt{\frac23}>0.}
\tag{5}
\]

The limit is approximately `4.72798295e-9` in the unit-amplitude convention
(2). It is a sign/existence construction, not an optimized numerical seed.
This note does not supply a numerical value of `L_0`. Each selected finite
`L` has finite energy; the infinite-cylinder profile used only in the
limit is not asserted to have finite energy.

The same seed has `m_2'(0)<0`. Thus two different normalized observers
initially move in opposite directions on the same solution. Positivity
of (3) does not establish any sustained Riccati inequality.

## 2. Admissibility and actual initial acceleration

The square root in (2) is regular everywhere because

\[
e^s(a_*+b_*)=19+81s^5,\qquad
e^s(a_*-b_*)=1+8s+81s^5.
\tag{6}
\]

Consequently `e^s(a_*+b_* cos z)>=1` for every `s>=0,z`. The square root
of this bracket is smooth in `s,z`; every derivative grows at most
polynomially in `r,z`, since the bracket is bounded below by one.
Multiplication by `exp(-r^2/2-z^2/(2L^2))` therefore makes the lifted
`eta` Schwartz. Its dependence on `r^2` gives a smooth axis extension.
The Cartesian velocity in (2) is Schwartz and divergence-free, with
zero radial and axial components and nonzero swirl.

Standard high-Sobolev local existence gives a unique smooth unforced
solution, with canonical whole-space pressure `p=RiRj(ui uj)` up to a
constant. Write `Pi=p_r/r`. At a pure-swirl initial time the radial
equation gives

\[
A_t(0)=F_L-\Pi_0.
\tag{7}
\]

The viscous term has no meridional component at this initial time:
`Delta3[(-x_2,x_1,0)eta]=(-x_2,x_1,0)Delta5 eta` remains azimuthal.
Equation (7) is therefore valid for every positive viscosity, without
replacing Navier--Stokes by Euler.

For completeness, pressure satisfies

\[
\Delta_3p=\operatorname{div}_3[(x_1,x_2,0)F_L]
=2F_L+r\partial_rF_L.
\]

Differentiating in `r` and dividing by `r` gives

\[
\Delta_5\Pi=\Delta_4F_L,\qquad
\Delta_5(F_L-\Pi)=\partial_z^2F_L.
\]

The unique lifted `L^2` solution is

\[
\boxed{A_t(0)=T F_L,\qquad
T=(-\partial_z^2)(-\Delta_5)^{-1},\qquad
\widehat{Tf}(k,\zeta)=\frac{\zeta^2}{|k|^2+\zeta^2}\widehat f(k,\zeta).}
\tag{8}
\]

One way to justify the stated `L^2` class without an assumption on
pressure decay is to apply the physical Leray projection to the
Schwartz forcing `(x_1,x_2,0)F_L`. Its radial vector component is in
physical `L^2`. For a radial scalar `v`,
`||v||_L2(R5)^2=pi||(x_1,x_2,0)v||_L2(R3)^2`; hence the scalar radial
acceleration is in lifted `L^2`. The Fourier multiplier in (8) also
lies in `L^2`, and their difference is an `L^2` harmonic function, zero.
All identities at `r=0` extend from their smooth radial forms.

At time zero `A=0`, so the differentiated density and denominator terms
in (4) vanish. Thus

\[
\boxed{m_4'(0)=-\frac{\int F_L^2 T F_L}{\int F_L^2},\qquad
m_2'(0)=-\frac{\int F_L T F_L}{\int F_L}<0.}
\tag{9}
\]

The strict quadratic sign follows from Plancherel: the multiplier of
`T` is positive off `zeta=0`, and a nonzero `L^2(R5)` function cannot
have Fourier support only on that measure-zero hyperplane. The cubic
pairing in the first formula has no corresponding projection-square
sign. We now prove that it is negative for the family (2).

The differentiations in (9) are legitimate on the actual local solution.
For example take `u in C_t H8(R3) intersect C1_t H6(R3)`. Rotational
symmetry persists by uniqueness. Reflection across a meridional plane,
followed by fixed Cartesian projections, extracts the swirl vector
`(-x_2,x_1,0)eta` and radial vector `(x_1,x_2,0)A`. These projections
are bounded in every physical Sobolev norm. The identities
`Delta3(v eta)=v Delta5 eta` and the corresponding `L^2` norm relation
give `eta,A in C_t H8(R5) intersect C1_t H6(R5)` by density and even
Sobolev norm equivalence. Since `H6(R5)` embeds into `L^infinity`, the
polynomial moments in (4) are continuously differentiable by Holder's
inequality; `Z_4(0)>0` persists locally. No Gaussian or Schwartz shape
is assumed to persist for positive times.

## 3. Long-cylinder Fourier limit on the whole space

Let `phi(t)=exp(-t^2)` and `phi_L(z)=phi(z/L)`. Direct differentiation
in four dimensions gives

\[
(1-\Delta_4)h=(9-4r^2)e^{-r^2}=b_*.
\tag{10}
\]

We claim the following strong normalized approximation on `R^5`:

\[
\frac1{\sqrt L}\left\|T F_L-\phi_L h\cos z\right\|_2\longrightarrow0.
\tag{11}
\]

Use unitary Fourier transforms separately in `x in R^4` and `z`.
For the unmodulated term, Plancherel and the substitution `tau=L*zeta`
give exactly

\[
\frac1L\|T(a_*\phi_L)\|_2^2
=\int |\widehat a_*(k)|^2|\widehat\phi(\tau)|^2
\left[\frac{(\tau/L)^2}{|k|^2+(\tau/L)^2}\right]^2\,dk\,d\tau
\longrightarrow0.
\tag{12}
\]

The multiplier tends to zero for `k!=0`, a full-measure set, and is
bounded by one. The dominating product is integrable because both
factors are `L^2` transforms.

For each sign, (10) gives
`hhat(k)=bhat_*(k)/(1+|k|^2)`. The same change of variables gives

\[
\begin{aligned}
&\frac1L\left\|T(b_*\phi_L e^{\pm iz})-h\phi_L e^{\pm iz}\right\|_2^2\\
&\quad=\int |\widehat b_*(k)|^2|\widehat\phi(\tau)|^2
\left[\frac{(\pm1+\tau/L)^2}{|k|^2+(\pm1+\tau/L)^2}
-\frac1{1+|k|^2}\right]^2\,dk\,d\tau\longrightarrow0.
\end{aligned}
\tag{13}
\]

Again dominated convergence applies. Taking the half-sum of the two
modulations and adding (12) proves (11). This is a whole-space Fourier
argument, not a periodic approximation or an assumption that an
infinite-cylinder solution exists.

Because `a_*>=|b_*|`,

\[
L^{-1/2}\|F_L^2\|_2
\le4\|a_*^2\|_{L^2(R4)}\|\phi^2\|_{L^2(R)}<\infty.
\]

Cauchy--Schwarz and (11) therefore allow replacement of `T F_L` by
`phi_L h cos z` in `L^{-1} integral F_L^2 T F_L`, with an error
tending to zero. Upon substituting `z=Lt`, Gaussian oscillatory
averaging yields

\[
\begin{aligned}
\frac1L\int F_L^2 T F_L
&\longrightarrow \left(\int\phi^3\right)\int_{R4}a_*b_*h,\\
\frac1L\int F_L^2
&\longrightarrow \left(\int\phi^2\right)
\int_{R4}(a_*^2+b_*^2/2).
\end{aligned}
\tag{14}
\]

For example `cos^2(Lt)` has average `1/2` while the odd powers in
the cubic pairing have zero average. Explicitly,
`integral exp(-3t^2) cos(nLt) dt=sqrt(pi/3)exp(-n^2 L^2/12)`, so
these limits follow directly, with no interchange of a nonintegrable
infinite-cylinder profile. Every radial factor is a polynomial times
a Gaussian and hence absolutely integrable.

## 4. Exact negative radial integral

The radial `R^4` measure is `pi^2 s ds`. Therefore

\[
\begin{aligned}
\pi^{-2}\int a_*b_*h
&=\int_0^\infty s(10+4s+81s^5)(9-4s)e^{-3s}\,ds\\
&=\frac{230}{27}+81\left(-\frac{80}{729}\right)
=-\frac{10}{27}<0.
\end{aligned}
\tag{15}
\]

For reference, the positive denominator is

\[
\pi^{-2}\int(a_*^2+b_*^2/2)=\frac{1023374727}{16}.
\tag{16}
\]

Both are exact factorial integrals
`integral_0^infinity s^j exp(-lambda*s) ds=j!/lambda^(j+1)`.
Since `integral phi^3/integral phi^2=sqrt(2/3)`, (9), (14)--(16)
prove (5). Strict negativity of the numerator limit and positivity
of the denominator limit prove (3) for every sufficiently large
finite `L`, completing the theorem.

Replacing `81` in (1) by any nonnegative `lambda` preserves (6),
with that coefficient substituted. The numerator in (15) becomes
`230/27-80lambda/729`; its sign is negative exactly when
`lambda>621/8`. The checker retains the zero and negative-limit cases
as controls. At the equality value this argument gives a zero limit,
and makes no sign assertion for finite `L`.

## 5. Scope, validation, and dependencies

The positive limit does not yet select a feasible finite-length DNS
domain. It also does not imply that the initial shape, its pressure
pairing, or a favorable source persists for a prescribed time.
The qualitative local solution and continuity give some nonzero time
with increasing positive `m_4`; there is no numerical lower bound for
that time. The same limitation applies to the initial Riccati excess,
which equals `m_4'(0)>0` because `m_4(0)=0`.

The proof resolves an initial sign question beyond the radial and
equal-width two-lobe families. It does not bypass the same-trajectory
persistence requirement in the blow-up program.

```bash
python3 -B research/test_q5_pure_swirl_positive_launch.py
python3 -B -OO research/test_q5_pure_swirl_positive_launch.py
python3 -B research/q5_pure_swirl_positive_launch.py
git diff --check
```

The eight tests check the original Cartesian Laplacian giving (10),
the strict square-root barrier, independently expanded factorial
integrals, the denominator and directed radical bounds, zero/negative
controls, radial measure and multiplier identities, invalid inputs,
scope flags, and exact JSON replay. No numerical evolution or fleet
compute is required. These arithmetic tests support the proof; the
Fourier convergence argument is analytic, not replaced by a test.

The physical pure-swirl projection identity and radial comparison
theorem can be compared with
`NS-11_RADIAL_SWIRL_INITIAL_ACCELERATION_20261207.md`; the identity
needed here is derived in Sections 2--3. The high-Sobolev observer
argument is also given in
`NS-11_GAUSSIAN_MERIDIONAL_POSITIVE_LAUNCH_20261207.md`, pinned at
published head `26283fa9dcc6810b716a58a7ad722d6a262e14e3` (PR #1630).
The external local-existence dependency is T. Kato, *Strong Lp-solutions
of the Navier--Stokes equation in Rm, with applications to weak
solutions*, Math. Z. 187 (1984), 471--480,
[primary scan](https://gdz.sub.uni-goettingen.de/fulltext/PPN266833020_0187/00000479?_format=xml).
