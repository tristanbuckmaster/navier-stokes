# Unified weighted derivative hierarchy for DSS dilation coercivity

**Date:** 2026-12-05

**Status:** exact conditional operator identity and necessary profile inequalities; not a profile-existence or blow-up theorem.

**Parent work:** \`DSS_TEMPORAL_DILATION_COERCIVITY.md\` and \`WEIGHTED_TEMPORAL_DILATION_COERCIVITY.md\`, branch \`research/low-frequency-scale-obstruction-20261205\`.

## 1. Setting and notation

Let \(d\ge2\), \(w_\alpha(y)=|y|^{-\alpha}\), and \(|\alpha|<d\). This power weight is in \(A_2(\mathbb R^d)\), so the Leray projector is bounded on \(L^2(w_\alpha)\). Define the period-normalized weighted derivative norm
\[
\|F\|_{S,\alpha,m}^2
=\frac1S\int_0^S\int_{\mathbb R^d}
|\nabla^m F(s,y)|^2 |y|^{-\alpha}\,dy\,ds.
\]
Here \(\nabla^mF\) is the full derivative tensor with its Euclidean/Frobenius norm.

Consider
\[
\partial_s W+\mathcal D W-\nu\Delta W
 +(W\cdot\nabla)W+\nabla q=0,\qquad
\nabla\cdot W=0,
\]
where
\[
\mathcal D W=\frac12(y\cdot\nabla W+W),\qquad \nu>0.
\]
Assume relative periodicity
\[
W(s+S,y)=R\,W(s,R^{-1}y),\qquad R\in O(d).
\]
For the order-\(m\) identity assume \(G_m=\nabla^mW\), \(y\cdot\nabla G_m\), and \(\partial_sG_m\) are in the weighted space-time \(L^2\), with the integrations by parts justified by decay or cutoff limits. For \(m\ge1\), the corresponding higher spatial derivatives must also be integrable. The \(m=0\) case is the one directly compatible with a \(1/r\) velocity tail.

For a \(1/r\) tail, \(W\in L^2(w_\alpha)\) at infinity when \(\alpha>d-2\). Thus in three dimensions choose \(1<\alpha<3\). This also lies in the \(A_2\) range.

## 2. Weighted dilation commutator

For every multi-index \(\gamma\) of order \(m\),
\[
\partial^\gamma(y\cdot\nabla W)
=y\cdot\nabla(\partial^\gamma W)+m\,\partial^\gamma W.
\]
Consequently,
\[
\nabla^m(\mathcal D W)
=\frac12\big(y\cdot\nabla G_m+(m+1)G_m\big).
\]

The weighted integration-by-parts identity is
\[
\operatorname{Re}\langle y\cdot\nabla G,G\rangle_{L^2(w_\alpha)}
=-\frac{d-\alpha}{2}\|G\|_{L^2(w_\alpha)}^2,
\]
because \(\operatorname{div}(y w_\alpha)=(d-\alpha)w_\alpha\). The boundary term at the origin vanishes for \(\alpha<d\); at infinity it vanishes under the stated decay (for a \(1/r\) profile and its derivatives, \(\alpha>d-2\) suffices).

Set
\[
K_{d,\alpha}=\frac12y\cdot\nabla+\frac{d-\alpha}{4}I,
\qquad
c_{d,\alpha,m}=\frac{2m+2-d+\alpha}{4}.
\]
Then \(K_{d,\alpha}\) is skew-symmetric in \(L^2(w_\alpha)\), and
\[
\nabla^m(\mathcal D W)=(K_{d,\alpha}+c_{d,\alpha,m})G_m.
\tag{1}
\]

## 3. Exact period identity for every orthogonal recurrence

The relative-periodicity condition implies
\[
G_m(S,y)=R\,G_m(0,R^{-1}y)(R^{-1})^{\otimes m}.
\]
Since \(R\) is orthogonal and the weight is radial,
\[
\|G_m(S)\|_{L^2(w_\alpha)}
=\|G_m(0)\|_{L^2(w_\alpha)}.
\]
This is true for every \(R\in O(d)\), including reflections. No logarithm of \(R\), co-rotating frame, or assumption \(R\in SO(d)\) is needed.

Therefore
\[
\frac1S\operatorname{Re}\int_0^S
\langle\partial_sG_m,G_m\rangle_{L^2(w_\alpha)}\,ds=0,
\]
and skew-symmetry gives the same zero real quadratic form for \(K_{d,\alpha}\). Expanding the square in (1) yields the exact identity
\[
\boxed{
\begin{aligned}
\|\partial_sW+\mathcal DW\|_{S,\alpha,m}^2
={}&\|\partial_sG_m+K_{d,\alpha}G_m\|_{S,\alpha,0}^2\\
&+c_{d,\alpha,m}^2\|W\|_{S,\alpha,m}^2.
\end{aligned}}
\tag{2}
\]
In particular, whenever \(c_{d,\alpha,m}\ne0\),
\[
\boxed{
\|\partial_sW+\mathcal DW\|_{S,\alpha,m}
\ge |c_{d,\alpha,m}|\|W\|_{S,\alpha,m}.}
\tag{3}
\]

For the three-dimensional \(1/r\)-tail range \(1<\alpha<3\),
\[
c_{3,\alpha,m}=\frac{2m+\alpha-1}{4}>0
\qquad(m\ge0).
\]
Examples are \(c_{3,2,0}=1/4\), \(c_{3,2,1}=3/4\), and \(c_{3,2,2}=5/4\). The unweighted hierarchy is recovered by setting \(\alpha=0\): in \(d=3\), \(c_{3,0,m}=(2m-1)/4\), positive for \(m\ge1\).

The key point is that time periodicity cancels only the time-boundary term. The symmetric part of the dilation operator remains as a strictly positive multiple of the profile norm. Relative rotation or reflection cannot cancel it.

## 4. Necessary inequality for an exact profile

The dilation field \(\mathcal DW\) is divergence-free whenever \(W\) is. With the canonical whole-space pressure normalization, applying the Leray projector gives
\[
(\partial_s+\mathcal D)W
=\nu\Delta W-\mathbb P[(W\cdot\nabla)W].
\]
The weighted \(A_2\) theorem gives a finite operator norm \(C_{d,\alpha}\) for \(\mathbb P\) on \(L^2(w_\alpha)\); it commutes with derivatives. Combining this with (3) gives
\[
\boxed{
|c_{d,\alpha,m}|\|W\|_{S,\alpha,m}
\le \nu\|W\|_{S,\alpha,m+2}
+C_{d,\alpha}\|(W\cdot\nabla)W\|_{S,\alpha,m}.}
\tag{4}
\]
For \(m=0\), the assumptions \(|W|\lesssim(1+|y|)^{-1}\), \(|\nabla W|\lesssim(1+|y|)^{-2}\), and \(|\nabla^2W|\lesssim(1+|y|)^{-3}\), with \(d-2<\alpha<d\), make the displayed norms finite. Higher \(m\) require the corresponding higher derivative decay.

Equation (4) is a necessary constraint on an exact relative-periodic profile. It is not an existence result. If a noncanonical harmonic pressure gradient is allowed, its removal by \(\mathbb P\) must be justified separately; the decaying pressure normalization is the intended hypothesis here.

## 5. Large-scale family obstruction, including amplitude scaling

Consider a relative-periodic family
\[
W_L(s,y)=L^{-\beta}\Phi_L(s,y/L),\qquad L\to\infty,
\]
with the same dimension, weight, and derivative order. Assume a nondegenerate rescaled shape and uniform bounds:
\[
\inf_L\|\Phi_L\|_{S,\alpha,m}\ge c_0>0,
\]
\[
\sup_L\left(
\|\Phi_L\|_{S,\alpha,m+2}
+\|(\Phi_L\cdot\nabla_z)\Phi_L\|_{S,\alpha,m}
\right)\le C_0.
\]
The period-normalized norms make this statement valid even if the periods vary with \(L\).

A change of variables \(y=Lz\) gives
\[
\|W_L\|_{S,\alpha,m}
=L^{(d-\alpha)/2-\beta-m}
 \|\Phi_L\|_{S,\alpha,m},
\]
\[
\|\Delta W_L\|_{S,\alpha,m}
=L^{(d-\alpha)/2-\beta-m-2}
 \|\Delta\Phi_L\|_{S,\alpha,m},
\]
and
\[
\|(W_L\cdot\nabla_y)W_L\|_{S,\alpha,m}
=L^{(d-\alpha)/2-2\beta-m-1}
 \|(\Phi_L\cdot\nabla_z)\Phi_L\|_{S,\alpha,m}.
\]
The necessary inequality (4), divided by the left-hand scale, would imply
\[
|c_{d,\alpha,m}|c_0
\le \nu C_0 L^{-2}
 +C_{d,\alpha}C_0 L^{-\beta-1}.
\]
If \(\beta>-1\) and \(c_{d,\alpha,m}\ne0\), the right-hand side tends to zero, a contradiction.

A family that saturates or lies below a \(1/r\) velocity envelope at its scale \(r\asymp L\) has \(\beta\ge1\), provided the rescaled shapes are uniformly bounded and nonzero there. Thus every such tail-compatible large-scale family is excluded under the stated uniform derivative and nonlinear bounds. The stationary \(\beta=0\) case and the \(1/r\)-compatible \(\beta=1\) case are both included.

## 6. Pressure-free weighted vorticity estimate

In three dimensions, let \(\omega=\nabla\times W\). Taking curl of the profile equation gives
\[
\partial_s\omega+\mathcal D_\omega\omega
=\nu\Delta\omega-(W\cdot\nabla)\omega+(\omega\cdot\nabla)W,
\qquad
\mathcal D_\omega\omega=\frac12(y\cdot\nabla\omega+2\omega).
\]
The coefficient \(2\) is important: it comes from both the curl of \(y\cdot\nabla W\) and the curl of \(W\).

For \(w_\alpha=|y|^{-\alpha}\), decompose
\[
\mathcal D_\omega
=K_{3,\alpha}+\frac{\alpha+1}{4}I,
\qquad
K_{3,\alpha}=\frac12y\cdot\nabla+\frac{3-\alpha}{4}I.
\]
The same weighted integration by parts makes \(K_{3,\alpha}\) skew-symmetric. Relative periodicity preserves the weighted vorticity norm: under \(R\in O(3)\), vorticity transforms as an axial vector,
\[
\omega(s+S,y)=\det(R)\,R\,\omega(s,R^{-1}y),
\]
and the determinant factor has absolute value one. Thus
\[
\|\partial_s\omega+\mathcal D_\omega\omega\|_{S,\alpha,0}^2
=
\|\partial_s\omega+K_{3,\alpha}\omega\|_{S,\alpha,0}^2
+\left(\frac{\alpha+1}{4}\right)^2
\|\omega\|_{S,\alpha,0}^2.
\]
In particular,
\[
\boxed{
\frac{\alpha+1}{4}\|\omega\|_{S,\alpha,0}
\le
\nu\|\Delta\omega\|_{S,\alpha,0}
+\|(W\cdot\nabla)\omega\|_{S,\alpha,0}
+\|(\omega\cdot\nabla)W\|_{S,\alpha,0}.}
\tag{5}
\]
This estimate is pressure-free because it is obtained by taking curl. At \(\alpha=2\), the coercivity coefficient is \(3/4\). For a smooth profile with \(\omega=O((1+|y|)^{-2})\), the weighted vorticity norm is finite for \(1<\alpha<3\); the displayed right-hand norms require the corresponding higher derivative decay.

This gives an independent audit channel for a candidate certificate: it can bound vorticity transport and stretching directly, without reconstructing the pressure. It remains a necessary estimate, not a profile-existence theorem.

## 7. What this adds and what it does not prove

This single identity unifies the earlier unweighted derivative coercivity and weighted \(1/r\)-tail coercivity:

- \(\alpha=0\), \(d=3\), \(m\ge1\) recovers the unweighted \(\dot H^m\) hierarchy.
- \(1<\alpha<3\), \(d=3\), \(m=0\) applies directly to a velocity profile with a \(1/r\) upper tail, even when \(W\notin L^2(\mathbb R^3)\).
- The endpoint norm argument handles every fixed \(R\in O(d)\), without constructing a co-rotating frame.
- The amplitude parameter \(\beta\) shows exactly why decay-compatible large-scale dilations cannot balance the order-zero similarity drift with viscosity and quadratic transport under uniform rescaled-shape bounds.

This does not exclude arbitrary DSS profiles, high-frequency concentration, or families whose rescaled higher derivatives/nonlinear norms diverge. It does not verify the Alpöge–Buckmaster numerical certificate, construct an exact profile, prove its stability, or establish finite-time blow-up. It is a necessary analytic obstruction for a precisely specified class of large-scale profile families.

**Evidence classification:** exact weighted integration-by-parts identity; exact relative-periodic endpoint cancellation for \(O(d)\); conditional Leray-projected profile inequality; exact scaling obstruction for the stated family.
