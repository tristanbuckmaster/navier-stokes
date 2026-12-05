# A quantitative nonlinear–viscous residual floor for DSS profiles

**Date:** 2026-12-05

**Status:** exact necessary estimate for sufficiently regular nonzero profiles; not a profile construction or blow-up theorem.

## 1. Question

The periodic enstrophy barrier gives a uniform lower bound on the profile's gradient. The temporal dilation identity gives a lower bound on the differentiated profile-equation residual. Combining them yields a concrete, certificate-checkable lower bound on the nonlinear–viscous residual. This is useful because it converts two separate profile constraints into one quantitative test.

Consider the unforced three-dimensional profile equation
\[
\partial_sW+\mathcal DW-\nu\Delta W
 +(W\cdot\nabla)W+\nabla q=0,\qquad \nabla\cdot W=0,
\]
where
\[
\mathcal DW=\frac12(y\cdot\nabla W+W),\qquad \nu>0,
\]
and
\[
W(s+S,y)=R\,W(s,R^{-1}y),\qquad R\in O(3).
\]
All space-time norms below are normalized by \(S^{-1}\int_0^S ds\).

Assume enough smoothness and decay to justify the enstrophy identity, Betchov's identity, the Sobolev estimates, and the \(m=1\) temporal dilation identity. In particular, \(\nabla W\), \(y\cdot\nabla^2W\), and \(\partial_s\nabla W\) are in \(L^2([0,S]\times\mathbb R^3)\), and the relevant boundary terms vanish.

## 2. Uniform enstrophy floor

