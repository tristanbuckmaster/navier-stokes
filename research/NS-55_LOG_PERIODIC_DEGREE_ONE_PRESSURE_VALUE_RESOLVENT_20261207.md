# NS-55 — derivative-free value resolvent for the log-periodic degree-one pressure dipole

**Date:** 2026-12-07

**Classification:** R2 conditional analytic identity and quantitative stability estimate. This is not a profile-existence theorem or a Navier–Stokes blow-up proof.

## 1. Objective and connection to the existing tail theory

The log-periodic far-field theorem in \`DSS_LOG_PERIODIC_FAR_FIELD_PROFILE_20261205.md\` gives, for an identity-isometry smooth DSS profile,

\[
W(s,r\omega)=r^{-1}\Phi_\infty(\log r-s/2,\omega)+O(r^{-7/5}),
\]

uniformly over a similarity period and the sphere. The limiting field is Lipschitz, has period \(L=P/2\) in log radius, and satisfies the limiting divergence constraint in distributions. Thus the scaled remainder is only known to obey

\[
rW(s,r\omega)-\Phi_\infty(\log r-s/2,\omega)=O(r^{-2/5}).
\]

Convergence of derivatives of this remainder is a separate issue.

The existing log-periodic pressure-flux identity expresses the resonant degree-one source as the derivative of a renormalized stress moment. The scalar pressure resolvent then inverts that derivative. The improvement here is to integrate the resolvent by parts in log radius, obtaining a pressure formula that depends only on the values of the scaled velocity tail, not on a derivative of the tail. This lets the pressure response inherit the available \(O(r^{-2/5})\) value convergence without assuming derivative convergence.

## 2. Exact degree-one stress-moment identity

Fix similarity time \(s\), put \(\xi=\log r-s/2\), and write

\[
W(r,\omega)=r^{-1}\Phi(\xi,\omega),\qquad
\Phi=\rho\,\omega+b,\qquad b\cdot\omega=0.
\]

Assume \(\Phi\) is sufficiently regular for the identities below and that \(W\) is divergence-free. The exact log-radius divergence constraint is

\[
\partial_\xi\rho+\rho+\operatorname{div}_{S^2}b=0.
\]

Let \(N_i=\partial_j(W_iW_j)=(W\cdot\nabla)W_i\), and write \(N=r^{-3}\mathcal N\). The radial component is

\[
\mathcal N_r
=\partial_\xi(\rho^2)+\operatorname{div}_{S^2}(\rho b)-|b|^2.
\]

Define the vector-valued renormalized moment

\[
H(\xi)=\int_{S^2}\left[\omega\,\mathcal N_r-\Phi\,\rho\right]\,d\omega.
\]

Using \(\int_{S^2}\omega\,\operatorname{div}_{S^2}(\rho b)\,d\omega
=-\int_{S^2}\rho b\,d\omega\), this becomes

\[
\boxed{
H(\xi)=\int_{S^2}
\left[
\omega\big(\partial_\xi(\rho^2)-\rho^2-|b|^2\big)
-2\rho b
\right]\,d\omega .
}
\tag{1}
\]

The degree-one projection of the double stress divergence is

\[
\Pi_1\!\left(\partial_i\partial_j(W_iW_j)\right)
=r^{-4}\frac{3}{4\pi}H'(\xi)\cdot\omega.
\tag{2}
\]

This is the same renormalized stress-flux identity as in
\`RESONANT_R3_LOG_PERIODIC_PRESSURE_FLUX_IDENTITY.md\`, now written in radial/tangential variables suited to the value-only resolvent.

## 3. Resonant pressure equation and bounded half-line inverse

Write the degree-one pressure component as

\[
q_{(1)}(r,\omega)=r^{-2}Q(\xi)\cdot\omega.
\]

The \(l=1\) Laplacian identity is

\[
\Delta q_{(1)}
=r^{-4}(Q''-3Q')\cdot\omega.
\]

For canonical pressure, \(\Delta q=-\partial_i\partial_j(W_iW_j)\). With

\[
M(\xi)=\frac{3}{4\pi}H(\xi),
\]

equations (2) and the pressure Poisson equation give

\[
\boxed{Q''-3Q'=-M'.}
\tag{3}
\]

A bounded particular solution on a right-hand log-radius tail is

\[
\boxed{
Q_{\rm part}(\xi)=\int_0^\infty e^{-3u}M(\xi+u)\,du.
}
\tag{4}
\]

Indeed, differentiating in the distributional sense gives
\(Q_{\rm part}'-3Q_{\rm part}=-M\), and hence (3). The integral operator has \(L^\infty\) norm at most \(1/3\) on bounded \(M\).

Any other bounded solution of (3) differs from (4) by a constant vector. The other homogeneous solution grows like \(e^{3\xi}\) and is excluded by the canonical \(q=O(r^{-2})\) pressure bound. The remaining constant vector is the harmonic \(r^{-2}c\cdot\omega\) dipole. The separate NS-50 finite-energy matching theorem shows that, for a global physical field with \(T=u\otimes u\in L^1\) and its C2 solenoidal-tail hypotheses, the complete canonical pressure dipole moment vanishes; a nonzero profile-core moment must be canceled by the outer gluing region. This local formula isolates the tail response but does not construct that outer matching for the candidate.

## 4. Derivative-free formula

Substitute (1) into (4). For each fixed \(\omega\),

\[
\int_0^\infty e^{-3u}
\partial_\xi\!\left(\rho(\xi+u,\omega)^2\right)\,du
=-\rho(\xi,\omega)^2
+3\int_0^\infty e^{-3u}\rho(\xi+u,\omega)^2\,du.
\]

Therefore the bounded particular pressure coefficient has the exact value-only representation

\[
\boxed{
\begin{aligned}
Q_{\rm part}(\xi)=\frac{3}{4\pi}\int_{S^2}\Bigg[
&-\omega\,\rho(\xi,\omega)^2\\
&+\int_0^\infty e^{-3u}
\Big(
2\omega\,\rho(\xi+u,\omega)^2
-\omega\,|b(\xi+u,\omega)|^2\\
&\hspace{42mm}-2\rho(\xi+u,\omega)b(\xi+u,\omega)
\Big)\,du
\Bigg]\,d\omega .
\end{aligned}
}
\tag{5}
\]

No derivative of \(\rho\), \(b\), or the asymptotic remainder occurs in (5). The formula remains meaningful for bounded measurable tails; the source identity is then interpreted distributionally, for example by smooth approximation.

This is the key new bridge: the resonant pressure response can be reconstructed from the scaled velocity values alone.

## 5. Uniform bounds and stability under value convergence

Let

\[
A=\|\rho\|_{L^\infty_{\xi,\omega}},\qquad
B=\|b\|_{L^\infty_{\xi,\omega}}.
\]

Taking norms in (5), using \(\int_0^\infty e^{-3u}\,du=1/3\), gives

\[
\boxed{
\|Q_{\rm part}\|_{L^\infty_\xi}
\le 5A^2+B^2+2AB.
}
\tag{6}
\]

In particular, if \(A,B\le R\), then
\(\|Q_{\rm part}\|_\infty\le8R^2\). After removing its mean (or any other constant harmonic dipole), the oscillatory part obeys the coarse bound \(16R^2\).

More importantly, let \(\Phi=\rho\omega+b\) and
\(\widetilde\Phi=\widetilde\rho\omega+\widetilde b\) both have radial and tangential components bounded by \(R\), and suppose

\[
\|\rho-\widetilde\rho\|_\infty\le\delta,\qquad
\|b-\widetilde b\|_\infty\le\delta
\]

on the entire future half-line \([\xi,\infty)\). Applying the elementary quadratic difference bounds to (5) yields

\[
\boxed{
\|Q_{\rm part}[\Phi](\xi)
-Q_{\rm part}[\widetilde\Phi](\xi)\|
\le16R\delta.
}
\tag{7}
\]

If the value error decays as
\(\delta(\xi+u)\le C e^{-\alpha(\xi+u)}\), the future integral can be estimated with the sharper factor \(1/(3+\alpha)\); in particular, (7) still gives an \(O(e^{-\alpha\xi})\) pressure-coefficient error.

### Application to the smooth DSS far-field limit

For the \(O(r^{-7/5})\) velocity remainder above, the scaled tail error is \(O(r^{-2/5})=O(e^{-2\xi/5})\). Equations (5)–(7) therefore imply that the bounded particular \(l=1\) pressure coefficient converges to the periodic value-only response of \(\Phi_\infty\) at rate

\[
Q_{\rm part}(s,\log r)
=Q_{\infty,\rm part}(\log r-s/2)+O(r^{-2/5}).
\]

Consequently, the corresponding pressure contribution has remainder

\[
q_{(1),\rm part}(s,r,\omega)
-r^{-2}Q_{\infty,\rm part}(\log r-s/2)\cdot\omega
=O(r^{-12/5}).
\]

No convergence of derivatives of the velocity-tail remainder is used. The canonical harmonic dipole constant remains separate.

## 6. Periodic resolvent corollary

If \(\Phi_\infty\), and hence \(M_\infty\), has log-radius period \(L=P/2\), then (4) is \(L\)-periodic. For nonzero Fourier frequency \(\lambda_n=2\pi n/L\),

\[
(Q_{\infty,\rm part})_n
=\frac{(M_\infty)_n}{3-i\lambda_n}.
\]

Thus the zero-mean oscillatory pressure coefficient satisfies

\[
\|Q_{\infty,\rm part}^{\,\circ}\|_{L^2(0,L)}
\le
\frac{1}{\sqrt{9+(2\pi/L)^2}}
\|M_\infty^\circ\|_{L^2(0,L)},
\]

and

\[
\|(Q_{\infty,\rm part}^{\,\circ})'\|_{L^2(0,L)}
\le \|M_\infty^\circ\|_{L^2(0,L)}.
\]

This is the \(l=1\), \(a=3\) instance of the periodic primitive-controlled pressure resolvent. Here the source primitive is not an abstract input: it is the explicit renormalized quadratic stress moment (1).

For a twisted DSS tail, the moment and pressure vectors transform by the same orthogonal action. The scalar future kernel commutes with that action, so the value-only formula and bounds persist in the co-rotating frame. The harmonic constant must satisfy the corresponding fixed-space condition.

## 7. Exact-rational verification

\`check_ns55_log_periodic_degree_one_pressure_value_resolvent.py\`:

- constructs several smooth axisymmetric divergence-free log-periodic test tails with both radial and tangential components;
- checks the degree-one source identity against the derivative of the renormalized moment using exact rational polynomial integration;
- checks that the derivative-free future-resolvent formula equals the integral of the moment;
- verifies the pressure ODE exactly for the polynomial test family;
- checks the Fourier multiplier identity and its \(1/3\) bound for integer frequencies.

The checker is an algebraic regression for the stated identities. It is not a numerical Navier–Stokes simulation, does not evaluate a candidate profile, and does not validate the external interval certificate.

## 8. Proof boundary and next obligations

This result closes a local analytic bridge between the log-periodic velocity tail and its resonant degree-one pressure response. Together with NS-50, it identifies the global matching constraint under the finite-energy/C2 hypotheses. It does **not**:

1. construct the outer gluing region that cancels a nonzero candidate profile-core dipole moment;
2. verify the profile's existence or the manuscript's numerical certificate;
3. establish the smooth-profile hypotheses from the weak certificate profile;
4. determine the actual profile's angular/log-radius coefficients;
5. close the momentum-trace or higher-multipole pressure conditions;
6. construct a smooth-data unforced blow-up solution.

The next useful step is to use the value-only dipole formula to quantify the candidate's outer matching budget, then extend the derivative-free stress-moment resolvent to the quadrupole and higher angular modes. NS-51's compact-stress result identifies the quadrupole as the first possible far-field multipole after the finite-energy dipole cancellation, but its noncompact-tail extension remains open.
