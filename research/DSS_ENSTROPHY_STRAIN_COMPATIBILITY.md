# DSS enstrophy identity gives a necessary weighted-strain lower bound

**Date:** 2026-12-05  
**Status:** conditional identity and consistency inequality for a smooth unforced DSS profile.  
**Parent:** weighted-strain second-moment estimate and one-period derivative-tail bound.

## 1. Profile equation and notation

Let \(W(s,y)\) be a smooth divergence-free solution of
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
\tag{1}
\]
Define
\[
\Omega=\nabla\times W,\qquad
S=\frac{\nabla W+\nabla W^\mathsf T}{2},
\]
\[
B_s=\|\Omega(s)\|_2^2,\qquad
D_s=\|\nabla\Omega(s)\|_2^2.
\]
Assume the spatial decay in the smooth-profile predicate is strong enough to justify the integrations by parts and to make the boundary terms vanish. Assume relative DSS:
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in O(3).
\]
Then \(B_{s+P}=B_s\).

## 2. Vorticity equation and the drift coefficient

Taking curl of (1), using \(\nabla\cdot W=0\), gives
\[
\partial_s\Omega-\nu\Delta\Omega
+(W\cdot\nabla)\Omega-(\Omega\cdot\nabla)W
+\frac12(y\cdot\nabla)\Omega+\Omega=0.
\tag{2}
\]
The final \(+\Omega\) is important: half comes from
\[
\nabla\times((y\cdot\nabla)W)=(y\cdot\nabla)\Omega+\Omega,
\]
and half comes from \(\frac12\nabla\times W\).

Take the \(L^2\) inner product with \(\Omega\). The transport term vanishes by incompressibility. The antisymmetric part of \(\nabla W\) drops out of the stretching contraction, leaving \(\Omega\cdot S\Omega\). Also,
\[
\int_{\mathbb R^3}(y\cdot\nabla\Omega)\cdot\Omega\,dy
=-\frac32\|\Omega\|_2^2.
\]
Consequently,
\[
\boxed{
\frac12 B_s'+\nu D_s+\frac14B_s
=\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy.
}
\tag{3}
\]

## 3. One-period enstrophy balance

Integrating (3) over a DSS period and using \(B_{s_0+P}=B_{s_0}\) yields
\[
\boxed{
\nu D_{\rm per}+\frac14B_{\rm per}
=\int_{s_0}^{s_0+P}\int_{\mathbb R^3}
\Omega\cdot S\Omega\,dy\,ds,
}
\tag{4}
\]
where
\[
B_{\rm per}:=\int_{s_0}^{s_0+P}B_s\,ds,\qquad
D_{\rm per}:=\int_{s_0}^{s_0+P}D_s\,ds.
\]
For a nontrivial profile, the positive gradient floor gives \(B_{\rm per}>0\).

## 4. Necessary lower bound on the weighted strain second moment

Let \(\lambda_{\max}(S)\) denote the largest eigenvalue of the symmetric strain matrix and set
\[
M_2:=\int_{s_0}^{s_0+P}\int_{\mathbb R^3}
|\Omega|^2\lambda_{\max}(S)^2\,dy\,ds.
\]
The Rayleigh quotient gives
\[
\Omega\cdot S\Omega\le\lambda_{\max}(S)|\Omega|^2.
\]
By Cauchy–Schwarz in space-time,
\[
\begin{aligned}
\nu D_{\rm per}+\frac14B_{\rm per}
&\le\int_{s_0}^{s_0+P}\int
\lambda_{\max}(S)|\Omega|^2\,dy\,ds\\
&\le M_2^{1/2}B_{\rm per}^{1/2}.
\end{aligned}
\]
Therefore every such nontrivial profile must satisfy
\[
\boxed{
M_2\ge
\frac{\left(\nu D_{\rm per}+\frac14B_{\rm per}\right)^2}
{B_{\rm per}}.
}
\tag{5}
\]
This is a necessary lower bound, not a construction.

## 5. Compatibility with the Gagliardo–Nirenberg upper bound

The weighted-strain estimate, using interpolation and the sharp three-dimensional Sobolev constant \(C_S=2^{2/3}/(\sqrt3\pi^{2/3})\), gives
\[
M_2\le C_S^3\int_{s_0}^{s_0+P}
B_s^{1/2}D_s^{3/2}\,ds,\qquad
C_S^3=\frac{4}{3\sqrt3\,\pi^2}.
\tag{6}
\]
If the smooth-profile derivative tails imply uniform bounds \(B_s\le B_*\) and \(D_s\le D_*\), then
\[
M_2\le \frac{4P}{3\sqrt3\,\pi^2} B_*^{1/2}D_*^{3/2}.
\tag{7}
\]
Combining (5) and (7) produces the explicit certificate-audit constraint
\[
\boxed{
\frac{\left(\nu D_{\rm per}+\frac14B_{\rm per}\right)^2}
{B_{\rm per}}
\le K,\qquad
K:=\frac{4P}{3\sqrt3\,\pi^2} B_*^{1/2}D_*^{3/2}.
}
\tag{8}
\]
Expanding the left side gives three nonnegative terms:
\[
\nu^2\frac{D_{\rm per}^2}{B_{\rm per}}
+\frac{\nu}{2}D_{\rm per}
+\frac1{16}B_{\rm per}\le K.
\tag{9}
\]
In particular,
\[
B_{\rm per}\le16K,\qquad
D_{\rm per}\le\frac{2K}{\nu},\qquad
\frac{D_{\rm per}^2}{B_{\rm per}}\le\frac{K}{\nu^2}.
\tag{10}
\]
If the positive profile-gradient floor is \(B_s\ge c_W^2\), then \(B_{\rm per}\ge Pc_W^2\), so
\[
c_W^2\le16C_S^3 B_*^{1/2}D_*^{3/2}.
\tag{11}
\]
Using the explicit derivative-tail constants \(B_*=(4\pi/3)C_1^2\) and \(D_*=(2\pi/15)C_2^2\), this becomes
\[
\boxed{
c_W^2\le\frac{256}{135}\sqrt{\frac{2}{15}}\,C_1C_2^3.
}
\tag{12}
\]
These are necessary consistency bounds, not a contradiction by themselves.
\]
Once the interval certificate or a validated profile enclosure supplies enclosures for \(B_{\rm per}\), \(D_{\rm per}\), \(B_*\), and \(D_*\), (8) becomes an independently checkable necessary condition. If the certified lower bound on the left exceeds the certified upper bound on the right, the proposed profile data or one of the stated hypotheses is inconsistent.

## 6. Scope and cautions

- The coefficient \(1/4\) depends on the exact similarity drift and scaling terms in (1); it must not be copied to a differently normalized profile equation without re-derivation.
- The identity is over one DSS period. It does not assert that the corresponding integral over infinitely many repeated periods is finite.
- The estimate assumes sufficient smoothness and decay to justify curl, integration by parts, and the period balance.
- It does not verify the missing numerical certificate, prove the weak-to-smooth upgrade, construct the profile, or establish stability.
- The inequality is a necessary consistency check. It is not by itself a contradiction or a blow-up proof.

**Conclusion:** the similarity enstrophy balance forces a quantitative amount of weighted vortex stretching over every DSS period. The GN upper bound and derivative-tail bounds give an independent ceiling. Their comparison is a concrete audit test for any proposed numerical DSS profile.
