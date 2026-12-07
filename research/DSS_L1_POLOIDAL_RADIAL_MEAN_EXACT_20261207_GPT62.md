# DSS full-ball momentum: degree-one poloidal selector

Date: 2026-12-07
Status: exact harmonic and radial identities; no profile bound or blow-up proof.

## Angular selection

Expand a vector field in vector spherical harmonics:
\[
Z=\sum_{\ell,m}\left(f_{\ell m}Y_{\ell m}\omega+
g_{\ell m}\nabla_{S^2}Y_{\ell m}+
h_{\ell m}\omega\times\nabla_{S^2}Y_{\ell m}\right),
\quad m_Z(r)=\int_{S^2}Z(r,\omega)\,d\omega.
\]
Only degree-one poloidal modes contribute to this Cartesian vector mean. For \(Y=a\cdot\omega\),
\[
\int_{S^2}(a\cdot\omega)\omega\,d\omega=\frac{4\pi}{3}a,\quad
\int_{S^2}\nabla_S(a\cdot\omega)\,d\omega=\frac{8\pi}{3}a,
\]
and the toroidal mean is zero. These follow from
\(\int\omega_i\omega_j\,d\omega=(4\pi/3)\delta_{ij}\) and
\(\nabla_S(a\cdot\omega)=a-(a\cdot\omega)\omega\).
Thus \(m_{Z_1}=(4\pi/3)(f+2g)a\).

## Incompressibility

For \(Z_1=f(r)(a\cdot\omega)\omega+g(r)\nabla_S(a\cdot\omega)\),
\[
\nabla\cdot Z_1=\left(\frac{(r^2f)'}{r^2}-\frac{2g}{r}\right)(a\cdot\omega).
\]
Hence
\[
g(r)=\frac{(r^2f(r))'}{2r},\quad
m_{Z_1}(r)=\frac{4\pi}{3}\left(f(r)+\frac{(r^2f(r))'}{r}\right)a.
\]

## Full-ball defect

For \(\partial_sW+(W+y\cdot\nabla W)/2+\nabla\cdot T=0\), componentwise integration by parts gives
\[
\int_{B_R}(W+y\cdot\nabla W)=R\int_{\partial B_R}W-2\int_{B_R}W.
\]
Set \(M_R=\int_{B_R}W-(R/2)\int_{\partial B_R}W\). Then
\[
M_R=\int_0^Rr^2m_W(r)\,dr-\frac{R^3}{2}m_W(R).
\]
For a regular selected coefficient at the origin, substitution of the solenoidal degree-one mean and integration by parts yields
\[
\boxed{M_R[Z_1]=-\frac{2\pi}{3}R^3(f(R)+Rf'(R))a
=-\frac{2\pi}{3}R^3(Rf(R))'a.}
\]
The origin boundary term vanishes when \(r^3f(r)\to0\).

## Tail threshold

If \(f(r)=c/r+a_0r^{-1-\delta}+o(r^{-1-\delta})\) and
\((rf)'=-\delta a_0r^{-1-\delta}+o(r^{-1-\delta})\), with differentiated remainder control, then
\[
M_R[Z_1]=\frac{2\pi}{3}\delta a_0R^{2-\delta}a+o(R^{2-\delta}).
\]
Thus \(0<\delta<2\) generally grows, \(\delta=2\) can leave a nonzero constant, and \(\delta>2\) decays. An \(O(r^{-2})\) velocity remainder (\(\delta=1\)) does not by itself force this defect to vanish. Exact \(c/r\) has zero defect.

## Scope

These are exact angular, divergence, and integration-by-parts identities. They do not bound \(M_R\), establish profile existence, or prove blow-up. The next task is to derive a scale-uniform bound on the selected degree-one radial derivative from the actual DSS profile hypotheses, or construct a counterexample showing those hypotheses insufficient. Finite energy alone is not a pointwise or trace estimate.
