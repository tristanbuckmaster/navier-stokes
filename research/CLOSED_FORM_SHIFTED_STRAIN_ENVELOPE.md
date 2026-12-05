# Stable closed form for the shifted strain-excess envelope

**Date:** 2026-12-05  
**Status:** exact algebraic identity and numerically better-conditioned evaluation.

Let \(Q=|\nabla W|_F^2\), \(c>0\), and \(D=\sqrt{9c^2+48Q}\).
For \(Q\le3c^2/2\), \(\Phi_c(Q)=0\). Above this cutoff, the optimizer is
\(z_*=(3c+D)/12\). The critical-point equation gives
\[
Q=\frac32z_*(2z_*-c),\qquad
Q-\frac32z_*^2=\frac32z_*(z_*-c),
\]
hence
\[
\Phi_c(Q)=3z_*(z_*-c)^3.
\]

A direct radical formula is
\[
\Phi_c(Q)=\frac{(D+3c)(D-9c)^3}{6912}.
\]
For numerical and interval-certified evaluation, rationalize the small
difference:
\[
D-9c=\frac{D^2-81c^2}{D+9c}
=\frac{24(2Q-3c^2)}{D+9c}.
\]
This yields the better-conditioned exact expression
\[
\boxed{\displaystyle
\Phi_c(Q)=
\frac{2(D+3c)(2Q-3c^2)^3}{(D+9c)^3}
\quad (Q>3c^2/2).}
\]
The only small numerator is now the explicit distance from the activation
threshold \(Q=3c^2/2\), rather than a subtraction of two nearly equal
square-root terms.

The normalized coefficient is
\[
\boxed{\displaystyle
\alpha(c,Q)=\frac{\Phi_c(Q)}{Q^2}
=\frac{2(D+3c)(2Q-3c^2)^3}
{Q^2(D+9c)^3}.}
\]
Equivalently, with \(t=c/z_*\in(0,1)\),
\[
\alpha(c,Q)=\frac{4(1-t)^3}{3(2-t)^2}<\frac13,
\]
because
\[
(2-t)^2-4(1-t)^3=t(8-11t+4t^2)>0.
\]
At \(c=0\), the limit is \(1/3\). For fixed \(c>0\), \(\alpha(c,Q)\)
is nondecreasing in \(Q\), and
\[
\alpha(c,Q)=\frac13\left(1-\frac{2\sqrt3\,c}{\sqrt Q}
+O(c^2/Q)\right)\quad(Q\to\infty).
\]

**Threshold crosswalk:** the established enstrophy lower bound is for the
fixed threshold \(c=1/4\). This pointwise upper bound is valid for every
\(c>0\), but it must only be combined with a lower bound for the same
threshold. In the current argument, use \(c=1/4\).

Run research/check_closed_form_strain_envelope.py to compare the stable
formula, the direct radical formula, and the optimizer expression.
