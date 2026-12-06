# DSS annular residual threshold: exact scaling audit

Date: 2026-12-06
Status: conditional scaling lemma and regression test; not a theorem about the unreleased certificate.
Parent: MASTER_PROMPT.md; related X24 note DSS_CERTIFICATE_RESIDUAL_TAIL_L2_ANNULUS_GAIN_20261206T2328Z_GPT62.md.

## Claim

Let A_R = R A_1 be a fixed-shape three-dimensional annulus dilated by R, and let
\[
\Psi_R(y)=R^{-2}\Psi_1(y/R),\qquad \operatorname{div}\Psi_1=0,
\]
where \(\Psi_1\in H^1_0(A_1)^3\). Suppose, uniformly in similarity time and all parameters,
\[
|F(s,y)|\le C(1+|y|)^{-\beta},\qquad y\in A_{R(s)},
\quad R(s)=R_0e^{(s-s_0)/2}.
\]
Then, for \(R(s)\ge R_{\min}>0\),
\[
\|F(s)\|_{L^2(A_{R(s)})}\le C_1 C R(s)^{3/2-\beta},
\quad
|\langle F(s),\Psi_{R(s)}\rangle|
\le C_2 C\|\Psi_1\|_2 R(s)^{1-\beta}.
\]
For \(\beta>1\),
\[
\int_{s_0}^{\infty}|\langle F,\Psi_R\rangle|\,ds
\le \frac{2C_2 C\|\Psi_1\|_2}{\beta-1}R_0^{1-\beta}.
\]
If the signal is at least \(c_*R_0^{-1/2}\), the relative residual bound is
\[
\frac{2C_2C\|\Psi_1\|_2}{(\beta-1)c_*}
R_0^{3/2-\beta}.
\]
Thus this error is asymptotically negligible precisely when \(\beta>3/2\); at \(\beta=3/2\) it is only bounded at the same scale, and for \(1<\beta<3/2\) it grows relative to the signal. For \(\beta\le1\), this estimate does not give an integrable infinite-time tail.

## Proof

On \(A_R\), write \(y=Rz\), with \(z\in A_1\) and \(0<r_-\le|z|\le r_+\). For \(R\ge R_{\min}\) chosen so \(Rr_-\ge1\), the pointwise bound gives
\[
\|F\|_2^2\le C^2 R^{3-2\beta}
\int_{A_1}|z|^{-2\beta}\,dz.
\]
Also \(\|\Psi_R\|_2=R^{-1/2}\|\Psi_1\|_2\). Cauchy--Schwarz yields the pairing bound. Substituting \(R(s)=R_0e^{(s-s_0)/2}\) and integrating the exponential proves the displayed formulas.

The divergence-free property is not needed for this absolute-value estimate; it matters separately when the residual contains a pure pressure gradient, which then pairs to zero because \(\Psi_R\) is solenoidal and has zero trace.

## Connection to the DSS certificate ansatz

For an explicit approximate profile with a uniform expansion
\[
F_\alpha(\theta,r,\omega)
=r^{-1}A_\alpha(\theta,\omega)
+r^{-2}B_\alpha(\theta,\omega)+O(r^{-3}),
\]
a nonzero leading coefficient on a set of positive measure in \((\theta,\omega)\) contradicts \(F_\alpha\in L^2((0,1)\times\mathbb R^3)\), since the radial integral of its square contains \(\int^\infty dr\). Hence \(A_\alpha=0\) almost everywhere; continuity of the finite-harmonic coefficient upgrades this to pointwise vanishing. This inference requires the uniform remainder expansion and the stated L2 membership for the *same residual representative*. It does not follow from a global L2 norm alone.

The X24 working note derives a candidate phase compatibility condition \(\varsigma=k/(4\pi)\) for active nonzero leading harmonics. That identity must be checked against the exact phase sign convention, active harmonic list, period parameterization and certificate bytes. The public certificate is not currently available; no numerical tail constant is claimed.

## Proof obligations / failure modes

1. Establish the full residual expansion, including similarity drift, nonlinear term, Laplacian, pressure correction, parameter derivatives, forcing support and cell joins.
2. Prove uniformity in angle, time phase and certificate parameter.
3. Show the coefficient \(A_\alpha\) vanishes for each active harmonic; verify the sign and period convention exactly.
4. Bound the next coefficient and remainder with outward-rounded arithmetic.
5. Keep pressure gradients separate: they vanish only in the solenoidal test pairing, not by pointwise cancellation.
6. Establish a certified signal lower bound and the theorem that would force the signal to vanish at the relevant limit. Signal preservation alone is not a contradiction.
7. Justify the moving-test pairing at the regularity of the actual error equation; the energy-class bounds alone do not control the time derivative of the moving correction.

## Disposition

This sharpens the target: the certificate-specific route needs a uniform residual decay exponent strictly greater than 3/2, not merely an L2 residual bound. The candidate exponent 2 is sufficient *if and only if* the full leading coefficient cancellation and uniform remainder enclosure are verified. The argument remains conditional and does not establish the candidate profile or unforced blow-up.
