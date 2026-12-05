# Uniform enstrophy barrier for backward discretely self-similar profiles

**Date:** 2026-12-05
**Status:** conditional necessary estimate; not a profile-existence theorem or a blow-up construction.
**Target:** smooth unforced three-dimensional incompressible Navier–Stokes on \(\mathbb R^3\).

## 1. Profile class and statement

Let \(W(s,y)\), \(q(s,y)\) solve
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with \(\nu>0\). Assume similarity-periodicity up to an orthogonal map:
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad P>0,\quad Q\in O(3),
\]
and uniform decay
\[
|\nabla^jW(s,y)|\le C(1+|y|)^{-1-j},\quad j=0,1,2,
\qquad |\nabla q(s,y)|\le C(1+|y|)^{-3}.
\]
Define
\[
X(s)=\|\nabla W(s)\|_2,\quad
Y(s)=\|\Delta W(s)\|_2,\quad
G(s)=X(s)^2.
\]

**Theorem (uniform necessary enstrophy barrier).** Every nonzero profile in this class satisfies
\[
\boxed{\displaystyle
\inf_{s\in\mathbb R}\|\nabla W(s)\|_{L^2(\mathbb R^3)}
\ge 3\sqrt6\,\pi\,\nu^{3/4}.}
\tag{1}
\]
This is a necessary bound on an exact profile, not evidence that the profile exists.

## 2. Pointwise profile enstrophy identity

The polynomial-tail cutoff audit
PERIODIC_PROFILE_ENSTROPHY_POLYNOMIAL_TAIL_AUDIT.md establishes
\(G\in C^1\) and, at every similarity time,
\[
\frac12G'(s)+\nu Y(s)^2+N(W(s))+\frac14X(s)^2=0,
\tag{2}
\]
where
\[
N(W)=\int_{\mathbb R^3}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy.
\]
The same audit justifies the pressure and nonlinear integrations by
parts under the stated tails. Orthogonal similarity-periodicity gives
\(G(s+P)=G(s)\).
## 3. Betchov/strain/Sobolev closure

Let \(S=(\nabla W+\nabla W^{\mathsf T})/2\) and
\(\omega=\nabla\times W\). The Betchov identity in the decaying
whole-space class gives
\[
N(W)=-\int\omega\cdot S\omega\,dy
=\frac43\int\operatorname{tr}(S^3)\,dy.
\]
The trace-free cubic inequality and sharp Sobolev interpolation give
\[
|N(W(s))|
\le C_{\rm str}X(s)^{3/2}Y(s)^{3/2},
\qquad
C_{\rm str}=\frac{2}{3^{9/4}\pi}.
\tag{3}
\]
The detailed Betchov and Sobolev derivations are recorded in
BETCHOV_CUBIC_STRAIN_MOMENT_OBSTRUCTION.md. The exact matrix sharpness,
scalar minimizer factorization and constant simplification are checked
in UNIFORM_ENSTROPHY_BARRIER_CONSTANT_AUDIT.md by
check_uniform_enstrophy_barrier_constant.py.

## 4. Differential sublevel exclusion

For \(X,Y>0\), put \(r=Y/X\). Then
\[
\frac{\nu Y^2+\frac14X^2}{X^{3/2}Y^{3/2}}
=\frac1X\left(\nu r^{1/2}+\frac14r^{-3/2}\right).
\]
Exact minimization gives
\[
\inf_{r>0}\left(\nu r^{1/2}+\frac14r^{-3/2}\right)
=\left(\frac{4\nu}{3}\right)^{3/4},
\]
with equality at \(r=\sqrt{3/(4\nu)}\). Consequently define
\[
X_{\rm c}
=C_{\rm str}^{-1}\left(\frac{4\nu}{3}\right)^{3/4}
=3\sqrt6\,\pi\,\nu^{3/4}.
\tag{4}
\]
Whenever \(0<X(s)<X_{\rm c}\), (3) implies
\[
\nu Y(s)^2+\frac14X(s)^2>|N(W(s))|.
\]
A nonzero decaying profile has \(Y(s)>0\) whenever \(X(s)>0\):
if \(\Delta W(s)=0\), then \(W(s)\) is harmonic and its decay
forces \(W(s)=0\). Equation (2) therefore yields
\[
\boxed{G'(s)<0\quad\hbox{whenever }0<G(s)<X_{\rm c}^2.}
\tag{5}
\]
## 5. Periodic conclusion, including zero slices

The scalar lemma in PERIODIC_SUBLEVEL_EXCLUSION_ZERO_SLICE.md
proves that a nonnegative \(C^1\), \(P\)-periodic function satisfying
\(G'<0\) whenever \(0<G<L\) is either identically zero or at least
\(L\) at every time. Its proof explicitly handles a zero minimum by
a first-crossing argument and does not assume forward uniqueness for
a profile with a non-\(L^2\) velocity tail.

Apply that lemma to (5) with \(L=X_{\rm c}^2\). If \(G\equiv0\),
then \(\nabla W\equiv0\), so spatial decay implies \(W\equiv0\).
Every nonzero profile therefore satisfies (1).

This is stronger than a peak-only constraint. It excludes any
nonzero profile in the stated class whose gradient norm dips below
the threshold at even one similarity time. The comparison with the
Betchov peak estimates is recorded in
BETCHOV_VS_UNIFORM_BARRIER_COMPARISON_20261205.md.

## 6. Conditional quantitative consequence for physical-time blow-up

Let \(\tau=T-t\) and suppose an exact solution is represented by
\[
u(t,x)=\tau^{-1/2}U\!\left(s,\frac{x}{\sqrt\tau}\right),
\qquad U(s,\cdot)=W(s,\cdot)+E(s,\cdot).
\]
If the separate profile-stability/localization theorem supplies
\[
\|\nabla_yE(s)\|_2\le C\tau^\kappa,\qquad C>0,\quad\kappa>0,
\]
then
\[
\|\nabla_xu(t)\|_2
=\tau^{-1/4}\|\nabla_yU(s)\|_2
\ge\tau^{-1/4}(X_{\rm c}-C\tau^\kappa).
\]
For \(C\tau^\kappa\le X_{\rm c}/2\), equivalently
\(\tau\le(X_{\rm c}/(2C))^{1/\kappa}\), this yields
\[
\boxed{\displaystyle
\|\nabla_xu(t)\|_2
\ge\frac{3\sqrt6\,\pi}{2}\nu^{3/4}(T-t)^{-1/4}.}
\tag{6}
\]
The companion checker check_uniform_dss_tracking_scaling.py
verifies the physical gradient exponent and the exact fourth-power
coefficient in (6).

## 7. Dependencies and limitations

This argument composes four separate audited ingredients:
1. Pointwise enstrophy identity and polynomial-tail cutoff control.
2. Betchov identity and strain/Sobolev cubic estimate.
3. Exact scalar minimization and sharp trace-free cubic constant.
4. Periodic sublevel exclusion, including the zero-minimum case.

The result does not supply the missing numerical profile certificate,
prove existence of a nonzero profile, establish the stability/tracking
hypothesis, or construct an unforced singular solution. Equation (6)
is conditional on those separate profile and stability theorems.
No claim of an unconditional Navier–Stokes blow-up proof is made.
