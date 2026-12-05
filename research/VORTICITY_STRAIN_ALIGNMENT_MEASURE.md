# Vorticity-weighted strain alignment and stretching-measure bound

**Date:** 2026-12-05

**Status:** exact necessary conditions for the strong smooth periodic profile; not a profile-existence or blow-up theorem.

## 1. Definitions

Let \(W,q\) be a nonzero strong profile, periodic up to an orthogonal isometry over period \(P\), and use the viscosity-one normalization. Set
\[
\omega=\nabla\times W,\qquad
S=\frac12(\nabla W+\nabla W^\mathsf T),\qquad r=|y|.
\]
Define
\[
A^2=\int_0^P\int_{\mathbb R^3}|\omega|^2,\qquad
B^2=\int_0^P\int_{\mathbb R^3}|\nabla\omega|^2,
\]
\[
I=\int_0^P\int_{\mathbb R^3}(1+r)^{-2}|\omega|^2,\qquad
\Lambda=\operatorname*{ess\,sup}_{s,y}(1+r)^2|S(s,y)|_{\mathrm F}.
\]
The periodic profile enstrophy identity gives
\[
\mathcal T:=\int_0^P\int_{\mathbb R^3}\omega^\mathsf TS\omega
=\frac14A^2+B^2>0.
\]
The Hardy-enhanced estimate gives \(I<\min(A^2,4B^2)\), hence
\[
m:=\frac{\mathcal T}{I}>\frac12,\qquad \Lambda\ge m>\frac12.
\]

Since \(I>0\), define a probability measure on space-time by
\[
d\mu(s,y)=\frac{(1+r)^{-2}|\omega(s,y)|^2}{I}\,ds\,dy.
\]
On the set where \(\omega\ne0\), define the normalized directional stretching
\[
g(s,y)=(1+r)^2
\frac{\omega^\mathsf TS\omega}{|\omega|^2};
\]
set \(g=0\) where \(\omega=0\). Then
\[
-\Lambda\le g\le\Lambda,\qquad
\mathbb E_\mu[g]=\frac{\mathcal T}{I}=m.
\]
## 2. A lower bound on the vorticity-weighted measure of strong stretching

For any threshold \(\tau<m\), the set \(E_\tau=\{g>\tau\}\) satisfies
\[
\boxed{\mu(E_\tau)\ge\frac{m-\tau}{\Lambda-\tau}.}
\]
Indeed,
\[
\Lambda-m=\mathbb E_\mu[\Lambda-g]
\ge(\Lambda-\tau)\mu\{g\le\tau\}.
\]
Rearranging gives the claimed bound.

In particular,
\[
\boxed{\mu\{g>0\}\ge\frac{m}{\Lambda}>\frac{1}{2\Lambda}.}
\]
At threshold \(\tau=1/4\),
\[
\boxed{\mu\{g>1/4\}\ge
\frac{m-\frac14}{\Lambda-\frac14}
>\frac{1}{4(\Lambda-\frac14)}.}
\]
The event \(g>\tau\) means
\[
\frac{\omega^\mathsf TS\omega}{|\omega|^2}>
\frac{\tau}{(1+|y|)^2}.
\]
Thus a nonzero profile must place a quantitatively positive fraction of its **vorticity-weighted space-time mass** in regions where the vorticity experiences positive, sufficiently strong strain stretching. This is not a lower bound on ordinary Lebesgue volume.

### Certified interval version

Suppose interval arithmetic supplies \(m\ge m_-\), \(\Lambda\le\Lambda_+\), and \(\tau<m_-\). Then
\[
\mu\{g>\tau\}\ge
\frac{m_- -\tau}{\Lambda_+-\tau}.
\]
If \(\Lambda_+\le1/2\), the nonzero strong profile is ruled out by the strict Hardy-enhanced threshold. Passing the measure test is necessary, not sufficient.
## 3. Splitting the deficit into strain saturation and alignment

Let \(\lambda_1\ge\lambda_2\ge\lambda_3\) be the eigenvalues of the symmetric strain tensor \(S\), and let \(\widehat\omega=\omega/|\omega|\) where \(\omega\ne0\). Write
\[
\sigma_\omega=\widehat\omega^\mathsf TS\widehat\omega.
\]
Because \(S\) is symmetric,
\[
\sigma_\omega\le\lambda_1\le |S|_{\mathrm F}
\le\frac{\Lambda}{(1+r)^2}.
\]
Consequently the pointwise deficit decomposes into three nonnegative pieces:
\[
\begin{aligned}
\Lambda-g={}&
\left[\Lambda-(1+r)^2|S|_{\mathrm F}\right]\\
&+(1+r)^2\left[|S|_{\mathrm F}-\lambda_1\right]\\
&+(1+r)^2\left[\lambda_1-\sigma_\omega\right].
\end{aligned}
\]
Their \(\mu\)-average is exactly
\[
\mathbb E_\mu[\Lambda-g]=\Lambda-m.
\]
Interpretation:
1. **Weighted strain saturation:** the first term measures the gap between the global weighted strain bound and the local strain magnitude.
2. **Strain-shape deficit:** the second measures the gap between Frobenius magnitude and the largest extensional eigenvalue.
3. **Vorticity alignment deficit:** the third measures failure of vorticity to align with the most extensional eigenvector.

If \(e_i\) is an orthonormal eigenbasis and
\(\widehat\omega=\sum_i c_i e_i\), then
\[
\lambda_1-\sigma_\omega
=(\lambda_1-\lambda_2)c_2^2
+(\lambda_1-\lambda_3)c_3^2.
\]
Thus a small third deficit forces vorticity toward the leading stretching eigendirection wherever the eigenvalue gaps are nontrivial.

For any \(\delta>0\), each nonnegative deficit component \(d_j\) obeys
\[
\mu\{d_j\ge\delta\}\le\frac{\Lambda-m}{\delta}.
\]
Therefore, if \(\Lambda-m\) is small, all three saturation/alignment defects are small on most of the vorticity-weighted measure. This gives a quantitative way to distinguish a high-strain profile from one whose vorticity is actually aligned with the extensional strain.
## 4. Certificate and numerical-search observables

For a validated candidate profile, compute outward-rounded enclosures of:
- \(A^2,B^2,I,\mathcal T\), and \(m=\mathcal T/I\);
- \(\Lambda\), with a global analytic tail bound rather than a grid-only maximum;
- the distribution of \(g=(1+r)^2\sigma_\omega\) under \(\mu\);
- \(\mu\{g>0\}\) and \(\mu\{g>1/4\}\);
- the three nonnegative deficit integrals in Section 3;
- the strain eigenvalue gaps \(\lambda_1-\lambda_2\), \(\lambda_1-\lambda_3\), and vorticity alignment coordinates.

Rejection checks:
1. Verify the enstrophy identity \(\mathcal T=A^2/4+B^2\) within the certified residual interval.
2. Verify \(m>1/2\) and \(\Lambda\ge m\).
3. Verify the measured weighted stretching fractions meet the lower bounds in Section 2.
4. Verify all three deficit integrals are nonnegative and sum to \(\Lambda-m\), within interval error.

These diagnostics can test whether a proposed profile has the required stretching geometry. They do not establish existence of a profile or verify the Alpöge–Buckmaster numerical certificate.

## 5. Scope

The argument applies to the strong smooth profile with the stated decay and the global periodic enstrophy identity. It does not apply directly to a weak profile before its regularity/decay upgrade. It is a necessary geometric condition, not a construction or proof of finite-time blow-up.
