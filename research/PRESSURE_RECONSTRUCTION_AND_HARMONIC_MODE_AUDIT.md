# Pressure reconstruction and harmonic-mode audit for DSS profiles

**Date:** 2026-12-05

**Status:** exact Hodge/Fourier identities and a conditional pressure reconstruction  
**Target:** ensure that vorticity-form profile verification is equivalent to the full velocity equation, including pressure and harmonic modes.

## 1. Profile residual before pressure

For a divergence-free profile W, define
\[
F=\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W.
\]
The full profile equation is
\[
F+\nabla q=0.
\tag{1}
\]
Taking curl eliminates pressure:
\[
\nabla\times F=0.
\tag{2}
\]
Equation (2) is necessary. Whether it is sufficient depends on the domain and the behavior at infinity.

## 2. Whole-space pressure reconstruction

On R³, a smooth curl-free vector field is locally a gradient; since R³
is simply connected, it is globally a gradient. Suppose, in addition,
that uniformly in s,
\[
|F(s,y)|\le C(1+|y|)^{-3}.
\tag{3}
\]
The potential has a finite limit at spatial infinity, which can be
normalized to zero. For y≠0, define
\[
q(s,y)=\int_1^\infty F(s,ty)\cdot y\,dt.
\tag{4}
\]
Because curl F=0, this path integral is the negative of the normalized
potential and satisfies
\[
\nabla_y q=-F.
\]
Moreover, for |y|≥1,
\[
|q(s,y)|
\le C|y|\int_1^\infty(1+t|y|)^{-3}\,dt
\le C'(1+|y|)^{-2}.
\tag{5}
\]
The formula extends smoothly through the origin by the global potential.
Thus, under the stated smoothness and decay, the curl-free condition
reconstructs a pressure with the expected O(|y|^-2) tail, unique up to
an additive function of s.

The decay hypothesis is material: without a condition at infinity,
the pressure normalization and the exclusion of non-decaying harmonic
components are not automatic.

## 3. Leray projection and the exact negative-order identity

For F in L²(R³), let P be the Leray projection onto divergence-free
vector fields. At each nonzero Fourier frequency,
\[
\widehat{\mathbb PF}(\xi)
=\left(I-\frac{\xi\otimes\xi}{|\xi|^2}\right)\widehat F(\xi),
\qquad
\widehat{\nabla\times F}(\xi)=i\xi\times\widehat F(\xi).
\]
The perpendicular and cross-product magnitudes give
\[
|\widehat{\mathbb PF}(\xi)|^2
=\frac{|\widehat{\nabla\times F}(\xi)|^2}{|\xi|^2}.
\]
By Plancherel,
\[
\boxed{\|\mathbb PF\|_{L^2(\mathbb R^3)}
=\|\nabla\times F\|_{\dot H^{-1}(\mathbb R^3)}.}
\tag{6}
\]
Thus the curl residual in \(\dot H^{-1}\) is exactly the solenoidal
velocity-equation residual in L², modulo pressure. This is a sharper
statement than simply saying that curl eliminates pressure.

There are two distinct residual norms relevant to the existing
enstrophy audit:
- \(\|\nabla\times F\|_{\dot H^{-1}}\) controls
  \(\|\mathbb PF\|_2\), i.e. the full velocity equation modulo pressure.
- \(\|\nabla\times F\|_2\) controls the enstrophy pairing
  \(\langle\nabla\times F,\Omega\rangle\) against \(\Omega\in L^2\).

A small residual in one norm must not be reported as a bound in the
other without an additional estimate.

## 4. Periodic domains have a harmonic zero mode

On a flat torus T³, the Hodge decomposition of a smooth vector field is
\[
F=\nabla\psi+h+\text{(non-gradient, divergence-free modes)},
\]
where h is the spatial mean, a constant vector. If curl F=0, the
non-gradient, non-harmonic part vanishes, but h need not vanish.
Therefore a periodic pressure satisfying \(F+\nabla q=0\) exists if
and only if
\[
\nabla\times F=0,\qquad
\overline F:=\frac1{|\mathbb T^3|}\int_{\mathbb T^3}F\,dx=0.
\tag{7}
\]
The second condition is essential because the mean of a periodic
gradient is zero.

For example, \(F=h+\nabla\psi\) with h≠0 has curl F=0 but cannot be
absorbed into a periodic pressure. A vorticity-only check would miss
this harmonic obstruction.

On a torus, the Fourier identity (6) applies to all nonzero modes:
\[
\|\mathbb PF-\overline F\|_2
=\|\nabla\times F\|_{\dot H^{-1}_0},
\]
where the homogeneous negative norm is taken over nonzero frequencies.
The mean \(\overline F\) must be checked separately.

## 5. Consequences for profile certificates

For an R³ profile, a certificate that verifies curl F=0 must also
supply sufficient decay to justify the global pressure reconstruction.
For a periodic profile, it must verify both curl F=0 and the zero-mean
condition (7). A periodic vorticity certificate alone is incomplete.

For an approximate profile with residual \(\mathcal R=F+\nabla q\),
\[
\nabla\times\mathcal R=\nabla\times F.
\]
This is why the residual correction in the vorticity enstrophy identity
is pressure-invariant. However, a complete certificate audit must
distinguish:
1. pressure-invariant vorticity/enstrophy residual bounds;
2. the Leray-projected velocity residual;
3. the harmonic zero mode on a periodic domain;
4. the spatial decay needed to normalize pressure on R³.

The profile-to-physical-solution argument must use the full velocity
equation, not only its curl, unless these reconstruction conditions
have been established.

## 6. Scope

Equations (4)–(7) are exact under their stated smoothness, integrability,
and decay assumptions. They do not establish existence of a DSS profile
or validate any numerical certificate. They identify the pressure and
harmonic-mode checks required to turn a vorticity-form calculation into
a full Navier–Stokes profile.

**Classification:** exact Hodge/Fourier identities and conditional
pressure reconstruction; not a blow-up theorem.
