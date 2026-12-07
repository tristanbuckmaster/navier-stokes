# NS-60-S1 — Divergence-free cancellation at the critical momentum-flux endpoint

**Date:** 2026-12-07

**Parent context:** NS-60 / open PR #1359

**Evidence:** R1 analytic identity; R2 exact-rational regression

**Status:** Conditional homogeneous-tail correction; not a DSS profile or blow-up theorem.

## 1. Question and correction

For a divergence-free exterior correction
\[
E(r\omega)=r^{-1-\delta}B(\omega),\qquad r\ge r_0,\quad \delta>0,
\]
consider the volume-minus-drift-sphere term in the conservative similarity momentum identity:
\[
G_R(E)=\int_{r_0<|x|<R}E(x)\,dx
-\frac R2\int_{\partial B_R}E\,dS.
\]

The raw polar calculation, without using divergence-freeness, gives a logarithm at \(\delta=2\) if the vector angular mean
\[
b=\int_{S^2}B(\omega)\,d\omega
\]
is nonzero. But \(b\) is not free in the divergence-free class. The endpoint mean is forced to vanish.

Define also the radial first angular moment
\[
c=\int_{S^2}\omega\,(B(\omega)\cdot\omega)\,d\omega.
\]

The corrected conclusion is:

\[
\boxed{b=(2-\delta)c\quad(\delta\ne2),\qquad b=0\quad(\delta=2).}
\]

Consequently, among \(\delta>0\), the sharp unconditional threshold for convergence of this homogeneous divergence-free remainder is
\[
\boxed{\delta\ge2,}
\]
not strictly \(\delta>2\).

## 2. Exact annular identity

For every constant vector \(a\),
\[
\nabla\cdot\big((a\cdot x)E\big)
=a\cdot E+(a\cdot x)\nabla\cdot E
=a\cdot E.
\]
Integrate over the annulus \(A_{r_0,R}\). On a sphere of radius \(r\), homogeneity gives
\[
\int_{\partial B_r}(a\cdot x)(E\cdot n)\,dS
=r^{2-\delta}\,a\cdot c.
\]
The volume integral is
\[
\int_{A_{r_0,R}}a\cdot E\,dx
=(a\cdot b)\int_{r_0}^R r^{1-\delta}\,dr.
\]

If \(\delta\ne2\), equality of the boundary and volume expressions yields
\[
\frac{R^{2-\delta}-r_0^{2-\delta}}{2-\delta}\,a\cdot b
=(R^{2-\delta}-r_0^{2-\delta})\,a\cdot c.
\]
Since this holds for every \(a\) and every \(R>r_0\),
\[
b=(2-\delta)c.
\]

At \(\delta=2\), the volume integral is logarithmic while the two boundary terms are equal:
\[
\log(R/r_0)\,a\cdot b
=(1-1)\,a\cdot c=0.
\]
Varying \(R\) and \(a\) gives
\[
b=0.
\]
This is the missing endpoint constraint.

## 3. Corrected remainder formula and sharp threshold

For \(\delta\ne2\), direct polar integration gives
\[
G_R(E)=
\frac{\delta}{2(2-\delta)}R^{2-\delta}b
-\frac{r_0^{2-\delta}}{2-\delta}b.
\]
Substitute the divergence-free relation \(b=(2-\delta)c\):
\[
\boxed{
G_R(E)=\frac{\delta}{2}R^{2-\delta}c-r_0^{2-\delta}c.
}
\]

The cases are now exact:

- \(0<\delta<2\): if \(c\ne0\), the first term grows like \(R^{2-\delta}\). Thus slower decay can fail, and the threshold cannot be lowered.
- \(\delta=2\): \(b=0\), so both the annular volume integral and the outer sphere mean vanish. Hence \(G_R(E)=0\) for the homogeneous exterior tail.
- \(\delta>2\): \(R^{2-\delta}\to0\), and \(G_R(E)\to-r_0^{2-\delta}c\).

The critical endpoint is therefore included automatically by incompressibility. The open NS-60 draft's raw statement that the \(\delta=2\) logarithm must be settled by an additional angular cancellation overlooks this forced constraint.

## 4. Explicit divergence-free witness below the threshold

Let \(a\ne0\) be constant and set
\[
A(x)=|x|^{-1-\delta}(a\times x),\qquad E=\nabla\times A.
\]
For \(r=|x|\), \(\omega=x/r\), direct differentiation gives
\[
E(r\omega)=r^{-1-\delta}
\big((1-\delta)a+(1+\delta)(a\cdot\omega)\omega\big).
\]
Write \(Y(\omega)=a\cdot\omega\). Its radial and tangential angular components are
\[
B_r=2Y,\qquad B_T=(1-\delta)\nabla_S Y.
\]
Since \(\Delta_{S^2}Y=-2Y\), the spherical divergence formula gives
\[
(1-\delta)B_r+\operatorname{div}_S B_T
=2(1-\delta)Y-2(1-\delta)Y=0.
\]
Thus the exterior field is divergence-free (also directly because it is a curl).

