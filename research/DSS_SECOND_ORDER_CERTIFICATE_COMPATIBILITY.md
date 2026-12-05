# Second-order certificate compatibility inequality for DSS profiles

**Date:** 2026-12-05

**Status:** exact necessary inequality for a smooth unforced profile with the stated global decay envelopes; no profile or blow-up construction is claimed.

## 1. Objective

The unweighted differentiated residual floor is useful but requires third derivatives. The weighted order-zero dilation identity can be combined with the enstrophy barrier and the profile's pointwise decay envelopes to obtain a necessary certificate inequality using only \(W\), \(\nabla W\), \(\nabla^2W\), and \(\nabla q\).

This is more directly compatible with the low-order decay hypotheses displayed for the proposed backward discretely self-similar profile.

Assume the three-dimensional unforced profile equation
\[
\partial_sW+\mathcal DW-\nu\Delta W
 +(W\cdot\nabla)W+\nabla q=0,\qquad
\nabla\cdot W=0,
\]
with \(\mathcal DW=\frac12(y\cdot\nabla W+W)\), \(\nu>0\), and relative periodicity under an orthogonal map. Let \(r=|y|\), and suppose uniformly in \(s\)
\[
|W(s,y)|\le C_0(1+r)^{-1},
\]
\[
|\nabla W(s,y)|\le C_1(1+r)^{-2},
\]
\[
|\nabla^2W(s,y)|\le C_2(1+r)^{-3},
\]
\[
|\nabla q(s,y)|\le C_q(1+r)^{-3}.
\tag{1}
\]
The constants are global envelope constants in the same Euclidean/Frobenius conventions as the norms.

## 2. Weighted order-zero dilation estimate

For \(1<\alpha<3\), use \(w_\alpha=r^{-\alpha}\). The weighted temporal dilation identity gives
\[
\frac{\alpha-1}{4}\|W\|_{S,\alpha,0}
\le \|\partial_sW+\mathcal DW\|_{S,\alpha,0}.
\]
Here
\[
\|F\|_{S,\alpha,0}^2
=\frac1S\int_0^S\int_{\mathbb R^3}|F(s,y)|^2r^{-\alpha}\,dy\,ds.
\]
The profile equation, without applying the Leray projector, therefore gives
\[
\boxed{
\frac{\alpha-1}{4}\|W\|_{S,\alpha,0}
\le
\nu\|\Delta W\|_{S,\alpha,0}
+\|(W\cdot\nabla)W\|_{S,\alpha,0}
+\|\nabla q\|_{S,\alpha,0}.}
\tag{2}
\]
This form retains the pressure explicitly and requires no weighted Calderón–Zygmund constant.

## 3. Lower bound for the weighted velocity norm

For each \(s\), integration by parts gives
\[
X(s)^2:=\|\nabla W(s)\|_2^2
=-\int_{\mathbb R^3}W\cdot\Delta W\,dy.
\]
The boundary term vanishes under (1). By weighted Cauchy–Schwarz,
\[
X(s)^2
\le
\|W(s)\,r^{-\alpha/2}\|_2
\|r^{\alpha/2}\Delta W(s)\|_2.
\]
Average in \(s\), apply Cauchy–Schwarz in time, and use the uniform enstrophy barrier
\[
X(s)\ge X_c=3\sqrt6\,\pi\,\nu^{3/4}.
\]
It follows that
\[
\boxed{
\|W\|_{S,\alpha,0}
\ge
\frac{X_c^2}
{\|r^{\alpha/2}\Delta W\|_{L^2_sL^2_y}}.}
\tag{3}
\]
The denominator is finite under (1) for \(1<\alpha<3\).

## 4. Exact envelope integrals

