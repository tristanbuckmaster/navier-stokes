# Azimuthal selection rule for the co-rotating DSS generator

Date: 2026-12-07  
Status: exact mode identity; no profile existence or blow-up conclusion.

Let \(A=\varpi J_z\), where \(J_z\) is the infinitesimal generator of rotations about the \(z\)-axis and \(\varpi\) is the angular speed. In cylindrical coordinates, write a vector field in the rotating orthonormal frame as
\[
V_m(r,\theta,z)=e^{im\theta}
\big(u_r(r,z)e_r(\theta)+u_\theta(r,z)e_\theta(\theta)+u_z(r,z)e_z\big).
\]
The rotation generator acts on the basis by
\[
J_z e_r=e_\theta,\qquad J_z e_\theta=-e_r,\qquad J_z e_z=0.
\]
The orbital derivative is \((J_zx)\cdot\nabla=\partial_\theta\). Therefore
\[
\partial_\theta V_m
=e^{im\theta}\left(im(u_re_r+u_\theta e_\theta+u_ze_z)
+u_re_\theta-u_\theta e_r\right),
\]
while
\[
J_zV_m=e^{im\theta}(u_re_\theta-u_\theta e_r).
\]
Subtracting gives the exact selection rule
\[
\boxed{\mathcal G_A V_m
=AV_m-(Ax\cdot\nabla)V_m
=-im\varpi V_m.}
\]
Thus the angular generator vanishes identically on the axisymmetric sector \(m=0\), including an axis-aligned zonal \(l=1\) poloidal mode. For \(m=\pm1\), it is a phase-rotation term of magnitude \(|\varpi|\), and it must be retained in a real-valued calculation as the coupled cosine/sine pair.

## Consequence for the degree-one momentum gate

If the candidate relative-periodic profile is axisymmetric about the same axis used to define the degree-one poloidal projection, then \(h_A=0\) for that sector. In that special case, the co-rotating averaged identity (3) in "DSS_RELATIVE_PERIODIC_COROTATING_MEAN_20261207.md" reduces to the ordinary-periodic source identity for the \(m=0\), axis-aligned \(l=1\) component.

This cancellation is not valid for a tilted projection axis, a non-axisymmetric candidate, or a general Floquet mixture. Those cases require the full angular-mode coupling matrix; the energy-neutrality of the generator alone does not imply a zero projected source.

## Verification boundary

The identity is a representation-theoretic calculation in the cylindrical moving frame. It is not a statement that the candidate solution is axisymmetric, nor that its nonlinear-plus-pressure source has the required tail decay. The next check for any proposed profile is to verify its actual azimuthal support and whether the projection axis coincides with the rotation axis before setting \(h_A\) to zero.
