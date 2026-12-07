# NS-11-S6: material-derivative rewrite of the Q5 quartic viscous debt

**Date:** 2026-12-07  
**Evidence:** R1 exact identity; R2 exact-rational algebra regression.  
**Scope:** This is an exact reformulation under the lifted PDE and integration-by-parts hypotheses. It is not a closure estimate or blow-up theorem.

## 1. Starting quartic-mean identity

Assume a smooth, sufficiently decaying axisymmetric-with-swirl solution in the 5D lift satisfies
\[
D_t A=-A^2+\eta^2-\Pi+\nu\Delta_5 A,
\qquad
D_t\eta+2A\eta=\nu\Delta_5\eta,
\qquad \operatorname{div}_5 U=2A.
\]
Set
\[
Z=\int\eta^4\,d\mu_5,\qquad
m=-Z^{-1}\int A\eta^4\,d\mu_5,
\quad
\langle g\rangle_4=Z^{-1}\int g\eta^4\,d\mu_5.
\]
The quartic-moment calculation gives
\[
m'=m^2+7\operatorname{Var}_4(A)+\langle\Pi-\eta^2\rangle_4
+\frac{8\nu}{Z}\int\eta^3\nabla A\cdot\nabla\eta
+\frac{12\nu}{Z}\int(A+m)\eta^2|\nabla\eta|^2.
\tag{1}
\]

## 2. Integrate the mixed viscous term by parts

Since \(\nabla(\eta^4)=4\eta^3\nabla\eta\), and boundary terms vanish under the stated decay,
\[
\frac{8\nu}{Z}\int\eta^3\nabla A\cdot\nabla\eta
=\frac{2\nu}{Z}\int\nabla A\cdot\nabla(\eta^4)
=-2\langle\nu\Delta_5 A\rangle_4.
\tag{2}
\]
The lifted radial-strain equation gives
\[
\nu\Delta_5 A=D_t A+A^2-\eta^2+\Pi.
\tag{3}
\]
Substitution into (2) yields
\[
\frac{8\nu}{Z}\int\eta^3\nabla A\cdot\nabla\eta
=-2\langle D_tA+A^2-\eta^2+\Pi\rangle_4.
\tag{4}
\]
Combining this with the explicit pressure/swirl term in (1) gives the exact equivalent identity
\[
\boxed{
m'=m^2+7\operatorname{Var}_4(A)
+\langle-2D_tA-2A^2+\eta^2-\Pi\rangle_4
+\frac{12\nu}{Z}\int(A+m)\eta^2|\nabla\eta|^2.
}
\tag{5}
\]

## 3. Interpretation

Equation (5) trades the mixed gradient product \(\nabla A\cdot\nabla\eta\) for a weighted material derivative and a different pressure/swirl combination. It does not remove the difficult term: the material derivative \(D_tA\) and pressure \(\Pi\) now appear explicitly in the same weighted average.

This gives two equivalent accounting choices for the same trajectory:
- **Gradient form:** retain the mixed viscous product and pressure term in (1).
- **Material form:** use (5), where the mixed product is replaced by \(-2\langle D_tA+A^2-\eta^2+\Pi\rangle_4\).

A closure proof may choose whichever form admits the stronger PDE estimate, or combine them with a justified multiplier. One must not count the two forms as independent favorable contributions.

## 4. Remaining same-trajectory obligation

To obtain a Riccati comparison, one still needs a lower bound for the entire debt in either representation, for example
\[
\langle-2D_tA-2A^2+\eta^2-\Pi\rangle_4
+\frac{12\nu}{Z}\int(A+m)\eta^2|\nabla\eta|^2
\ge -D(t),
\]
where \(D(t)\) is controlled on the same actual smooth finite-energy solution over the comparison interval. The identity alone supplies no such bound.

**Conclusion:** NS-11-S6 is an exact pressure/material-derivative bookkeeping reformulation that may expose PDE cancellations unavailable in the pointwise quadratic form. It does not prove that such a cancellation exists, does not close the Riccati debt, and does not establish finite-time blow-up.
