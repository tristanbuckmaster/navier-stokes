# NS-77 — Exact Lorentz-space classification of a nonzero degree-minus-one profile

**Status:** proved radial distribution and annular norm identities; exact-rational scaling regression.
**Scope:** fields \(U(x)=|x|^{-1}V(x/|x|)\) on \(\mathbb R^3\setminus\{0\}\), with nonzero smooth angular profile.
**Evidence:** R1 analytic identities; R2 exact-rational radial/scaling regression.

## 1. Angular moments

For \(p>0\), set \(M_p=\int_{S^2}|V(\omega)|^p\,d\omega\). Smooth nonzero \(V\) gives \(0<M_p<\infty\). In polar coordinates,
\[
\int_{R_0<|x|<R_1}|U(x)|^p\,dx
=M_p\int_{R_0}^{R_1}r^{2-p}\,dr.
\]
Thus for \(p\ne3\) this equals
\[
\frac{M_p}{3-p}(R_1^{3-p}-R_0^{3-p}),
\]
and for \(p=3\) it equals \(M_3\log(R_1/R_0)\).

Consequences:
- Near the origin, \(U\in L^p_{\rm loc}\) exactly for \(p<3\).
- At spatial infinity, \(U\in L^p(\{|x|>1\})\) exactly for \(p>3\).
- No nonzero degree-minus-one field with smooth nonzero angular profile lies in global \(L^p(\mathbb R^3)\) for any \(p>0\).
- In particular, the Landau profile is not global \(L^2\) (its exterior kinetic energy grows linearly with radius) and not strong \(L^3\) (its critical norm diverges logarithmically).

## 2. Exact weak-L3 distribution function

For every \(\lambda>0\), Tonelli's theorem and radial integration give
\[
\begin{aligned}
|\{|U|>\lambda\}|
&=\int_{S^2}\int_0^{|V(\omega)|/\lambda}r^2\,dr\,d\omega\\
&=\frac{M_3}{3\lambda^3}.
\end{aligned}
\]
Therefore the weak-Lorentz quasi-norm (using \(\|U\|_{3,\infty}:=\sup_{\lambda>0}\lambda|\{|U|>\lambda\}|^{1/3}\)) is exactly
\[
\boxed{\|U\|_{L^{3,\infty}}^3=M_3/3.}
\]
This is the precise endpoint classification: the homogeneous field lies in weak \(L^3\), while failing strong \(L^3\) by logarithmic divergence.

## 3. Implication for the unforced blow-up programme

The Landau field is scale-critical in weak \(L^3\), not in the energy class. Its \(r^{-1}\) tail makes \(\int_{|x|<R}|U|^2\,dx\) grow like \(R\), and its origin singularity makes strong \(L^3\) fail locally. Thus it cannot itself be the smooth finite-energy solution or profile required by the unforced blow-up target. This also explains why weak-L3 control alone cannot be substituted for the Escauriaza–Seregin–Šverák strong-L3 endpoint criterion.

A future core/outer matching argument must alter the spatial behavior at both ends and prove that the matching errors are compatible with the exact unforced evolution. A mere cutoff of a stationary Landau field is not an exact solution and introduces residual terms.

**Not proved:** no smooth core, no outer matching, no DSS profile, no unforced finite-time singularity, and no claim about the Alpöge–Buckmaster certificate.

## 4. Validation

`research/test_ns77_landau_weak_l3_classification.py` checks the radial antiderivative, logarithmic critical case, weak-L3 distribution identity for constant and finite simple angular profiles, and the endpoint integrability thresholds using exact rational arithmetic. The continuous angular formula above is proved analytically by polar coordinates and Tonelli; finite samples are regression tests, not a numerical approximation to a particular Landau angular integral.
