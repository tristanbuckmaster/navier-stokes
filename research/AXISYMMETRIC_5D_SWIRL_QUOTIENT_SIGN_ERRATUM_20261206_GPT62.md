# Erratum: sign and compression direction in the 5D swirl-quotient Lp identity

Date: 2026-12-06 UTC

Status: exact conditional identity for smooth axisymmetric Navier–Stokes solutions. This note resolves an internal contradiction in the December 6 research notes. It is not a blow-up theorem.

## 1. Quotient equation from the azimuthal momentum equation

Write
\[
u=u^r e_r+u^\theta e_\theta+u^z e_z,\qquad
\xi=u^\theta/r,\qquad a=u^r/r.
\]
The azimuthal momentum equation is
\[
(\partial_t+u^r\partial_r+u^z\partial_z)u^\theta
+a u^\theta
=\nu(\partial_{rr}+r^{-1}\partial_r+\partial_{zz}-r^{-2})u^\theta.
\]
Applying the material derivative to \(u^\theta/r\), including
\(D_t r=u^r\), gives
\[
(\partial_t+u^r\partial_r+u^z\partial_z)\xi+2a\xi
=\nu(\partial_{rr}+3r^{-1}\partial_r+\partial_{zz})\xi.
\tag{1}
\]
The factor 2 is essential: one contribution comes from the azimuthal momentum term and one from differentiating \(1/r\) along the meridional flow.

## 2. Five-dimensional conservative lift

For \(X'\in\mathbb R^4\), \(r=|X'|\), define
\[
V(X',z,t)=(a(r,z,t)X',u^z(r,z,t)).
\]
Three-dimensional incompressibility gives
\[
r\partial_r a+2a+\partial_z u^z=0.
\]
Therefore
\[
\operatorname{div}_5 V=4a+r\partial_r a+\partial_z u^z=2a.
\]
Since
\[
\operatorname{div}_5(V\xi)=V\cdot\nabla_5\xi+2a\xi,
\]
equation (1) is exactly
\[
\boxed{\partial_t\xi+\operatorname{div}_5(V\xi)=\nu\Delta_5\xi.}
\tag{2}
\]
There is no additional \(2a\xi\) source on the right of (2). Conversely, expanding (2) recovers (1).

## 3. Correct finite-p energy identity

For \(p\ge2\), multiply (2) by \(|\xi|^{p-2}\xi\) and integrate over \(\mathbb R^5\). Assuming axis regularity, integrability, and vanishing boundary flux,
\[
\int |\xi|^{p-2}\xi\,\operatorname{div}_5(V\xi)
=\frac{p-1}{p}\int (\operatorname{div}_5 V)|\xi|^p
=\frac{2(p-1)}p\int a|\xi|^p.
\]
The diffusion pairing is
\[
-\nu(p-1)\int |\xi|^{p-2}|\nabla_5\xi|^2
=-\frac{4\nu(p-1)}{p^2}
\left\|\nabla_5|\xi|^{p/2}\right\|_2^2.
\]
Thus
\[
\boxed{
\frac{d}{dt}\|\xi\|_p^p
+\frac{4\nu(p-1)}p\left\|\nabla_5|\xi|^{p/2}\right\|_2^2
=-2(p-1)\int a|\xi|^p.
}
\tag{3}
\]
Writing \(a_- = \max(-a,0)\), dropping nonnegative diffusion yields
\[
\frac{d}{dt}\|\xi\|_p^p
\le 2(p-1)\|a_-(t)\|_\infty\|\xi\|_p^p,
\]
and therefore
\[
\boxed{
\|\xi(t)\|_p\le\|\xi(0)\|_p
\exp\!\left(\frac{2(p-1)}p
\int_0^t\|a_-(s)\|_\infty\,ds\right).
}
\tag{4}
\]
Compression (negative radial strain \(a<0\)) is the amplifying direction. Positive radial strain is dissipative in this quotient estimate.

At \(p=2\), (3) becomes
\[
\frac{d}{dt}\|\xi\|_2^2
+2\nu\|\nabla_5\xi\|_2^2
=-2\int a|\xi|^2,
\]
which is also the direct quadratic energy identity.

## 4. Exact finite-p and five-dimensional checks

The repository checker `check_swirl_lp_transport_coefficients.py` verifies with rational arithmetic:
- the transport factor \((p-1)/p\);
- \(\operatorname{div}_5 V=2a\);
- the signed energy coefficient \(-2(p-1)\);
- the diffusion coefficient \(4\nu(p-1)/p\);
- the norm Grönwall exponent \(2(p-1)/p\);
- a compact one-dimensional polynomial witness and a compact five-dimensional radial-ball witness for the transport identity.

The tested range is integer \(2\le p\le64\). These are exact algebraic checks of the coefficients and witnesses; the PDE derivation still depends on the stated smoothness and boundary assumptions.

## 5. Sign reconciliation

A competing derivation can arise if the advective quotient equation is written without the required \(+2a\xi\) term and that term is then added again when converting to conservative form. This double-counts the divergence contribution and reverses the amplifying strain direction.

The checkable starting point is the azimuthal momentum equation in Section 1. It gives (1), and incompressibility then gives (2). The sign in (3) is consequently fixed: negative radial strain is the amplifying direction.

## 6. Research consequence and remaining obstruction

The relevant continuation quantity suggested by (4) is
\[
\int_0^T\|a_-(t)\|_{L^\infty}\,dt.
\]
It is invariant under Navier–Stokes parabolic scaling, but the energy inequality alone does not bound it. The quotient estimate therefore does not establish either blow-up or global regularity.

The next genuine mathematical gate is to control this compression budget using the coupled meridional-vorticity and pressure equations, or to construct a smooth solution in which negative radial strain persists on the same material region carrying the quotient. Any proposed closure must retain the exact sign in (3) and pass the scale-critical exponent check \(p_c=5/2\) for the lifted \(L^p(\mathbb R^5)\) norm.

**Classification:** exact conditional PDE identity; internal sign contradiction identified; no singularity construction or global regularity theorem obtained.
