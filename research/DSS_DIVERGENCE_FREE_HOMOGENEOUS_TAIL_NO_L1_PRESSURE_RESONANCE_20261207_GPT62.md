# Resonant pressure-source dipole vanishes for every divergence-free -1 homogeneous velocity

Date: 2026-12-07
Status: exact theorem for smooth divergence-free homogeneous tails; no global profile or blow-up result.

## Theorem

Let
\[
U(r,\omega)=r^{-1}V(\omega),\qquad
V(\omega)=h(\omega)\omega+v(\omega),\quad v\cdot\omega=0,
\]
be smooth on \(\mathbb R^3\setminus\{0\}\) and divergence-free. Then
\[
\operatorname{div}U=0
\quad\Longleftrightarrow\quad
\operatorname{div}_{\mathbb S^2}v=-h.
\]
Define the quadratic pressure source
\[
S=\partial_i\partial_j(U_iU_j).
\]
It is homogeneous of degree -4, so write \(S(r,\omega)=r^{-4}B(\omega)\).
Then its entire degree-one spherical-harmonic projection vanishes:
\[
\boxed{\int_{\mathbb S^2}\omega_k B(\omega)\,d\omega=0,
\qquad k=1,2,3.}
\]
Thus the leading homogeneous quadratic stress of any smooth divergence-free
degree -1 velocity cannot force the resonant \(r^{-2}\log r\,Y_1\)
pressure term. This conclusion does not require inversion parity or
axisymmetry.

## Proof

Because \(\operatorname{div}U=0\),
\[
S=\operatorname{div}((U\cdot\nabla)U).
\]
A direct polar differentiation gives
\[
(U\cdot\nabla)U=r^{-3}G(\omega),\qquad
G=\nabla^{\mathbb S^2}_{v}V-hV,
\]
where the sphere derivative is taken componentwise in the ambient
\(\mathbb R^3\) coordinates. Decompose
\(G=G_r\omega+G_T\). Then
\[
B=-G_r+\operatorname{div}_{\mathbb S^2}G_T.
\]
For each Cartesian component \(k\), integration by parts on the sphere
and \(\nabla_{\mathbb S^2}\omega_k=e_k-\omega_k\omega\) yield
\[
\begin{aligned}
\int_{\mathbb S^2}\omega_k B
&=-\int\omega_kG_r-\int
  (e_k-\omega_k\omega)\cdot G_T\\
&=-\int G_k.
\end{aligned}
\]
Finally, componentwise integration by parts and
\(\operatorname{div}_{\mathbb S^2}v=-h\) give
\[
\int_{\mathbb S^2}\nabla^{\mathbb S^2}_{v}V
=-\int (\operatorname{div}_{\mathbb S^2}v)V
=\int hV.
\]
Hence \(\int G=0\), proving the theorem.

## Why the l=1 mode is resonant

For a degree-one spherical harmonic \(Y_1\),
\[
\Delta(r^{-2}Y_1)
=\bigl((-2)(-1)-1(1+1)\bigr)r^{-4}Y_1=0.
\]
The corresponding forced ansatz \(r^{-2}\log r\,Y_1\) is the
resonant particular solution for a degree -4 source with nonzero l=1
projection. The theorem shows that this coefficient is identically zero
for the leading quadratic source of a divergence-free degree -1 field.

A harmonic \(r^{-2}Y_1\) pressure component may still be supplied by
interior matching or boundary data; the theorem excludes only the
logarithmic forcing by this homogeneous quadratic tail.

## Crucial distinction from the cutoff stress functional

The scale-independent quantity
\[
\int_{R\le |x|\le2R}
(U_iU_j)\,\partial_i\partial_j(x_k\chi(|x|/R))\,dx
\]
computed in the companion angular-cutoff note is a stress boundary
functional. It is not, by itself, the l=1 projection of \(B\).
Integration by parts on an annulus produces inner and outer boundary
fluxes; dropping those terms incorrectly identifies the stress pairing
with the pressure-source multipole.

The two quantities can therefore behave differently: the cutoff stress
functional can be nonzero even though the resonant l=1 source coefficient
vanishes exactly. All boundary fluxes must be retained in any pressure
multipole argument.

## Exact axisymmetric regression

For the smooth divergence-free family
\[
F(\mu)=(1-\mu^2)(1+a\mu),\quad
f=F/\sqrt{1-\mu^2},\quad h=F',\quad g=0,
\]
the companion calculation gives
\[
B(\mu)=2(12a^2\mu^4-10a^2\mu^2+a^2
+15a\mu^3-9a\mu+4\mu^2-1).
\]
Its first moment vanishes exactly:
\[
\int_{-1}^1\mu B(\mu)d\mu=0,
\]
while the cutoff stress functional from the preceding note is
\(J_z=-16\pi a/3\). This explicit comparison exposes the boundary-term
distinction.

## Scope

This is a leading-tail pressure-source identity. It does not control
nonhomogeneous remainders, nonquadratic contributions, interior harmonic
pressure, or a time-dependent rotating/Floquet profile. Uniform
similarity-time control is required before integrating this statement
over a DSS period. It does not establish a Navier–Stokes profile or
finite-time blow-up.
