# Landau pressure-sign audit and exact force-flux check

**Date:** 2026-12-07 UTC  
**Status:** exact check for the axisymmetric Landau family at parameter A=2; identifies a sign inconsistency between two published formula presentations. This is a normalization audit, not a new solution or blow-up result.

## 1. Convention

Use the stationary equation
\[
-\Delta U+(U\cdot\nabla)U+\nabla P=0,\qquad \operatorname{div}U=0
\]
on the punctured space, and the distributional force convention
\[
-\Delta U+\operatorname{div}(U\otimes U)+\nabla P
=\beta(A)e_3\delta_0.
\]
Write
\[
U=r^{-1}(a(\mu)e_r+b(\mu)e_\theta),\quad
\mu=\cos\theta,\quad
P=r^{-2}q(\mu).
\]

The Landau velocity coefficients are
\[
a(\mu)=2\left(\frac{A^2-1}{(A-\mu)^2}-1\right),\qquad
b(\mu)=-\frac{2\sqrt{1-\mu^2}}{A-\mu}.
\]

## 2. Pressure sign from the intrinsic stationary equations

Šverák's intrinsic sphere equations for a homogeneous stationary field use the convention \(-\Delta U+(U\cdot\nabla)U+\nabla P=0\). They give
\[
\frac12|B|^2+q-a=c,
\]
with \(c=0\) for the three-dimensional solenoidal homogeneous case. Hence
\[
q=a-\frac12 b^2
=\boxed{\frac{4(A\mu-1)}{(A-\mu)^2}}. \tag{1}
\]
This is the pressure sign compatible with the displayed PDE convention.

A separate presentation by Korolev–Šverák, *On the large-distance asymptotics of steady state solutions...* (2011), Eq. (3.1), prints the opposite sign for the pressure coefficient while displaying the same \(+\nabla P\) equation and the force coefficient (3.5). The discrepancy must be resolved before copying that pressure formula into a calculation. It may be a typographical or convention mismatch; this note does not assert an author-issued erratum.

## 3. Pointwise radial-equation discriminator

At \(A=2\) and \(\mu=0\) (the equator),
\[
a=-\frac12,\quad b=-1,\quad
\partial_\theta a=-\frac32,\quad
q=-1.
\]
The radial angular equation is
\[
b\,\partial_\theta a-b^2-a^2-2q=\Delta_{S^2}a.
\]
Both sides equal \(9/4\) with (1). Replacing q by its negative changes the left side to \(-7/4\), leaving a residual of \(-4\). Thus the negative sign fails the pointwise radial equation in this convention.

## 4. Exact spherical means at A=2

Direct integration over \(\mu\in[-1,1]\), with \(dS=2\pi\,d\mu\), gives
\[
\int_{-1}^{1}a\,d\mu=0,
\]
\[
\int_{-1}^{1}q\,d\mu=8-8\log 3,
\qquad
\int_{-1}^{1}b^2\,d\mu=16\log 3-16.
\]
Consequently
\[
\int_{S^2}q\,dS=-\frac12\int_{S^2}|B|^2\,dS,
\]
in agreement with the corrected degree-minus-one pressure-mean identity.

## 5. Exact Landau force flux at A=2

The stress tensor convention is
\[
T=U\otimes U+PI-(\nabla U+\nabla U^T).
\]
The integrated traction is independent of radius and equals \(\beta(2)e_3\). For the equivalent nonsymmetric-gradient flux, the integrated transpose-gradient contribution vanishes because \(\operatorname{div}U=0\) distributionally.

Let \(A_z=a\mu+2(1-\mu^2)/(2-\mu)\). The three axial contributions, with \(dS=2\pi d\mu\), are
\[
\int_{S^2}(U\otimes U)\theta\cdot e_3\,r^2d\omega
=2\pi\left(-\frac{224}{9}+24\log3\right),
\]
\[
\int_{S^2}P\,\theta\cdot e_3\,r^2d\omega
=2\pi(32-28\log3),
\]
\[
\int_{S^2}(-\partial_r U)\cdot e_3\,r^2d\omega
=2\pi(16-12\log3).
\]
Adding gives
\[
\boxed{
\mathcal F_3
=2\pi\left(\frac{208}{9}-16\log3\right)
=\frac{416\pi}{9}-32\pi\log3
=\beta(2).
}
\]
The negative pressure sign would not reproduce this force coefficient.

## 6. Validation

The companion script check_landau_pressure_sign_and_flux_A2.py uses exact symbolic integration (SymPy rationals and logarithms) to verify:
- the radial equation at the equator for the positive-sign pressure;
- the residual produced by the opposite sign;
- the pressure-mean identity;
- all three stress-flux contributions and their sum \(\beta(2)\).

The checker is an exact one-parameter-point normalization audit. It does not prove the Landau family exists (that is classical), establish a global DSS profile, or imply finite-time blow-up.

## 7. Sources

- V. Šverák, *On Landau's solutions of the Navier–Stokes equations*, equations (1), (3), (10)–(11), and the distributional-force discussion: https://www-users.cse.umn.edu/~sverak/publications/landau_sols_aug2011
- A. Korolev and V. Šverák, *On the large-distance asymptotics of steady state solutions of the Navier–Stokes equations in 3D exterior domains*, equations (1.1), (3.1), (3.4)–(3.5): https://numdam.org/item/10.1016/j.anihpc.2011.01.003.pdf
