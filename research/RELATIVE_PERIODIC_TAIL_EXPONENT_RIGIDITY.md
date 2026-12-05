# Relative-periodic rigidity of algebraic tails in the unforced profile equation

**Date:** 2026-12-05
**Status:** conditional asymptotic lemma and coefficient audit; not a profile-existence or blow-up theorem.
**Target:** smooth unforced three-dimensional incompressible Navier–Stokes profiles on \(\mathbb R^3\).

## 1. Profile equation and recurrence

Consider
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0,\quad \nu>0.
\]
Assume relative periodicity under a fixed orthogonal spatial isometry:
\[
W(s+S,y)=QW(s,Q^Ty),\qquad Q\in O(3),\quad S>0.
]
This includes strict similarity-time periodicity as \(Q=I\).

Write \(r=|y|\), \(\theta=y/r\). All asymptotic statements below are uniform in \(s\) over one period and in \(\theta\in S^2\). They include the indicated spatial and time derivative control; pointwise size bounds alone are not sufficient to pass the profile equation to the leading coefficient.

## 2. Leading algebraic-tail hypothesis

Suppose for some \(\alpha>0\) there is a smooth angular coefficient \(A(s,\theta)\) such that
\[
W(s,r\theta)=r^{-\alpha}A(s,\theta)+o(r^{-\alpha}),
\]
with
\[
\nabla_y^j\!\left(W-r^{-\alpha}A\right)
=o(r^{-\alpha-j}),\qquad j=1,2,
\]
and
\[
\partial_s\!\left(W-r^{-\alpha}A\right)=o(r^{-\alpha}).
\]
Assume also
\[
\nabla q=O(r^{-2\alpha-1}).
\]
This pressure hypothesis is explicit. It is consistent with the usual quadratic pressure scaling for a field of size \(r^{-\alpha}\), but it must be justified for the particular profile and pressure normalization under study.

These assumptions imply
\[
\Delta W=O(r^{-\alpha-2}),\qquad
(W\cdot\nabla)W=O(r^{-2\alpha-1}),\qquad
\nabla q=O(r^{-2\alpha-1}).
\]
For every \(\alpha>0\), all three terms are \(o(r^{-\alpha})\).
## 3. Leading-exponent rigidity

Define the similarity drift operator
\[
\mathcal L_0 W
=\partial_s W+\frac12(y\cdot\nabla W+W).
\]
The profile equation gives
\[
\mathcal L_0 W
=\nu\Delta W-(W\cdot\nabla)W-\nabla q.
\]
For a homogeneous field \(r^{-\alpha}A(s,\theta)\),
\[
\frac12(y\cdot\nabla+1)(r^{-\alpha}A)
=\frac{1-\alpha}{2}r^{-\alpha}A.
\]
Multiplying the profile equation by \(r^\alpha\) and taking \(r\to\infty\) therefore yields
\[
\boxed{\partial_s A+\frac{1-\alpha}{2}A=0.} \tag{1}
\]
Hence
\[
A(s+S,\theta)
=e^{(\alpha-1)S/2}A(s,\theta).
\]

On the other hand, the relative-periodic recurrence and the uniform asymptotic expansion imply
\[
A(s+S,\theta)=QA(s,Q^T\theta).
\]
Since \(Q\) preserves angular measure and vector length,
\[
\|A(s+S)\|_{L^2(S^2)}
=\|A(s)\|_{L^2(S^2)}.
\]
Combining this with (1),
\[
\|A(s)\|_2
=e^{(\alpha-1)S/2}\|A(s)\|_2.
\]
Because \(S>0\), a nonzero coefficient is possible only when
\[
\boxed{\alpha=1.}
\]

When \(\alpha=1\), equation (1) also gives
\[
\partial_s A=0,
\qquad A(\theta)=QA(Q^T\theta).
\]
Thus the leading angular coefficient is stationary in similarity time and invariant under the return isometry.

**Conclusion:** under the stated derivative and pressure hypotheses, a nonzero algebraic leading tail of a relative-periodic unforced profile must have the critical velocity decay \(r^{-1}\). A nonzero leading coefficient with any other positive power is incompatible with relative periodicity.
## 4. Gap for the first correction after an \(r^{-1}\) tail

Assume the leading coefficient is nonzero and write a stronger expansion
\[
W(s,r\theta)
=r^{-1}A(\theta)+r^{-\beta}B(s,\theta)
+o_{C^2}(r^{-\beta}),
\qquad 1<\beta<3,
\]
with the corresponding \(s\)-derivative remainder \(o(r^{-\beta})\), and with
\[
\nabla q=O(r^{-3}).
\]
The leading \(r^{-1}A\) term is annihilated by the similarity drift. Its viscous, quadratic, and pressure contributions are all \(O(r^{-3})\). Since \(\beta<3\), these are \(o(r^{-\beta})\).

The coefficient of \(r^{-\beta}\) in the profile equation is therefore
\[
\boxed{\partial_s B+\frac{1-\beta}{2}B=0.} \tag{2}
\]
Relative periodicity gives
\[
B(s+S,\theta)=QB(s,Q^T\theta),
\]
so its angular \(L^2\) norm is periodic. Equation (2), however, gives
\[
\|B(s+S)\|_2
=e^{(\beta-1)S/2}\|B(s)\|_2.
\]
For \(\beta>1\), the multiplier is strictly greater than one. Consequently
\[
\boxed{B\equiv0\qquad (1<\beta<3).}
\]

