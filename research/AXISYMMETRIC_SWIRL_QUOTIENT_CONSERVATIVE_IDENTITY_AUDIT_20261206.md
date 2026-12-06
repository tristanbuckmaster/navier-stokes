# Axisymmetric swirl quotient: correction of the 5D conservative-form identity

Date: 2026-12-06 UTC

Status: exact identity for smooth axisymmetric solutions, subject to the stated regularity and boundary-flux assumptions. This is an algebraic/PDE bookkeeping correction, not a blow-up theorem.

## 1. Starting point: the azimuthal momentum equation

For an axisymmetric incompressible velocity with swirl, the azimuthal component satisfies
\[
\partial_t u^\theta+u^r\partial_r u^\theta+u^z\partial_z u^\theta
+\frac{u^r}{r}u^\theta
=\nu\left(\partial_{rr}+\frac1r\partial_r+\partial_{zz}-\frac1{r^2}\right)u^\theta.
\]

Set
\[
a=\frac{u^r}{r},\qquad \xi=\frac{u^\theta}{r}.
\]
Substituting \(u^\theta=r\xi\) and using
\[
\left(\partial_{rr}+\frac1r\partial_r-\frac1{r^2}\right)(r\xi)
=r\left(\partial_{rr}+\frac3r\partial_r\right)\xi
\]
gives
\[
\boxed{\partial_t\xi+u^r\partial_r\xi+u^z\partial_z\xi+2a\xi
=\nu\left(\partial_{rr}+\frac3r\partial_r+\partial_{zz}\right)\xi.}
\tag{1}
\]

The zeroth-order \(2a\xi\) term is essential in the advective form.

## 2. Five-dimensional lift and conservative form

Let \(X'\in\mathbb R^4\), \(r=|X'|\), and define
\[
V(X',z,t)=(a(r,z,t)X',u^z(r,z,t)).
\]
Three-dimensional incompressibility gives
\[
\operatorname{div}_5 V
=4a+r\partial_r a+\partial_z u^z
=2a.
\]
The radial five-dimensional Laplacian is
\[
\Delta_5\xi=\partial_{rr}\xi+\frac3r\partial_r\xi+\partial_{zz}\xi.
\]
Consequently,
\[
\operatorname{div}_5(V\xi)=V\cdot\nabla_5\xi+2a\xi,
\]
and (1) is exactly
\[
\boxed{\partial_t\xi+\operatorname{div}_5(V\xi)=\nu\Delta_5\xi.}
\tag{2}
\]

There is **no additional \(+2a\xi\) source** on the right of (2). Adding such a source double-counts the compressibility already included in the conservative transport term.

## 3. Correct finite-p identity

Assume \(p\ge2\), smoothness, sufficient integrability, axis regularity, and vanishing boundary fluxes. Multiplying (2) by \(|\xi|^{p-2}\xi\) gives
\[
\frac1p\frac{d}{dt}\|\xi\|_p^p
+\frac{p-1}{p}\int_{\mathbb R^5}(\operatorname{div}_5V)|\xi|^p
+\frac{4\nu(p-1)}{p^2}
\|\nabla_5|\xi|^{p/2}\|_2^2=0.
\]
Using \(\operatorname{div}_5V=2a\) and multiplying by \(p\),
\[
\boxed{
\frac{d}{dt}\|\xi\|_p^p
+\frac{4\nu(p-1)}p\|\nabla_5|\xi|^{p/2}\|_2^2
=-2(p-1)\int_{\mathbb R^5}a|\xi|^p.
}
\tag{3}
\]
Equivalently, the right-hand side is \(2(p-1)\int a_-|\xi|^p-2(p-1)\int a_+|\xi|^p\), with \(a_\pm=\max(\pm a,0)\). Thus positive radial strain \(a_+\) is dissipative for this quotient norm, while negative radial strain \(a_-\) is the production term.

Dropping the nonnegative diffusion term and bounding the production gives
\[
\frac{d}{dt}\|\xi\|_p^p
\le 2(p-1)\|a_-\|_\infty\|\xi\|_p^p,
\]
hence
\[
\boxed{
\|\xi(t)\|_p\le\|\xi(0)\|_p
\exp\left(\frac{2(p-1)}p\int_0^t\|a_-(s)\|_\infty\,ds\right).
}
\tag{4}
\]

The sign is fixed by the azimuthal momentum equation: radial compression \(u^r/r<0\) amplifies \(u^\theta/r\).

## 4. Diagnostic: why the L2 identity alone misses the error

At \(p=2\), (3) becomes
\[
\frac{d}{dt}\|\xi\|_2^2+2\nu\|\nabla_5\xi\|_2^2
=-2\int a|\xi|^2.
\]
A spurious \(+2a\xi\) source in the conservative equation would instead yield \(+2\int a|\xi|^2\). This sign difference is already visible at \(p=2\); the general-\(p\) coefficient also distinguishes the equations.

A derivation that begins from the incorrect advective equation
\(\partial_t\xi+V\cdot\nabla_5\xi=\nu\Delta_5\xi\)
and then adds \(+2a\xi\) during conversion to conservative form has omitted the \(+2a\xi\) already present in (1).

## 5. Scaling

Under Navier–Stokes scaling,
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),
\]
we have \(a_\lambda=\lambda^2a(\lambda r,\lambda z,\lambda^2t)\) and \(\xi_\lambda=\lambda^2\xi(\lambda r,\lambda z,\lambda^2t)\). The lifted measure scales as \(\lambda^{-5}\). Every term in (2) and (3) has matching homogeneity. The time integral \(\int\|a_-(t)\|_\infty\,dt\) is scale invariant.

## 6. Scope and next obligation

This correction supplies the exact quotient identity and its conditional finite-p estimate. It does not control the time integral of \(\|a_-\|_\infty\), establish regularity or singularity, or resolve the axisymmetric problem. The unresolved analytic task is to control the negative radial-strain budget from the coupled meridional equations without assuming the desired regularity.

The accompanying rational regression checks the coefficient/sign bookkeeping for several integer exponents. It is an algebraic regression only, not a PDE proof.
