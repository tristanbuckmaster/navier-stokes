# Exact scaling audit for the axisymmetric 5D swirl quotient

Date: 2026-12-06 UTC

Status: exact dimensional/scaling identities under Navier–Stokes parabolic scaling. This is a consistency theorem for the quotient estimates, not a blow-up construction.

## 1. Scaling convention

For a three-dimensional velocity field, use
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),\qquad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t).
\]
For axisymmetric flow define
\[
\xi=\frac{u^\theta}{r}=\frac{\Gamma}{r^2},\quad
\Gamma=ru^\theta,\quad a=\frac{u^r}{r}.
\]
Then
\[
\Gamma_\lambda(r,z,t)=\Gamma(\lambda r,\lambda z,\lambda^2t),
\quad \xi_\lambda=\lambda^2\xi(\lambda r,\lambda z,\lambda^2t),
\quad a_\lambda=\lambda^2a(\lambda r,\lambda z,\lambda^2t).
\]
The lifted five-dimensional measure is proportional to \(r^3drdz\), and hence scales as \(\lambda^{-5}\).

## 2. Critical exponent in the lifted variable

For every finite \(p>0\) for which the integral exists,
\[
\|\xi_\lambda(t)\|_{L^p(\mathbb R^5)}^p
=\lambda^{2p-5}\|\xi(\lambda^2t)\|_p^p,
\qquad
\|\xi_\lambda(t)\|_p
=\lambda^{2-5/p}\|\xi(\lambda^2t)\|_p.
\]
Thus the scale-invariant Lebesgue exponent is exactly
\[
\boxed{p_c=\frac52.}
\]
For \(p<5/2\) the norm decreases under concentration; for \(p>5/2\) it increases. In particular, a finite-\(p\) hierarchy with constants uniform in concentration cannot be called critical without distinguishing the side of this threshold.

## 3. The finite-p energy identity is scale-consistent

The terms in the lifted \(L^p\) balance have matching homogeneity:
\[
\frac{d}{dt}\|\xi\|_p^p
\sim \lambda^{2p-3},\qquad
\|\nabla_5|\xi|^{p/2}\|_2^2
\sim \lambda^{2p-3},\qquad
\int_{\mathbb R^5}a|\xi|^p\,dX
\sim \lambda^{2p-3}.
\]
Also
\[
\int_0^T\|a_-(t)\|_\infty\,dt
\]
is scale invariant, since \(\|a_\lambda\|_\infty=\lambda^2\|a\|_\infty\) and the time variable scales by \(\lambda^{-2}\). Therefore the corrected finite-p Grönwall exponent has the right scaling to be potentially useful, but its scale invariance alone does not provide a bound.

## 4. Why the source-functional obstruction is severe

For
\[
F(\Gamma)=\int_0^\infty\int_{\mathbb R}
\frac{|\Gamma(r,z)|^4}{r^7}\,dz\,dr,
\]
the same scaling gives
\[
F(\Gamma_\lambda)=\lambda^5F(\Gamma),\quad
E(u_\lambda)=\lambda^{-1}E(u),\quad
\|\Gamma_\lambda\|_\infty=\|\Gamma\|_\infty.
\]
Thus energy plus the angular-momentum maximum-principle bound cannot control this source functional uniformly. The obstruction is supercritical by six powers relative to the kinetic energy under concentration.

## 5. Research consequence

The useful a priori target is not an unweighted finite-p estimate with arbitrary constants. A viable estimate must either:

1. control the scale-critical quantity \(\|\xi\|_{5/2}\) or a suitable Lorentz/weak endpoint;
2. exploit the time-integrated, scale-invariant radial-strain budget;
3. retain signed cancellation in the actual source pairing rather than bound its absolute integrand; or
4. derive additional scale-compatible information from meridional coupling and viscous dissipation.

Any proposed closure must be checked against all three exact exponents above. The accompanying script performs the exponent arithmetic with rational numbers and verifies the balance term-by-term.

## 6. Verification scope

Run: python3 research/check_axisymmetric_5d_swirl_scaling.py

The script checks homogeneity only. It does not establish the PDE energy identity, regularity, or finite-time blow-up.
