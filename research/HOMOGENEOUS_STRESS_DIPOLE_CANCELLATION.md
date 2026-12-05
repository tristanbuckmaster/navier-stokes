# Automatic cancellation of the resonant pressure dipole

**Date:** 2026-12-05  
**Status:** rigorous compatibility lemma for homogeneous and untwisted log-periodic leading stresses.  
**Scope:** the degree-one spherical-harmonic obstruction in the pressure Poisson equation for a critical \(r^{-1}\) velocity tail.

## 1. Why the pressure resonance appears

For an incompressible profile,
\[
-\Delta q=\partial_iW_j\,\partial_jW_i
=\partial_i\partial_j(W_iW_j).
\]
If the leading velocity tail is homogeneous,
\[
W(r,\theta)=r^{-1}A(\theta),
\]
then the leading stress \(T_{ij}=W_iW_j\) is homogeneous of degree \(-2\), and its double divergence has the form
\[
f(y)=\partial_i\partial_jT_{ij}
=r^{-4}F(\theta).
\]
A pressure ansatz \(q=r^{-2}P(\theta)\) gives
\[
-\Delta q=-r^{-4}(\Delta_{S^2}+2)P.
\]
The operator \(\Delta_{S^2}+2\) has kernel exactly the degree-one spherical harmonics. For a completely arbitrary angular source \(F\), solvability therefore appears to require
\[
\Pi_1F=0,
\]
where \(\Pi_1\) denotes projection onto
\(\operatorname{span}\{\theta_1,\theta_2,\theta_3\}\).
If this condition fails, an \(r^{-2}\log r\) dipole term is needed.

The key point is that the fluid pressure source is not an arbitrary \(r^{-4}F\): it is the double divergence of a degree-\(-2\) stress. That structure forces the resonant projection to vanish.

## 2. Homogeneous-stress dipole cancellation lemma

**Lemma.** Let \(T_{ij}\in C^2(\mathbb R^3\setminus\{0\})\) be homogeneous of degree \(-2\):
\[
T_{ij}(r\theta)=r^{-2}A_{ij}(\theta).
\]
Then
\[
f=\partial_i\partial_jT_{ij}=r^{-4}F(\theta)
\]
has zero degree-one spherical-harmonic projection:
\[
\boxed{\int_{S^2}\theta_kF(\theta)\,d\theta=0,
\qquad k=1,2,3.}
\]

**Proof.** Define \(G_i=\partial_jT_{ij}\). Homogeneity gives
\(G_i(r\theta)=r^{-3}g_i(\theta)\). The flux
\[
\Phi_i(r)=\int_{\partial B_r}T_{ij}n_j\,dS
=\int_{S^2}A_{ij}(\theta)\theta_j\,d\theta
\]
is independent of \(r\). By the divergence theorem on the annulus
\(\mathcal A_{a,b}=\{a<|y|<b\}\),
\[
\int_{\mathcal A_{a,b}}G_i\,dy
=\Phi_i(b)-\Phi_i(a)=0.
\]
On the other hand, homogeneity gives
\[
\int_{\mathcal A_{a,b}}G_i\,dy
=\log(b/a)\int_{S^2}g_i(\theta)\,d\theta.
\]
Hence \(\int_{S^2}g_i\,d\theta=0\).

Now \(f=\partial_iG_i=r^{-4}F(\theta)\). A second integration by parts gives
\[
\int_{\mathcal A_{a,b}}y_k f\,dy
=\int_{\partial\mathcal A_{a,b}}y_kG\cdot n\,dS
-\int_{\mathcal A_{a,b}}G_k\,dy.
\]
The boundary integral on \(\partial B_r\) is
\[
\int_{S^2}\theta_k\,g(\theta)\cdot\theta\,d\theta,
\]
which is independent of \(r\); its outer and inner contributions cancel. The bulk term vanishes because \(\int_{S^2}g_k=0\). Thus the left-hand side is zero. Directly evaluating it using \(f=r^{-4}F\) gives
\[
0=\log(b/a)\int_{S^2}\theta_kF(\theta)\,d\theta.
\]
This proves the lemma. \(\square\)

The lemma does not require \(T\) to be symmetric or positive. It is a consequence of homogeneity and the double-divergence structure.

## 3. Consequence for a homogeneous incompressible velocity tail

If \(W=r^{-1}A(\theta)\) is divergence-free, then
\[
\partial_iW_j\,\partial_jW_i
=\partial_i\partial_j(W_iW_j).
\]
Taking \(T=W\otimes W\) in the lemma shows that the degree-one pressure compatibility condition is automatic. Thus the \(r^{-2}\log r\) dipole is not forced by a genuinely homogeneous, divergence-free \(r^{-1}\) velocity tail.

This conclusion requires the leading asymptotic to inherit incompressibility. A pointwise estimate \(W=O(r^{-1})\) alone does not justify differentiating the asymptotic expansion or proving that \(A\) is divergence-free. One needs a derivative-level expansion (or an equivalent certified stress expansion) strong enough to identify the leading pressure source as the double divergence of \(r^{-2}A\otimes A\).

## 4. Untwisted log-periodic extension