This is a spectral gap for a two-term algebraic expansion: after a nonzero \(r^{-1}\) leading tail, no nonzero relative-periodic correction can occur at an exponent strictly between \(1\) and \(3\), under the stated asymptotic control.

## 5. The resonant \(r^{-3}\) coefficient

At \(\beta=3\), the leading viscous, nonlinear, and pressure terms are no longer lower order. Suppose
\[
W=r^{-1}A+r^{-3}B(s,\theta)+o_{C^2}(r^{-3}),
\qquad
q=r^{-2}P(\theta)+o_{C^1}(r^{-2}),
\]
with the corresponding uniform derivative expansions. Set
\[
W_A(y)=r^{-1}A(\theta),\qquad q_A(y)=r^{-2}P(\theta),
\]
and define \(\mathcal F_A(\theta)\) by
\[
-\nu\Delta W_A+(W_A\cdot\nabla)W_A+\nabla q_A
=r^{-3}\mathcal F_A(\theta).
\]
The \(r^{-3}\) coefficient of the profile equation is
\[
\boxed{\partial_s B-B+\mathcal F_A=0.} \tag{3}
\]
The leading coefficient \(A\) is invariant under the return isometry. Assume the pressure is normalized through a covariant Poisson/Riesz representation, so its gradient inherits the same recurrence; then the leading pressure coefficient \(P\), and hence \(\mathcal F_A\), are also covariant under \(Q\). Without this pressure-covariance condition, the coefficient conclusion below is not justified. The general solution of (3) is
\[
B(s,\theta)=\mathcal F_A(\theta)+e^s C(\theta).
\]
Relative periodicity preserves the angular \(L^2\) norm of \(C\), whereas the homogeneous factor multiplies that norm by \(e^S\) over one period. Thus \(C=0\), and
\[
\boxed{B(\theta)=\mathcal F_A(\theta).}
\]
The first allowed correction is therefore not free: its coefficient is fixed by the viscous, nonlinear, and pressure residual of the leading homogeneous tail.

If an expansion instead asserts that the first correction occurs strictly after \(r^{-3}\), then the order-\(r^{-3}\) residual must vanish:
\[
\mathcal F_A=0.
\]
This gives a concrete compatibility test for a proposed far-field expansion.

## 6. Consequence for cutoff-energy asymptotics

For \(W\sim r^{-1}A(\theta)\), the leading \(O(R)\) terms in the localized \(L^2\) identity must be combined:
\[
E_R=\int \chi_R^2|W|^2\,dy,\qquad
D_R=\int |W|^2\,y\cdot\nabla(\chi_R^2)\,dy.
\]
The drift contribution is \(-\tfrac14(E_R+D_R)\). For the homogeneous \(r^{-1}\) tail, its leading coefficient cancels because
\[
\chi(\rho)^2+\rho\frac{d}{d\rho}\chi(\rho)^2
=\frac{d}{d\rho}\bigl(\rho\chi(\rho)^2\bigr).
\]
The correction gap above further shows that a generic nonzero \(r^{-1-\delta}\) correction with \(0<\delta<2\) is not compatible with the unforced relative-periodic profile equation under these hypotheses. The first possible correction is at \(r^{-3}\), where the cutoff contribution is integrable at infinity.

This links the profile equation to the cutoff-flux audit: the cancellation is not an independent assumption about the cutoff, and the subleading coefficient must satisfy the profile equation.
## 7. How to use this result against a candidate profile

For a candidate discretely self-similar profile, the next checks are:

1. Establish the exact recurrence map \(Q\) and period \(S\).
2. Obtain a uniform far-field expansion, including first and second spatial derivatives and the similarity-time derivative.
3. Determine whether a nonzero \(r^{-1}\) angular coefficient \(A\) exists.
4. Check that \(A\) is independent of \(s\) and invariant under \(Q\).
5. Test whether any fitted \(r^{-\beta}\) correction with \(1<\beta<3\) vanishes at the level of a rigorous remainder estimate.
6. If an \(r^{-3}\) coefficient is present, compare it with \(\mathcal F_A\) from (3).

A finite-grid fit is only exploratory evidence. A theorem-level use requires uniform tail bounds and validated errors.

## 8. Scope and limitations

- This is a conditional asymptotic result; it does not establish that a candidate profile has the assumed expansion.
- The pressure-gradient bound is a separate hypothesis and must be derived from the candidate's pressure representation or imposed as a verified estimate.
- A bound \(W=O(r^{-1})\) alone does not imply an asymptotic coefficient \(A\), nor the derivative expansions used here.
- The result does not exclude non-algebraic tails or profiles without a leading homogeneous asymptotic expansion; logarithmic or more general polyhomogeneous corrections require a separate ansatz and remainder analysis.
- A time-dependent isometry, a non-isometric return map, translations, or a forced profile equation require a separate recurrence argument.
- It does not construct a profile, verify a numerical certificate, establish localization to smooth finite-energy initial data, or prove finite-time blow-up.

**Research value:** the lemma turns a broad tail-decay assumption into a sharply testable asymptotic structure: a nonzero \(r^{-1}\) leading term, no intermediate algebraic correction in \(r^{-1-\delta}\) for \(0<\delta<2\), and a forced \(r^{-3}\) coefficient.
