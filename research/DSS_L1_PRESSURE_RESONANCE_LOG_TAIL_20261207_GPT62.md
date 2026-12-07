# Degree-one pressure resonance for an inverse-radius DSS tail

Date: 2026-12-07
Status: exact conditional asymptotic identity; angular source coefficient not evaluated for a certified profile.

## 1. The resonance

Let a smooth divergence-free velocity have a homogeneous leading tail
\[
W(r,\omega)=r^{-1}A(\omega)+o(r^{-1}),
\]
with enough differentiated asymptotics to evaluate the leading pressure source. The canonical pressure satisfies
\[
-\Delta q=\partial_i\partial_j(W_iW_j).
\]
Since \(W_iW_j=r^{-2}A_iA_j+o(r^{-2})\), the leading quadratic pressure source is homogeneous of degree \(-4\). Write its degree-one spherical-harmonic component as
\[
\left[\partial_i\partial_j(W_iW_j)\right]_{\ell=1}
=s_1 r^{-4}Y_1(\omega)+o(r^{-4}),
\qquad Y_1(\omega)=a\cdot\omega.
\]

For a scalar spherical harmonic of degree \(\ell\),
\[
\Delta(r^\alpha Y_\ell)
=\bigl(\alpha(\alpha+1)-\ell(\ell+1)\bigr)r^{\alpha-2}Y_\ell.
\]
At \((\ell,\alpha)=(1,-2)\), the coefficient vanishes. The forced \(r^{-4}Y_1\) term is resonant with the harmonic mode \(r^{-2}Y_1\).

Differentiating the power-law identity in \(\alpha\) gives
\[
\Delta(r^{-2}\log r\,Y_1)=-3r^{-4}Y_1.
\]
Consequently the pressure contains the resonant term
\[
q_{\ell=1}
=\frac{s_1}{3}r^{-2}\log r\,Y_1
+c_1r^{-2}Y_1+\text{lower-order terms},
\]
provided the source remainder has sufficient decay for the elliptic asymptotic expansion. Its radial derivative has logarithmic coefficient
\[
\partial_rq_{\ell=1}
=-\frac{2s_1}{3}r^{-3}\log r\,Y_1
+O(r^{-3}).
\]

## 2. Consequence for the averaged radial l=1 equation

For the solenoidal poloidal mode
\[
W_{1p}=f(s,r)Y_1\omega+g(s,r)\nabla_SY_1,
\qquad g=f+\frac r2 f_r,
\]
the exact period-averaged radial equation is
\[
(r\bar f)'=2\nu\left(\bar f''+\frac4r\bar f'\right)
-2(\bar n_1+\bar q_1').
\]
If the nonlinear radial coefficient \(\bar n_1\) has a pure \(r^{-3}\) leading term and \(s_1\ne0\), the pressure contributes a logarithmic term. An expansion for \(\bar f\) that excludes an \(r^{-3}\log r\) correction cannot balance it.

Indeed, if \(\bar f\) contains \(C r^{-3}\log r\), then \((r\bar f)'\) has logarithmic coefficient \(-2C r^{-3}\log r\). The five-dimensional radial operator \(f_{rr}+4f_r/r\) sends \(r^{-3}\log r\) to \(-3r^{-5}\), which is lower order. Matching the \(-2\bar q_1'\) term therefore requires
\[
C=-\frac{2s_1}{3}.
\]
Thus either the candidate has this forced logarithmic correction (or an equivalent coupled asymptotic term), the resonant source coefficient vanishes, or the assumed homogeneous-tail expansion fails.

This is sharper than bounding the pressure contribution merely by \(O(r^{-3})\): the logarithm detects a resonant nonzero coefficient.

## 3. Exact coefficient check

For \(Y_1\), the radial Laplacian coefficient for \(r^\alpha Y_1\) is
\[
\alpha(\alpha+1)-2.
\]
At \(\alpha=-2\) it is zero; its derivative is \(2\alpha+1=-3\). Hence
\[
\Delta\left(\left.\partial_\alpha r^\alpha\right|_{\alpha=-2}Y_1\right)
=-3r^{-4}Y_1.
\]
Solving \(-\Delta q=s_1r^{-4}Y_1\) gives the coefficient \(s_1/3\).

## 4. What remains to be proved

- Compute \(s_1\) from the actual angular tensor \(A_iA_j\); it is not a free parameter once the candidate profile is fixed.
- Establish that the canonical pressure asymptotic expansion is valid for the candidate's remainder class, including the nonlocal contribution from the interior.
- Check whether incompressibility, parity, rotational symmetry, or the candidate certificate forces \(s_1=0\).
- If \(s_1\ne0\), test compatibility of the required \(r^{-3}\log r\) radial correction with the certificate's velocity and derivative bounds.
- For rotating DSS profiles, transform the \(l=1\) coefficient to a co-rotating frame before taking the period average.

The result is a conditional resonance diagnostic, not a profile construction, certificate verification, or blow-up theorem.


## 5. Parity cancellation and relation to NS-67

The resonance above is conditional on \(s_1\ne0\). For the leading inverse-radius term \(U_1\), if the candidate obeys the inversion parity
\[
U_1(-x)=-U_1(x),
\]
then \(U_{1,a}U_{1,b}\) is even, and two derivatives preserve parity. The pressure source is therefore even. Since \(Y_1\) is odd, its \(r^{-4}Y_1\) coefficient must vanish: \(s_1=0\).

More generally, the all-orders selection rule in NS-67_ALL_ORDERS_PARITY_PRESSURE_RESONANCE_20261207.md shows that for a finite homogeneous expansion \(U_j(-x)=(-1)^jU_j(x)\), every quadratic cross-source has parity opposite to its resonant spherical harmonic. All such homogeneous pressure resonances vanish, for arbitrary angular profiles.

Accordingly, this note is complementary to NS-67:
- If the candidate satisfies the NS-67 parity hypotheses, the leading \(l=1\) resonance is excluded algebraically and the nonzero-\(s_1\) branch below is inapplicable.
- If those parity hypotheses fail, compute \(s_1\) explicitly. A nonzero value forces the logarithmic pressure term and the matching \(r^{-3}\log r\) radial correction derived above.
- For infinite expansions, parity cancellation is termwise only after convergence and differentiation justify summation.

This distinction prevents treating a possible resonance as an actual obstruction when the candidate's symmetry already forces its coefficient to zero.
