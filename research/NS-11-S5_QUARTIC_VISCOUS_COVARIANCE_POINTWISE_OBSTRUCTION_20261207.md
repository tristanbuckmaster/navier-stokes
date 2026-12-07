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
