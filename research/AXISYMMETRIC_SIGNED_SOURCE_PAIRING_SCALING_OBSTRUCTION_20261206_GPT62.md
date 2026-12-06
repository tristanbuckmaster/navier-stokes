# A smooth finite-energy obstruction for the signed axisymmetric swirl source pairing

Date: 2026-12-06 UTC

Status: explicit smooth-data scaling theorem. This rules out a proposed static estimate from kinetic energy and the angular-momentum supremum alone. It is not a time-dependent blow-up construction.

## 1. Pairing under investigation

For axisymmetric flow set
\[
\Gamma=ru^\theta,\qquad \eta=\frac{\omega^\theta}{r}.
\]
The weighted azimuthal-vorticity equation contains the signed source pairing
\[
P(u,\Gamma)=\int_0^\infty\!\int_{\mathbb R}
\eta_z(r,z)\frac{\Gamma(r,z)^2}{r^3}\,dz\,dr.
\]
Bounding the absolute source density is stronger than necessary, so the natural question is whether the *signed* pairing itself might be controlled by kinetic energy and \(\|\Gamma\|_\infty\).

It cannot be, even on smooth finite-energy divergence-free axisymmetric data.

## 2. Explicit smooth witness

Choose a nonzero \(g\in C_c^\infty((1,2))\), and choose \(\phi\in C_c^\infty((1/2,5/2))\) such that \(\phi\equiv1\) on a neighborhood of \(\operatorname{supp}g\). Define
\[
q(z)=e^{-z^2},\qquad h(z)=e^{-z^2/2},\qquad
\chi(z)=q'''(z),
\]
and
\[
\psi(r,z)=\phi(r)\chi(z),\qquad
\Gamma(r,z)=g(r)h(z).
\]
Set
\[
u^r=-\frac{1}{r}\psi_z,\qquad
u^z=\frac{1}{r}\psi_r,\qquad
u^\theta=\frac{\Gamma}{r}.
\]
The meridional part is divergence-free because
\[
\frac1r\partial_r(ru^r)+\partial_z u^z
=-\frac{\psi_{rz}}r+\frac{\psi_{rz}}r=0.
\]
All components are smooth, supported away from the axis in the radial variable, rapidly decreasing in \(z\), and have finite kinetic energy.

With the convention
\[
\omega^\theta=\partial_z u^r-\partial_r u^z,
\qquad
\eta=-\frac{\psi_{rr}-r^{-1}\psi_r+\psi_{zz}}{r^2},
\]
on the support of \(g\) we have \(\phi=1\), \(\phi'=\phi''=0\), and hence
\[
\eta_z=-\frac{\chi'''(z)}{r^2}
=-\frac{q^{(6)}(z)}{r^2}.
\]
Since \(\Gamma^2=g(r)^2q(z)\),
\[
P=-\left(\int_0^\infty\frac{g(r)^2}{r^5}\,dr\right)
\left(\int_{\mathbb R}q^{(6)}(z)q(z)\,dz\right).
\]
Six integrations by parts (or three integrations on each factor) give
\[
\int q^{(6)}q=-\int(q''')^2.
\]
Moreover
\[
q'''(z)=(12z-8z^3)e^{-z^2},\qquad
\int_{\mathbb R}(q''')^2dz=15\sqrt{\frac\pi2}.
\]
Therefore
\[
\boxed{P=15\sqrt{\frac\pi2}
\int_0^\infty\frac{g(r)^2}{r^5}\,dr>0.}
\]
The sign is strict for every nonzero choice of \(g\).

## 3. Parabolic concentration

Apply the three-dimensional Navier–Stokes scaling to the entire vector field:
\[
u_\lambda(x)=\lambda u(\lambda x).
\]
Then
\[
\Gamma_\lambda(r,z)=\Gamma(\lambda r,\lambda z),\qquad
\eta_\lambda(r,z)=\lambda^3\eta(\lambda r,\lambda z).
\]
Consequently
\[
(\eta_\lambda)_z=\lambda^4\eta_z(\lambda r,\lambda z).
\]
Changing variables \((R,Z)=(\lambda r,\lambda z)\) yields
\[
P(u_\lambda,\Gamma_\lambda)=\lambda^5P(u,\Gamma).
\]
At the same time,
\[
E(u_\lambda)=\lambda^{-1}E(u),\qquad
\|\Gamma_\lambda\|_\infty=\|\Gamma\|_\infty.
\]
Thus no estimate
\[
|P(u,\Gamma)|\le C E(u)^a\|\Gamma\|_\infty^b,
\qquad a,b\ge0,
\]
can hold uniformly over this smooth finite-energy class.

## 4. Consequence for the blow-up research route

This closes a tempting but invalid shortcut: the signed source pairing is not controlled by energy and the angular-momentum maximum principle alone. A valid estimate must use additional scale-sensitive information, for example meridional dissipation, higher derivatives, time-integrated strain, or a dynamical cancellation that is absent from static data bounds.

The construction is an initial-data family. It does not show that a Navier–Stokes trajectory realizes this concentration, that the pairing grows along a solution, or that a singularity forms. Its value is to identify exactly which static closure cannot work.

## 5. Exact regression

Run:
python3 research/check_axisymmetric_signed_pairing_scaling.py

The checker verifies the Gaussian moment coefficient with rational arithmetic and the scaling exponents. The PDE identities and smooth-data construction are established by the derivation above; the script is a reproducibility check, not a proof assistant.
