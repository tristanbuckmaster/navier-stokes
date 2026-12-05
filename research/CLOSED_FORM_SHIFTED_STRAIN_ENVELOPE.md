# Closed-form shifted strain-excess envelope

**Date:** 2026-12-05  
**Status:** exact algebraic reformulation of the sharp pointwise envelope; no additional profile hypotheses.

Let \(Q=|\nabla W|_F^2\), \(c>0\), and \(D=\sqrt{9c^2+48Q}\). For
\(Q\le3c^2/2\), \(\Phi_c(Q)=0\). For \(Q>3c^2/2\), the optimizer
\(z_*=(3c+D)/12\) satisfies the critical-point identity
\[
2Q=6z_*^2-3cz_*,
\qquad Q=\frac32z_*(2z_*-c).
\]
Consequently
\[
Q-\frac32z_*^2=\frac32z_*(z_*-c),
\]
and the optimized envelope simplifies to
\[
\Phi_c(Q)=3z_*(z_*-c)^3
=\boxed{\frac{(D+3c)(D-9c)^3}{6912}}.
\]
This avoids subtracting nearly equal terms in
\(2(Q-\frac32z_*^2)(z_*-c)^2\) and is convenient for interval-certified
evaluation.

The normalized coefficient also has the closed form
\[
\alpha(c,Q)=\frac{\Phi_c(Q)}{Q^2}
=\boxed{\frac{(D-9c)^3}
{3(D+3c)(D-3c)^2}}.
\]
For \(Q>3c^2/2\), set \(t=c/z_*\in(0,1)\). Then
\[
\alpha(c,Q)=\frac{4(1-t)^3}{3(2-t)^2}<\frac13,
\]
because
\[
(2-t)^2-4(1-t)^3=t(8-11t+4t^2)>0
\quad(0<t<1).
\]
At \(c=0\), the limit is \(1/3\), recovering the unshifted envelope.

For fixed \(c>0\), \(\alpha(c,Q)\) is nondecreasing in \(Q\): this follows
from the dimensionless maximum representation in the gradient-cap closure
note. As \(Q\to\infty\),
\[
\alpha(c,Q)=\frac13\left(1-\frac{2\sqrt3\,c}{\sqrt Q}
+O\!\left(\frac{c^2}{Q}\right)\right).
\]
Thus the strict gain from a positive threshold is most useful when a
certificate supplies a finite global gradient cap that is not excessively
large.

**Threshold crosswalk:** the established enstrophy lower bound is for the
fixed threshold \(c=1/4\). This formula supplies a pointwise upper bound
for every \(c>0\), but it must only be combined with a lower bound for the
same threshold. In the current argument, use \(c=1/4\).

Run the script research/check_closed_form_strain_envelope.py for regression
checks of the radical and normalized formulas against the optimizer form.
