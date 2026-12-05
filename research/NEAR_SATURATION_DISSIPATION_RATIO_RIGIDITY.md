# Near-saturation rigidity for the peak dissipation/enstrophy ratio

**Date:** 2026-12-05
**Status:** exact scalar consequence of the stronger Betchov–Sobolev peak estimate; a certificate consistency test, not a blow-up theorem.
**Target:** the smooth unforced periodic similarity-profile class in research/EXPLICIT_SOBOLEV_STRAIN_PROFILE_THRESHOLD.md.

## 1. Strong peak inequality in dimensionless form

Let
\[
G(s)=\|\nabla W(s)\|_2^2,\qquad
D(s)=\|\Delta W(s)\|_2^2,
\]
and choose \(s_*\) attaining the full-period maximum of \(G\). Set
\[
X_*=\|\nabla W(s_*)\|_2,\qquad
Y_*=\|\Delta W(s_*)\|_2,\qquad
r=\frac{Y_*}{X_*}.
\]
The Betchov identity, the sharp trace-free cubic strain bound, and the
Aubin–Talenti Sobolev estimate in the merged peak-threshold result give
\[
X_*\ge C_0^{-1}\left(\nu r^{1/2}+\frac14r^{-3/2}\right),
\qquad
C_0=\frac{2}{3^{9/4}\pi}.
\]
Introduce
\[
x=\frac{4\nu}{3}r^2=\frac{4\nu}{3}\frac{D_*}{G_*},
\qquad
\phi(x)=\frac{3x+1}{4x^{3/4}}.
\]
A direct rearrangement yields
\[
\boxed{
X_*\ge 3\sqrt6\,\pi\,\nu^{3/4}\,\phi(x).
}
\]
The function \(\phi\) has its unique minimum \(1\) at \(x=1\). Thus the
strong peak floor is \(X_*\ge3\sqrt6\pi\nu^{3/4}\), and equality in the
one-variable minimization requires
\[
\frac{D_*}{G_*}=\frac{3}{4\nu}.
\]

## 2. Exact factorization and near-saturation rigidity

Write \(t=x^{1/4}>0\). Then
\[
\phi(x)-1
=\frac{3t^4-4t^3+1}{4t^3}
=\frac{(t-1)^2(3t^2+2t+1)}{4t^3}.
\]
Since
\[
3t^2+2t+1-4t
=3\left(t-\frac13\right)^2+\frac23>0,
\]
we obtain
\[
\phi(x)-1\ge\frac{(t-1)^2}{t^2}
=\left(1-\frac1t\right)^2.
\]

Suppose a candidate profile has a certified peak upper bound within relative
error \(\varepsilon\in[0,1)\) of the stronger universal floor:
\[
X_*\le(1+\varepsilon)\,3\sqrt6\,\pi\,\nu^{3/4}.
\]
Combining this with the peak inequality gives \(\phi(x)\le1+\varepsilon\).
Therefore
\[
\frac1{1+\sqrt\varepsilon}
\le t\le
\frac1{1-\sqrt\varepsilon}.
\]
Because \(D_*/G_*=r^2=3x/(4\nu)=3t^4/(4\nu)\), the dissipation/enstrophy
ratio must satisfy
\[
\boxed{
\frac{3}{4\nu}(1+\sqrt\varepsilon)^{-4}
\le
\frac{D_*}{G_*}
\le
\frac{3}{4\nu}(1-\sqrt\varepsilon)^{-4}.
}
\]

For a peak within one percent of the strong floor
(with \(\varepsilon=1/100\)), this becomes
\[
\frac{3}{4\nu}\left(\frac{10}{11}\right)^4
\le \frac{D_*}{G_*}\le
\frac{3}{4\nu}\left(\frac{10}{9}\right)^4.
\]
The ratio must be evaluated at a phase attaining the full-period maximum of
\(G\), not at an arbitrary similarity time.

## 3. Research use and limitations

- A candidate close to the stronger peak-amplitude floor must also have its
  peak-time ratio \(D_*/G_*\) close to \(3/(4\nu)\).
- For interval-certified data, enclose the full-period maximizing phase and
  the corresponding \(X_*,D_*,G_*\) with outward rounding; do not combine
  values sampled at different phases.
- This is a corollary of the Betchov–Sobolev estimate in
  research/EXPLICIT_SOBOLEV_STRAIN_PROFILE_THRESHOLD.md, not an independent
  existence theorem.
- It does not construct a profile, establish stability or dynamical
  accessibility, verify the missing Alpöge–Buckmaster numerical certificate,
  or prove blow-up.
- The exact-rational companion checks the factorization and implication
  algebra only. It does not verify the PDE hypotheses or Sobolev theorem.
