# Global L6 pressure reconstruction closes the full local H-2 time-derivative estimate

**Date:** 2026-12-07  
**Status:** Conditional analytic lemma; pressure reconstruction compatibility remains to be verified against the pinned weak-profile predicate.

Assume on \(I\times\mathbb R^3\)
\[
\partial_sW+\tfrac12W+\tfrac12(y\cdot\nabla)W
+\operatorname{div}(W\otimes W)=\nu\Delta W-\nabla P,\quad
\operatorname{div}W=0,
\]
with
\[
\|W\|_{L^\infty_sL^6_y(\mathbb R^3)}
+\|\nabla W\|_{L^2_sL^2_y(\mathbb R^3)}\le M.
\]
Fix the global pressure by the Leray/Riesz reconstruction
\[
P=R_iR_j(W_iW_j),\qquad -\Delta P=\partial_i\partial_j(W_iW_j).
\]
Since \(W_iW_j\in L^3\) and double Riesz transforms are bounded on \(L^3\),
\[
\|P\|_{L^\infty_sL^3_y}\le C M^2.
\]

For every bounded \(B\Subset\mathbb R^3\), test the full equation against arbitrary \(\phi\in H^2_0(B;\mathbb R^3)\). The terms satisfy:
\[
|\langle W,\phi\rangle|\le C_BM\|\phi\|_{H^2},
\]
\[
(y\cdot\nabla)W=\operatorname{div}(y\otimes W)-3W
\quad\Longrightarrow\quad
|\langle(y\cdot\nabla)W,\phi\rangle|
\le C_BM\|\phi\|_{H^2},
\]
\[
|\langle\operatorname{div}(W\otimes W),\phi\rangle|
\le \|W\otimes W\|_3\|\nabla\phi\|_{3/2}
\le C_BM^2\|\phi\|_{H^2},
\]
\[
|\langle\nabla P,\phi\rangle|
=\left|\int_BP\,\operatorname{div}\phi\right|
\le \|P\|_3\|\operatorname{div}\phi\|_{3/2}
\le C_BM^2\|\phi\|_{H^2},
\]
and
\[
|\langle\Delta W,\phi\rangle|
\le \|\nabla W\|_2\|\nabla\phi\|_2.
\]
Here \(H^2(B)\hookrightarrow W^{1,6}(B)\), and boundedness of \(B\) supplies the lower Lebesgue exponents. The first four bounds are uniform in time; the viscous term is \(L^2\) in time. Hence
\[
\|\partial_sW\|_{L^2(I;H^{-2}(B))}
\le C(B,I,\nu)(M+M^2).
\]

Consequently, a sequence with uniform global \(L^\infty_sL^6_y\) and local \(L^2_sH^1_y\) bounds, together with this canonical pressure reconstruction, has a uniform \(L^2_sH^{-2}_y(B)\) time-derivative bound. Since \(H^1(B)\Subset L^2(B)\hookrightarrow H^{-2}(B)\), Aubin–Lions–Simon gives strong convergence in \(L^2(I;L^2(B))\). A fixed-cylinder \(L^2\) nontriviality witness then passes to the limit.

**Important bridge obligations:** the actual weak-profile predicate must imply (i) the global phase-uniform \(L^6\) bound, (ii) the period-integrated local \(H^1\) bound, and (iii) that its distributional projected equation has the full pressure reconstructed by the global Riesz transform, with no unbounded harmonic remainder. A fixed-cylinder witness must also be certified uniformly. These are not assumed proved here.

**Disposition:** conditional full-velocity compactness lemma derived. No pressure certificate, Lean formalization, nonzero profile, or blow-up theorem is claimed.
