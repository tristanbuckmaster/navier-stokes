# NS-11-S5: pointwise obstruction in the quartic Riccati viscous debt

**Date:** 2026-12-07
**Evidence:** R1 algebraic pointwise obstruction; R2 exact-rational regression.
**Scope:** This is a diagnostic for the quartic-moment Riccati route, not a Navier–Stokes blow-up or regularity theorem.

## 1. Starting identity

For the lifted axisymmetric-with-swirl system, the quartic weighted mean
\[
Z=\int \eta^4\,d\mu_5,\qquad
m=-\frac{\int A\eta^4\,d\mu_5}{Z}
\]
has the exact identity (under the smoothness, decay, and integration-by-parts hypotheses stated in the Q5 quartic-moment note)
\[
m'=m^2+7\operatorname{Var}_4(A)+\langle\Pi-\eta^2\rangle_4
+\frac{8\nu}{Z}\int\eta^3\nabla A\cdot\nabla\eta
+\frac{12\nu}{Z}\int(A+m)\eta^2|\nabla\eta|^2.
\tag{1}
\]
The pressure/swirl term and the two viscous terms are not closed by the favorable \(m^2+7\operatorname{Var}_4(A)\) contribution.

## 2. Exact pointwise quadratic-form obstruction

At a point where \(\eta\ne0\), set
\[
X=\eta^2\nabla A,\qquad Y=\eta\nabla\eta,\qquad a=A+m.
\]
The combined viscous integrand in (1), before its positive factor \(\nu\), is
\[
Q_a(X,Y)=8X\cdot Y+12a|Y|^2.
\tag{2}
\]
In one aligned spatial direction, its symmetric matrix is
\[
\begin{pmatrix}0&4\\4&12a\end{pmatrix},
\qquad \det=-16<0.
\]
Thus it is indefinite for every real value of \(a\), including \(a>0\). In particular, positivity of \(A+m\) alone cannot make the combined viscous integrand nonnegative.

There is an exact witness for every \(a\in\mathbb R\): choose unit vectors \(e\), \(Y=e\), and
\[
X=-\left(\frac{3a}{2}+1\right)e.
\]
Then
\[
Q_a(X,Y)=8\left(-\frac{3a}{2}-1\right)+12a=-8.
\tag{3}
\]
This rules out any pointwise lower bound \(Q_a\ge0\) based only on the value of \(A+m\), with the two gradient vectors otherwise unrestricted.

## 3. What this does and does not rule out

The obstruction is strictly local/algebraic. It does **not** show that the two gradients can be prescribed independently along a genuine Navier–Stokes trajectory, and it does not rule out:
- an integrated estimate using the coupled PDE for \(A\) and \(\eta\);
- a commutator or integration-by-parts cancellation;
- a trajectory-level bound on \(\nabla A\) relative to \(\eta\nabla\eta\);
- a different moment or a space-time estimate that absorbs the mixed term.

It does show that a proof cannot close the quartic Riccati identity by simply declaring the combined viscous integrand pointwise nonnegative from a lower bound on \(A+m\). A valid closure must use additional information about the gradient coupling or control the mixed term as a separate debt.

## 4. Concrete next obligation for Q5

The remaining target is a same-trajectory estimate for
\[
\mathcal V(t)=\frac{\nu}{Z(t)}
\int\left(8\eta^3\nabla A\cdot\nabla\eta
+12(A+m)\eta^2|\nabla\eta|^2\right)d\mu_5,
\]
together with the pressure/swirl average \(\langle\Pi-\eta^2\rangle_4\). One acceptable route would be a PDE-derived bound
\[
\mathcal V(t)+\langle\Pi-\eta^2\rangle_4
\ge -D(t)
\]
with a nonnegative, integrable or otherwise Picone-admissible debt \(D(t)\), and with all constants tied to the same smooth finite-energy solution. Static moment data alone are insufficient.

**Conclusion:** NS-11-S5 identifies a precise failure mode of a tempting pointwise sign argument and narrows the Q5 closure problem to a genuinely dynamical gradient-coupling estimate. It does not close that estimate or prove blow-up.


## 5. Pointwise remainder and the obstruction to a global centered barrier

**Correction (NS-11-CENTERED-CURVATURE-20261207):** the coefficient here is
centered: `a=A+m=A-<A>_4`, hence `<a>_4=0`. A bound `a>=a_0>0` on the
full quartic-weight support is impossible whenever `Z>0`. Even `a>=0`
forces `a=0` almost everywhere for that weight. The local algebra below
is valid on the positive-a set; its previously proposed global barrier
cannot be supplied by a trajectory. The integrated centered-curvature
replacement is proved in
[NS-11_CENTERED_CURVATURE_RECEIVER_20261207.md](NS-11_CENTERED_CURVATURE_RECEIVER_20261207.md).

Although the quadratic form is indefinite, for \(a>0\) it has the exact completed-square decomposition
\[
\boxed{
Q_a(X,Y)=12a\left|Y+\frac{X}{3a}\right|^2-\frac{4}{3a}|X|^2.
}
\tag{4}
\]
This identity is valid in every spatial dimension and is sharp: equality in the lower bound is attained at \(Y=-X/(3a)\). On any region where \(a(t,x)=A(t,x)+m(t)\ge a_0>0\), it gives
\[
Q_a(X,Y)\ge-\frac{4}{3a_0}|X|^2
=-\frac{4}{3a_0}\eta^4|\nabla A|^2.
\tag{5}
\]
Applying this estimate globally would formally give
\[
\mathcal V(t)\ge-\frac{4\nu}{3a_0 Z(t)}\int\eta^4|\nabla A|^2\,d\mu_5.
\tag{6}
\]
**Global feasibility correction (NS-11-CURVATURE).** For this normalized quartic mean, \(\langle A+m\rangle_4=0\). Therefore a barrier \(A+m\ge a_0>0\) almost everywhere for the quartic weight is impossible: averaging would give \(0\ge a_0\). Equations (4)–(6) are valid conditional algebra, but the global positive-barrier route in this section is vacuous. A local positive region would require estimates for its complement and cutoff terms. See `NS-11-CURVATURE_WHOLE_VISCOUS_VARIANCE_DEBT_20261207.md` for a whole-viscosity covariance identity that imposes no such barrier.

The completed square remains useful on a local region where a positive lower barrier is established. Applying that barrier globally to this centered observable cannot close the PDE estimate, because the required global hypothesis is impossible. A localized application must estimate the complementary region and any cutoff terms, together with the pressure/swirl contribution on the same trajectory. If the local barrier approaches zero, the coefficient \(1/a_0\) degenerates. The whole-viscosity covariance estimate in NS-11-CURVATURE provides a different conditional receiver without a positive centered-strain barrier.
The independent centered receiver in `NS-11_CENTERED_CURVATURE_RECEIVER_20261207.md` writes the same debt as `7 Var_4(A)+V >= -nu^2 H/28`, supplies an exact rational bridge to the signed Picone witness checker, and states the required spatial and PDE boundary assumptions. Pressure/swirl and curvature bounds still must hold on the same actual trajectory.

The original exact checker still verifies the pointwise completed-square
identity and its sharp equality case. Those arithmetic facts do not make
the impossible global centered-barrier hypothesis attainable.
