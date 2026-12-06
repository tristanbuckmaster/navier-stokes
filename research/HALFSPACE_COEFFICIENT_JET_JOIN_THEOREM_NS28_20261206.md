# Exact half-space coefficient jets for Appendix B plane joins

**Task:** NS-28
**Base:** \`a5d95efe152c6efb5731e7856187fe027caf2499\`
**Classification:** R1 conditional analytic criterion with an exact-rational reference checker.
**Scope:** Cross-plane joins at \(z=y_3=0\), away from the axis \(\rho=0\).

This note strengthens the existing \`INTERFACE_JUMP_AUDIT.md\` and
\`interface_join_audit.py\`. The existing tool checks supplied trace arrays.
The new criterion reconstructs the first three physical normal jets from
upper/lower coefficient polynomials in a common radial-phase coordinate.
It does not inspect or certify the unavailable Alpöge–Buckmaster artifact.

## 1. Hypotheses and representation

Set
\[
z=y_3,\qquad \rho=(y_1^2+y_2^2)^{1/2}>0,\qquad
r=(\rho^2+z^2)^{1/2},\qquad \eta=|z|/r.
\]
Assume there is one physical-coordinate function \(\sigma(y)\), smooth across
\(z=0\), used on both sides. On each common-refined \(\sigma\)-cell, suppose
\[
F^\pm(y)=\sum_{b=0}^{B}c_b^\pm(\sigma(y))\,\eta^b,\qquad z\gtrless0,
\]
where each \(c_b^\pm\) is a polynomial in the same *global* \(\sigma\)
coordinate (ascending monomial basis). The upper and lower partitions may
differ. Before comparison, both must be expressed in the same physical
\(\sigma\), not in unrelated cell-local coordinates.

The coefficient functions are assumed smooth on their cells. Their own
internal-cell spline joins are a separate obligation and are **not** checked
by the cross-plane checker.

At the plane,
\[
\eta=0,\quad
\partial_z\eta|_{0^+}=1/\rho,\quad
\partial_z\eta|_{0^-}=-1/\rho,\quad
\partial_{zz}\eta|_{0^\pm}=0.
\]
Tangential derivatives of \(\eta\) vanish at the plane; mixed derivatives
differentiate the factors \(1/\rho\). Since the coefficient identities below
hold as functions of \(\sigma\), their tangential derivatives also agree.

## 2. Coefficient-jet theorem

Define the coefficient defects
\[
J_0=c_0^+-c_0^-,\qquad
J_1=c_1^++c_1^-,\qquad
J_2=c_2^+-c_2^-.
\]
Then, under the common-\(\sigma\) and common-basis hypotheses:

1. \(F\) is continuous across the plane iff \(J_0=0\).
2. Once \(J_0=0\), the first physical normal derivatives agree iff
   \(J_1=0\), because
   \[
   [\partial_zF]_{0^-}^{0^+}=J_1(\sigma_0)/\rho.
   \]
3. Once \(J_0=J_1=0\), the second physical normal derivatives agree iff
   \(J_2=0\), because
   \[
   [\partial_{zz}F]_{0^-}^{0^+}=2J_2(\sigma_0)/\rho^2.
   \]

Consequently, full \(C^2\) matching is equivalent to
\[
\boxed{c_0^+=c_0^-,\qquad c_1^+=-c_1^-,\qquad c_2^+=c_2^-}
\]
as polynomial identities on every common-refined \(\sigma\)-cell. Terms
\(b\geq3\) vanish to order at least three in \(|z|\), so they do not affect
these jets.

The identities are necessary and sufficient for the cross-plane \(C^2\)
jet under the stated representation. They do not imply the required
regularity at internal \(\sigma\)-cell boundaries or at \(\rho=0\).

For the special even extension with identical upper/lower coefficient
polynomials, \(c_b^+=c_b^-\), the \(C^1\) condition reduces to \(c_1=0\).
That shortcut is invalid for genuinely different upper/lower arrays; the
general condition is \(c_1^+=-c_1^-\).

## 3. Distributional interpretation

For a piecewise-smooth scalar, a value jump \(J_0\neq0\) puts a delta in its
first normal derivative and a delta-prime in its second normal derivative.
If \(J_0=0\) but \(J_1\neq0\), then
\[
\partial_{zz}F=(\partial_{zz}F)_{\rm pw}
+\frac{J_1(\sigma_0)}{\rho}\,\delta_{z=0}.
\]
This is the surface measure omitted by an integration-by-parts calculation
that retains only the a.e. piecewise Hessian.

If \(J_0=J_1=0\) but \(J_2\neq0\), the distributional Hessian has no surface
measure, but the classical second-normal traces differ by
\(2J_2/\rho^2\); the full \(C^2\) join still fails.

### Check against the Appendix B.20 D-term

For the reported local expression
\[
D(r,z)=\frac12+\frac14\frac{|z|}{\sqrt{r^2+z^2}}
=\frac12+\frac14\eta,
\]
the two sides have \(c_1^+=c_1^-=1/4\). Thus \(J_1=1/2\), and the
distributional Hessian coefficient is \(1/(2\rho)\), agreeing with the
one-sided derivative jump recorded in
\`ALPOGE_BUCKMASTER_APPENDIX_B20_D_TERM_INTERFACE_TEST_20261206.md\`.
This recovers the exact local jump; it does not independently reproduce the
reported localized \(O(\varepsilon)\) versus \(O(\varepsilon^2)\) comparison.

## 4. Exact-rational checker

\`halfspace_coefficient_jet_audit.py\` accepts piecewise polynomial
coefficients in the global monomial basis. It validates exact rational
inputs, validates that each side's cells form a partition of the same
\(\sigma\)-domain, constructs the union/common refinement of both partitions,
and checks \(J_0,J_1,J_2\) on every refined interval.

The report separates C0, C1 and C2 results and labels the distributional
defect. It always sets \`full_certificate_verified=false\`. It does not:
- verify that the declared \(\sigma\)-definition hash describes the actual
  physical coordinate map;
- verify internal spline joins within either half-space;
- support interval-valued coefficient enclosures (overlap with zero is
  UNKNOWN, not equality);
- inspect certificate bytes, the Arb/FLINT computation, or all fifteen
  \`CellSystemCondition\` predicates;
- handle the axis \(\rho=0\).

Run:
\`\`\`sh
python3 -B -m unittest research.test_halfspace_coefficient_jet_audit -v
python3 -B research/halfspace_coefficient_jet_audit.py --help
\`\`\`

## 5. Dependencies and next obligation

This is an R1 refinement of the Appendix B certificate route. It depends on
the exact physical \(\sigma\)-map and coefficient basis being transcribed
correctly from the paper and serialized artifact. It is a stronger
coefficient-level precheck than the existing trace-array audit, not a
certificate replay.

Next: obtain the actual certificate, hash it before parsing, extract the
upper/lower spline coefficients and their partitions, normalize both sides
to the same physical \(\sigma\), run this checker, and independently verify
the internal spline joins and remaining Appendix B inequalities. The
certificate artifact and its external interval replay remain the decisive
unclosed gate.


## 6. Full physical normal-jet formulas for a nontrivial sigma map

The reduced jump formulas above do not require the physical coordinate
\(\sigma(y)\) to be independent of the normal variable. To make the
cancellation explicit, fix a point on \(z=0\), write
\(s=\sigma(y_1,y_2,0)\), and let
\(s_z=\partial_z\sigma|_{z=0}\) and
\(s_{zz}=\partial_{zz}\sigma|_{z=0}\). These are common physical jets
because the same smooth map \(\sigma(y)\) is used on both half-spaces.

Differentiating
\[
F^\pm=c_0^\pm(\sigma)+c_1^\pm(\sigma)\eta
+c_2^\pm(\sigma)\eta^2+O(\eta^3)
\]
one-sidedly at fixed tangential coordinates gives the exact trace defects
\[
\boxed{[F]_0=J_0(s),}
\]
\[
\boxed{[\partial_zF]_0
=J_0'(s)s_z+\frac{J_1(s)}{\rho},}
\]
and
\[
\boxed{[\partial_{zz}F]_0
=J_0''(s)s_z^2+J_0'(s)s_{zz}
+\frac{2J_1'(s)s_z}{\rho}
+\frac{2J_2(s)}{\rho^2}.}
\]
Here the jump convention is upper trace minus lower trace, and
\(J_0=c_0^+-c_0^-\), \(J_1=c_1^++c_1^-\), and
\(J_2=c_2^+-c_2^-\).

For example, the cross term in the second derivative is
\(2(c_1^+)'s_z/\rho-2(c_1^-)'s_z(-1/\rho)\), which is
\(2J_1's_z/\rho\). This is the term that must not be omitted when
\(\sigma\) has a nonzero normal derivative. Likewise, the first two
terms are the ordinary chain-rule contribution from the zeroth coefficient.

These formulas show the sequential necessity of the coefficient identities:
continuity for every plane point forces \(J_0=0\); with that identity,
first-normal-derivative matching forces \(J_1=0\); with both identities,
second-normal-derivative matching forces \(J_2=0\). Conversely, if the
three polynomial identities hold on every common-refined cell, all three
physical normal traces match for every smooth common \(\sigma\)-map,
including maps with \(s_z\ne0\).

Tangential and mixed second-order matching then follows by differentiating
the matching trace identities along the plane. This closes the chain-rule
detail in the cross-plane theorem, while leaving the previously listed
internal-cell, axis, physical-map-authentication and certificate-replay
obligations unchanged.