The same cancellation handles a leading stress that is periodic in logarithmic radius. Suppose
\[
T_{ij}(r,\theta)=r^{-2}\mathcal A_{ij}(\rho,\theta),
\qquad \rho=\log r,
\]
where \(\mathcal A\) is smooth and \(L\)-periodic in \(\rho\). Expand
\[
\mathcal A(\rho,\theta)
=\sum_{n\in\mathbb Z}A_n(\theta)e^{ik_n\rho},
\qquad k_n=\frac{2\pi n}{L}.
\]
Each stress mode is homogeneous of complex degree
\[
\alpha_n=-2+ik_n.
\]
The corresponding pressure mode has the form
\(q_n=r^{\alpha_n}P_n(\theta)\). For a spherical harmonic of degree \(\ell\),
\[
\Delta(r^\alpha Y_\ell)
=r^{\alpha-2}
\big(\alpha(\alpha+1)-\ell(\ell+1)\big)Y_\ell.
\]
For \(\ell=1\), the multiplier is
\[
\alpha_n(\alpha_n+1)-2=-k_n^2-3ik_n.
\]

- For \(n=0\), the multiplier vanishes, but \(T_0=r^{-2}A_0(\theta)\) is homogeneous of degree \(-2\). The lemma proves that its degree-one source projection is zero.
- For \(n\ne0\), the multiplier is nonzero. Its inverse has magnitude
\[
\frac{1}{|k_n|\sqrt{k_n^2+9}}.
\]

Therefore a smooth, untwisted log-periodic leading stress also produces no forced \(r^{-2}\log r\) degree-one pressure term. The nonzero log-frequency modes are nonresonant; the only resonant zero mode is removed by the homogeneous-stress lemma.

For fixed \(L\), the mode multiplier is
\[
D_{n,\ell}=2-\ell(\ell+1)-k_n^2-3ik_n.
\]
For \(n\ne0\), \(|D_{n,\ell}|\geq3|k_n|\geq6\pi/L\). For \(n=0\) and \(\ell\ne1\), \(|D_{0,\ell}|=|2-\ell(\ell+1)|\geq2\). The zero-mode \(\ell=1\) source vanishes by the lemma; fix its free harmonic pressure coefficient to zero. Parseval therefore gives the crude coefficient estimate
\[
\|P\|_{L^2(\mathbb T_L\times S^2)}
\leq C_L\|F\|_{L^2(\mathbb T_L\times S^2)},
\qquad C_L=\max\left\{\frac12,\frac{L}{6\pi}\right\}.
\]
This is an \(L^2\) bound for the angular/log-periodic pressure coefficient, not a pointwise pressure estimate. The inverse multiplier is not uniform as \(L\to\infty\): the lowest nonzero frequency \(2\pi/L\) becomes small. This result removes the exact resonance, not all possible pressure amplification.

## 4.1 Subcritical remainder modes are nonresonant

If a stress remainder has radial degree \(-2-\delta\), with \(\delta>0\), and log-frequency \(k\), its pressure mode has exponent \(\alpha=-2-\delta+ik\). The degree-one multiplier is
\[
\alpha(\alpha+1)-2
=\delta(\delta+3)-k^2-i(3+2\delta)k.
\]
It is nonzero for every real \(k\): at \(k=0\) it equals \(\delta(\delta+3)>0\), and at \(k\ne0\) its imaginary part is nonzero. Thus the exact degree-one resonance is confined to the critical zero-log-frequency mode, which the homogeneous-stress lemma cancels. The inverse constant can deteriorate as \(\delta\downarrow0\), so this is not a uniform endpoint estimate.

## 5. What this resolves—and what it does not

This closes the degree-one compatibility question in the homogeneous/log-periodic pressure-tail calculation, provided the leading stress has the structure stated above.

It does **not** establish:
- that the Alpöge–Buckmaster profile has a homogeneous or log-periodic leading stress;
- the derivative asymptotics needed to pass from \(W=O(r^{-1})\) to such a stress expansion;
- the pressure remainder bound after subtracting the leading stress;
- the validity of cutoff integrations for the full critical tail;
- the corresponding result for a nontrivial orthogonal/Floquet twist in the discrete self-similarity.

For a nontrivial rotational twist, a co-rotating Floquet decomposition is needed; the argument above only treats an untwisted periodic coefficient in \(\rho\). A harmonic \(r^{-2}Y_1\) pressure component may still be present, determined by global normalization or boundary conditions. The lemma rules out the *logarithmic* dipole forced by the leading source.

## 6. Implication for the pressure-tail audit

The pressure-tail analysis should distinguish two cases:

1. For an arbitrary angular source \(r^{-4}F(\theta)\), \(\Pi_1F=0\) is a genuine compatibility condition.
2. For the Navier–Stokes pressure source generated by a homogeneous or untwisted log-periodic leading stress \(T=W\otimes W\), the degree-one condition follows from the double-divergence structure and annular flux conservation.

Accordingly, the independent audit obligation is to justify the leading stress expansion and its incompressible provenance—not to impose a separate degree-one cancellation hypothesis once those conditions have been established.

**Research value:** this removes one apparent obstruction in the pressure asymptotics of the candidate DSS profile. It does not prove the required tail expansion, but it narrows the remaining pressure audit to derivative control, the remainder, and the DSS twist.
