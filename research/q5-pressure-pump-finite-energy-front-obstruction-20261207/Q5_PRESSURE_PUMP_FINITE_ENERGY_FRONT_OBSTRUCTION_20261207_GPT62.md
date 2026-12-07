# Q5 pressure-pump front: finite-energy radius–length obstruction

**Date:** 2026-12-07 UTC  
**Classification:** exact necessary condition from the Navier–Stokes energy inequality. It limits persistence of the proposed outward pressure-pump front. It is not a blow-up theorem and does not rule out a shrinking multiscale cascade.

## 1. Setup

Let \(u\) be a smooth finite-energy axisymmetric velocity field, and write
\[
A(r,z,t)=\frac{u_r(r,z,t)}r,\qquad
E(t)=\frac12\int_{\mathbb R^3}|u(x,t)|^2\,dx\leq E_0.
\]
Suppose that at time \(t\) there is an axial interval \(J_t\) of length \(L(t)>0\) and a radial annulus
\[
r_0(t)\leq r\leq R_f(t)
\]
on which
\[
A(r,z,t)\leq-\theta b(t)
\quad\text{for a.e. }(r,z)\in[r_0,R_f]\times J_t,
\]
with \(b(t)>0\) and \(0<\theta\leq1\). Equivalently,
\[
|u_r(r,z,t)|\geq \theta b(t)r
\]
on that annular cylinder.

## 2. Exact energy lower bound

Using only the radial kinetic energy and cylindrical measure \(dx=2\pi r\,dr\,dz\),
\[
\begin{aligned}
E_0\geq E(t)
&\geq \frac12\int_{J_t}\int_{r_0}^{R_f}
|u_r|^2\,2\pi r\,dr\,dz\\
&\geq \pi L(t)\theta^2b(t)^2
\int_{r_0}^{R_f}r^3\,dr\\
&=\frac{\pi}{4}L(t)\theta^2b(t)^2
\big(R_f(t)^4-r_0(t)^4\big).
\end{aligned}
\]
Therefore every such high-strain annular cylinder must satisfy
\[
\boxed{
L(t)\theta^2b(t)^2
\big(R_f(t)^4-r_0(t)^4\big)
\leq \frac{4E_0}{\pi}.
}
\tag{1}
\]
No pressure estimate, vorticity estimate, or Gaussian approximation enters (1).

## 3. Application to the inner-concave pressure pump

In the proposed pressure-pump geometry, the inner streamfunction is supported in \(r<r_0\). Outside that support the strain is the outer plateau
\[
A(r,z,t_0)=-b_0\chi(r/R),
\]
on an axial slab \(J\), where \(\chi=1\) on the plateau and decreases through the transition. If \(R_f=s_\theta R\) is the level where \(\chi(s_\theta)=\theta\), then
\[
A\leq-\theta b_0
\quad\text{for }r_0\leq r\leq R_f,\ z\in J.
\]
Thus the initial pump geometry itself must obey
\[
\boxed{
R_f^4-r_0^4
\leq \frac{4E_0}{\pi L\theta^2b_0^2}.
}
\tag{2}
\]
A large finite initial energy can make the initial front wide; the inequality does not invalidate the launch-time sign calculation.

## 4. Why a fixed-length outward front cannot persist to Riccati blow-up

Assume the front continues to enclose an annular high-strain region and that
\[
b(t)\geq\frac{c}{T-t},\qquad L(t)\geq L_*>0.
\]
Then (1) gives
\[
R_f(t)^4-r_0(t)^4
\leq \frac{4E_0}{\pi L_*\theta^2c^2}(T-t)^2.
\tag{3}
\]
If \(r_0(t)\geq r_*>0\), factorization yields the sharper thickness bound
\[
\boxed{
R_f(t)-r_0(t)
\leq
\frac{E_0}{\pi L_*\theta^2c^2r_*^3}(T-t)^2.
}
\tag{4}
\]
If the high-strain region instead reaches the axis, \(r_0=0\), then
\[
\boxed{R_f(t)\leq
\left(\frac{4E_0}{\pi L_*\theta^2c^2}\right)^{1/4}
(T-t)^{1/2}.}
\tag{5}
\]
Consequently a front cannot keep a fixed positive radial extension while its strain grows like \((T-t)^{-1}\) over an axial slab of fixed positive length.

Equivalently, if a fixed radial extension
\[
R_f(t)^4-r_0(t)^4\geq d_*>0
\]
is required, then
\[
\boxed{
L(t)\leq
\frac{4E_0}{\pi\theta^2c^2d_*}(T-t)^2.
}
\tag{6}
\]
The active axial slab must collapse at least quadratically in remaining time.

## 5. Necessary self-similar exponent constraint

Suppose, at the level of a proposed asymptotic regime,
\[
b(t)\asymp (T-t)^{-1},\quad
L(t)\asymp(T-t)^\gamma,\quad
R_f(t)^4-r_0(t)^4\asymp(T-t)^{4\alpha}.
\]
Substitution into (1) forces
\[
\boxed{4\alpha+\gamma\geq2.}
\tag{7}
\]
Examples:
- fixed axial length \(\gamma=0\) requires at least \(\alpha=1/2\) for an axis-reaching core;
- a fixed radial extension \(\alpha=0\) requires \(\gamma\geq2\);
- a parabolically shrinking radial core \(\alpha=1/2\) is compatible with a nonshrinking axial length, but has no expanding radial front.

This is a necessary energy condition, not a sufficient dynamical scaling law.

## 6. Interpretation for Q5

The pressure-pump transition-front lemma can give positive Eulerian front speed at launch. Inequality (1) shows why that local fact cannot be extrapolated to a persistent outward front with fixed axial thickness and growing strain. The front must eventually do at least one of the following:

1. turn around or lose radial extent;
2. collapse its active axial length at least as fast as (6);
3. transfer compression to a smaller nested core before the current plateau is lost.

Thus the simple fixed-slab outward-front mechanism is insufficient. A viable continuation must explicitly couple the pressure pump to a shrinking multiscale/DSS core or prove a different energy-compatible transfer mechanism. This obstruction is consistent with, but does not prove, a backward DSS route.

## 7. Scope

The result applies whenever a finite-energy axisymmetric flow maintains the stated one-sided radial-strain bound on an annular cylinder. It does not assume the pressure-pump ansatz and does not rule out blow-up in general. It does not exclude a shrinking cascade, a vanishing axial slab, or concentration on a more complicated set.

**Evidence level:** exact integral inequality from the kinetic-energy bound. No numerical PDE trajectory or unproved pressure approximation is used.