Using
\[
\int_{S^2}Y\omega\,d\omega=\frac{4\pi}{3}a,
\qquad
\int_{S^2}\nabla_S Y\,d\omega=\frac{8\pi}{3}a,
\]
we obtain
\[
c=\frac{8\pi}{3}a,\qquad
b=\frac{8\pi}{3}(2-\delta)a=(2-\delta)c.
\]
Therefore \(c\ne0\) for every nonzero \(a\). For every \(0<\delta<2\), this gives an explicit divergence-free witness whose momentum remainder diverges. At \(\delta=2\), its vector mean is exactly zero and its homogeneous exterior remainder is exactly zero.

A smooth global energy-class example is obtained by replacing \(A\) near the origin with \(\chi(r)A\), where \(\chi\) is a smooth radial cutoff vanishing near zero and equal to one for \(r\ge2\). Taking a curl preserves divergence-freeness and leaves the exterior tail unchanged.

## 5. Compatibility with the unweighted energy class

For \(\delta>0\),
\[
|E(x)|=O(r^{-1-\delta}),\qquad
|\nabla E(x)|=O(r^{-2-\delta}).
\]
Hence the radial tails satisfy
\[
\int^\infty r^2|E|^6\,dr
=O\left(\int^\infty r^{-4-6\delta}\,dr\right)<\infty,
\]
and
\[
\int^\infty r^2|\nabla E|^2\,dr
=O\left(\int^\infty r^{-2-2\delta}\,dr\right)<\infty.
\]
Thus the \(0<\delta<2\) witnesses lie in \(L^6\) with gradient in \(L^2\), despite their divergent volume-minus-drift-sphere term. Unweighted energy-class membership alone does not supply the missing momentum-trace convergence.

## 6. Exact identity for a nonhomogeneous divergence-free remainder

For a general smooth divergence-free \(E\), define
\[
b_E(r)=\int_{S^2}E(r\omega)\,d\omega,\qquad
c_E(r)=\int_{S^2}\omega\,(E(r\omega)\cdot\omega)\,d\omega.
\]
The same divergence theorem gives
\[
\int_{A_{r_0,R}}E\,dx
=R^3c_E(R)-r_0^3c_E(r_0).
\]
Differentiating this identity in \(R\) yields
\[
b_E(R)=3c_E(R)+R c_E'(R).
\]
Consequently,
\[
\boxed{
G_R(E)=-\frac12R^3\big(c_E(R)+R c_E'(R)\big)
-r_0^3c_E(r_0).
}
\]
This identifies the exact radial degree-one moment controlling the general nonhomogeneous endpoint. For \(E=r^{-3}B\), \(c_E(r)=r^{-3}c\), and the right side is identically zero.

For a nonhomogeneous tail, merely assuming \(E=O(r^{-3})\) is not enough to conclude convergence: the radial moment and its derivative must be controlled. A sufficient case is \(E=r^{-3}B+F\), where \(B\) is divergence-free homogeneous and \(F=O(r^{-3-\varepsilon})\) with the corresponding derivative control. The leading term contributes zero to the exterior remainder and the remainder has exponent \(2+\varepsilon>2\).

For a smooth global divergence-free field, the full-ball quantity is
\[
H_R(E)=\int_{B_R}E\,dx-\frac R2\int_{\partial B_R}E\,dS
=-\frac12R^3\big(c_E(R)+R c_E'(R)\big).
\]
The smooth core contributes \(r_0^3c_E(r_0)\), so \(H_R=G_R+r_0^3c_E(r_0)\). For an exact degree-minus-three exterior tail, \(G_R=0\) but \(H_R=c\), which can be nonzero. Thus the endpoint result proves convergence of the exterior tail remainder, not vanishing of the full-ball defect. This is consistent with the existing l=1 full-ball selector and source-tail ledger.

## 7. Proof boundary

**Established:** the exact divergence-free annular moment identity, the forced \(\delta=2\) angular-mean cancellation, the corrected homogeneous remainder formula, and a sharp divergence-free witness for every \(0<\delta<2\).

**Not established:** that an actual Alpöge–Buckmaster or other DSS profile has a homogeneous \(\delta=2\) correction, that its nonhomogeneous radial moment satisfies the convergence criterion, that a global profile exists, or that smooth finite-energy data blow up.

The result is a correction and sharpening of the exterior-tail lemma, not a blow-up theorem.