Let
\[
J_\alpha
:=\int_0^\infty r^{2-\alpha}(1+r)^{-6}\,dr
=B(3-\alpha,3+\alpha)
=\frac{\Gamma(3-\alpha)\Gamma(3+\alpha)}{\Gamma(6)}.
\]
Beta symmetry gives
\[
\int_0^\infty r^{2+\alpha}(1+r)^{-6}\,dr=J_\alpha.
\]
Since \(|\Delta W|\le\sqrt3\,C_2(1+r)^{-3}\), the bounds (1) imply
\[
\|r^{\alpha/2}\Delta W\|_{L^2_sL^2_y}
\le C_2\sqrt{12\pi J_\alpha},
\]
\[
\|\Delta W\|_{S,\alpha,0}
\le C_2\sqrt{12\pi J_\alpha},
\]
\[
\|(W\cdot\nabla)W\|_{S,\alpha,0}
\le C_0C_1\sqrt{4\pi J_\alpha},
\]
\[
\|\nabla q\|_{S,\alpha,0}
\le C_q\sqrt{4\pi J_\alpha}.
\tag{4}
\]
The factors \(4\pi\) are the surface area of the unit sphere; the radial integrals are exactly \(J_\alpha\).

## 5. General necessary certificate inequality

Combining (2), (3), and (4) yields
\[
\frac{\alpha-1}{4}
\frac{X_c^2}{C_2\sqrt{12\pi J_\alpha}}
\le
\nu C_2\sqrt{12\pi J_\alpha}
+(C_0C_1+C_q)\sqrt{4\pi J_\alpha}.
\]
Equivalently,
\[
\boxed{
(\alpha-1)X_c^2
\le
16\sqrt3\,\pi J_\alpha\,C_2
\left(\sqrt3\,\nu C_2+C_0C_1+C_q\right),
\quad 1<\alpha<3.}
\tag{5}
\]
This is a necessary compatibility condition on the global decay constants of any profile satisfying the assumptions.

## 6. A rational-weight specialization

Choose \(\alpha=5/3\). Then
\[
J_{5/3}
=B\left(\frac43,\frac{14}{3}\right)
=\frac{44\pi}{729\sqrt3}.
\]
Using \(X_c^2=54\pi^2\nu^{3/2}\), (5) simplifies exactly to
\[
36\pi^2\nu^{3/2}
\le
\frac{704\pi^2}{729}C_2
\left(\sqrt3\,\nu C_2+C_0C_1+C_q\right).
\]
Cancel \(\pi^2\):
\[
\boxed{
\frac{6561}{176}\,\nu^{3/2}
\le
C_2\left(\sqrt3\,\nu C_2+C_0C_1+C_q\right).}
\tag{6}
\]
All numerical coefficients in (6) are exact. The choice \(\alpha=5/3\) is convenient because the beta integral is closed form; it is not asserted to be the optimizer over \(\alpha\).

## 7. How to use this in the certificate audit

If the computer-assisted profile certificate supplies verified global constants \(C_0,C_1,C_2,C_q\) in the conventions of (1), then (6) is an immediate consistency check.

- If the verified constants violate (6), the claimed profile cannot satisfy all the stated hypotheses simultaneously.
- If (6) holds, this only passes one necessary test. It does not establish the existence of a profile.
- If the certificate gives piecewise bounds rather than global constants, the same proof can be repeated with direct certified integrals of the piecewise envelopes instead of the scalar \(C_j\).

The derivation uses only the order-zero weighted dilation identity, the periodic enstrophy barrier, integration by parts, and explicit radial integrals. It does not require third derivatives or a weighted Leray-projection bound.

## 8. Scope and limitations

- This is for the **unforced** profile equation. A forcing term contributes an additional weighted norm on the right of (2).
- It assumes a smooth profile and the global envelopes (1), including the pressure-gradient envelope.
- The enstrophy barrier requires the regularity and decay needed for the Betchov/Sobolev argument.
- It is a necessary certificate-compatibility condition, not a construction, stability result, or blow-up theorem.
- No candidate-specific numerical constants are available here; the missing certificate must be recovered before (6) can be evaluated for the Alpöge–Buckmaster candidate.

**Evidence classification:** exact conditional estimate, with exact beta-integral constants and a certificate-checkable consequence.