Set
\[
X(s)=\|\nabla W(s)\|_2,\qquad
Y(s)=\|\Delta W(s)\|_2,\qquad G(s)=X(s)^2.
\]
The profile equation gives the enstrophy identity
\[
\frac12G'(s)=-\nu Y(s)^2-N(W(s))-\frac14X(s)^2,
\tag{1}
\]
where
\[
N(W):=\int_{\mathbb R^3}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy.
\]
With (S=(\nabla W+\nabla W^T)/2), the integrated Betchov identity in this convention is
\[
N(W)=\frac43\int_{\mathbb R^3}\operatorname{tr}(S^3)\,dy.
\]
The trace-free symmetric-matrix inequality then implies
\[
|N(W)|\le\frac4{3\sqrt6}\|S\|_3^3,
\qquad S=\frac{\nabla W+\nabla W^T}{2}.
\]
Using the sharp three-dimensional Sobolev constant
\[
\|f\|_6\le C_S\|\nabla f\|_2,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},
\]
interpolation and the divergence-free identities
\[
\|S\|_2^2=\frac12X^2,\qquad
\|\nabla S\|_2^2=\frac12Y^2
\]
give
\[
|N(W)|\le C_{\rm str}X^{3/2}Y^{3/2},
\qquad
C_{\rm str}=\frac{2}{3^{9/4}\pi}.
\tag{2}
\]
For \(r=Y/X\),
\[
\frac{\nu Y^2+\frac14X^2}{X^{3/2}Y^{3/2}}
=\frac1X\left(\nu r^{1/2}+\frac14r^{-3/2}\right)
\ge \frac1X\left(\frac{4\nu}{3}\right)^{3/4}.
\]
Therefore, if
\[
0<X<X_c,\qquad
X_c=C_{\rm str}^{-1}\left(\frac{4\nu}{3}\right)^{3/4}
=3\sqrt6\,\pi\,\nu^{3/4},
\tag{3}
\]
then (1) gives \(G'(s)<0\). A nonzero relative-periodic profile cannot enter this sublevel: \(G\) is periodic, and it cannot increase out of zero or return after strictly decreasing while \(0<G<X_c^2\). The zero-slice case is excluded by the same continuity argument (or the separate DSS zero-slice rigidity lemma). Hence
\[
\boxed{\|\nabla W(s)\|_2\ge X_c
\quad\text{for every }s.}
\tag{4}
\]

This is the uniform enstrophy barrier. Its proof uses the unforced profile equation; it does not apply unchanged to a forced profile.

## 3. Exact differentiated dilation identity

Let \(G_1=\nabla W\), viewed as a matrix field. Differentiating the dilation gives
\[
\nabla(\mathcal DW)
=\frac12(y\cdot\nabla G_1+2G_1).
\]
The operator
\[
K_3=\frac12y\cdot\nabla+\frac34 I
\]
is skew-symmetric on decaying \(L^2(\mathbb R^3)\) matrix fields. Relative periodicity under any \(R\in O(3)\) gives
\[
\|G_1(S)\|_2=\|G_1(0)\|_2,
\]
so the time-boundary term from \(\partial_sG_1\) vanishes. Expanding the square yields
\[
\boxed{
\|\partial_s\nabla W+\nabla(\mathcal DW)\|_{S,L^2}^2
=
\|(\partial_s+K_3)\nabla W\|_{S,L^2}^2
+\frac1{16}\|\nabla W\|_{S,L^2}^2.}
\tag{5}
\]
This is the \(d=3,m=1,\alpha=0\) case of the temporal dilation hierarchy.

Applying the Leray projection to the profile equation and differentiating gives
\[
\partial_s\nabla W+\nabla(\mathcal DW)
=\nu\nabla\Delta W-\nabla\mathbb P[(W\cdot\nabla)W].
\]
Define the projected nonlinear–viscous residual
\[
\mathcal R_W
=\nu\nabla\Delta W-\nabla\mathbb P[(W\cdot\nabla)W].
\]
Then (5) is the exact identity
\[
\boxed{
\|\mathcal R_W\|_{S,L^2}^2
=
\|(\partial_s+K_3)\nabla W\|_{S,L^2}^2
+\frac1{16}\|\nabla W\|_{S,L^2}^2.}
\tag{6}
\]

## 4. Combined residual floor

By (4),
\[
\|\nabla W\|_{S,L^2}^2\ge X_c^2
=54\pi^2\nu^{3/2}.
\]
Substituting in (6) gives
\[
\boxed{
\|\nu\nabla\Delta W-\nabla\mathbb P[(W\cdot\nabla)W]\|_{S,L^2}^2
\ge \frac{27}{8}\pi^2\nu^{3/2}.}
\tag{7}
\]
Equivalently,
\[
\boxed{
\|\nu\nabla\Delta W-\nabla\mathbb P[(W\cdot\nabla)W]\|_{S,L^2}
\ge \frac{3\sqrt6\,\pi}{4}\nu^{3/4}.}
\tag{8}
\]
More precisely, there is an exact excess decomposition:
\[
\boxed{
\begin{aligned}
\|\mathcal R_W\|_{S,L^2}^2-\frac{27}{8}\pi^2\nu^{3/2}
={}&\|(\partial_s+K_3)\nabla W\|_{S,L^2}^2\\
&+\frac1{16}\left(
\|\nabla W\|_{S,L^2}^2-X_c^2
\right).
\end{aligned}}
\tag{9}
\]
Both terms on the right are nonnegative. The first measures temporal/dilation variation beyond the symmetric dilation floor; the second measures enstrophy above the sharp barrier derived here.

Since the Leray projector is an \(L^2\) contraction and commutes with derivatives, the triangle inequality also gives the simpler but weaker budget
\[
\boxed{
\nu\|\nabla\Delta W\|_{S,L^2}
+\|\nabla((W\cdot\nabla)W)\|_{S,L^2}
\ge \frac{3\sqrt6\,\pi}{4}\nu^{3/4}.}
\tag{10}
\]

## 5. How this can audit a profile certificate

A candidate profile certificate that claims an exact unforced profile must be compatible with (7)–(9). In particular, interval bounds for the third derivatives and for the projected nonlinear gradient can be used to enclose the left-hand side of (7). A verified upper bound below \(27\pi^2\nu^{3/2}/8\) would contradict the combined necessary conditions and would expose either a certificate error or a mismatch in the stated profile hypotheses.

Conversely, satisfying this lower bound does not establish profile existence. It is a necessary consistency check, not a substitute for the full certificate-to-profile argument. The currently public Alpöge–Buckmaster repository does not contain the numerical certificate, so no candidate-specific evaluation is claimed here.

## 6. Scope

- The enstrophy barrier (4) is for a nonzero, sufficiently regular, relative-periodic profile of the **unforced** three-dimensional equations.
- The residual identity (6) additionally requires the stated \(L^2\) integrability of \(y\cdot\nabla^2W\) and \(\partial_s\nabla W\).
- The formal weak-profile statement alone does not automatically provide these classical derivative hypotheses; the paper's regularity/decay upgrade or an independent justification is needed.
- The result does not construct a profile, verify the missing numerical certificate, prove stability, or establish finite-time blow-up.
- A forced profile has an additional forcing residual and does not obey (7) without an extra forcing term.

**Evidence classification:** the enstrophy floor and temporal dilation identity are exact conditional estimates; (7)–(10) are their rigorous combined consequences under the stated smoothness and decay assumptions.
