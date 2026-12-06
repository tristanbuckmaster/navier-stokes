# Moving annular test: weak-form pairing avoids differentiating the error

Date: 2026-12-06
Status: conditional functional-analytic repair; not a Navier–Stokes blow-up theorem.
Parent: MASTER_PROMPT.md; related MOVING_BOGOVSKII_TIME_REGULARITY_OBSTRUCTION_20261206_GPT62.md.

## Main observation

The energy-class counterexample to controlling \(\partial_sE\) remains correct. But a moving-test proof need not differentiate E. Starting from the distributional error equation, integrate by parts in similarity time and place the derivative on the explicitly known test field. The resulting terms can be paired using the energy-class norms and the scale decay of the moving test.

This is a potentially decisive repair of the *time-derivative step*, not a closure of the full profile-to-blow-up argument.

## Setup and exact scaling

Let \(A_1\subset\mathbb R^3\) be a fixed smooth annulus and let \(\Phi\in H^1_0(A_1)^3\) be divergence-free. Define
\[
R(s)=R_0e^{(s-s_0)/2},\qquad
\Psi_R(y)=R(s)^{-2}\Phi(y/R(s)).
\]
Then \(\operatorname{div}\Psi_R=0\), and direct differentiation gives
\[
\partial_s\Psi_R=-\Psi_R-\tfrac12(y\cdot\nabla)\Psi_R.
\]
Dilation yields
\[
\|\Psi_R\|_2=R^{-1/2}\|\Phi\|_2,\quad
\|\partial_s\Psi_R\|_2\le C_\Phi R^{-1/2},\quad
\|\nabla\Psi_R\|_2=R^{-3/2}\|\nabla\Phi\|_2,
\]
and
\[
\|\nabla\Psi_R\|_{3/2}=R^{-1}\|\nabla\Phi\|_{3/2}.
\]
Consequently,
\[
\|\partial_s\Psi_R\|_{L^2_sL^2_y}
\le \sqrt{2}\,C_\Phi R_0^{-1/2},
\quad
\|\nabla\Psi_R\|_{L^2_sL^2_y}
=\sqrt{2/3}\,R_0^{-3/2}\|\nabla\Phi\|_2,
\]
and
\[
\|\nabla\Psi_R\|_{L^2_sL^{3/2}_y}
=R_0^{-1}\|\nabla\Phi\|_{3/2},
\qquad
\|\nabla\Psi_R\|_{L^\infty_sL^{3/2}_y}
\le R_0^{-1}\|\nabla\Phi\|_{3/2}.
\]

## Weak-form term-by-term pairing

Assume, on the relevant similarity-time interval,
\[
E\in L^\infty_sL^2_y\cap L^2_sH^1_y\cap L^2_sL^6_y,
\qquad W\in L^\infty_sL^6_y.
\]
The first two assumptions are the usual finite-energy error bounds; the L2-in-time L6 bound follows from the stated \(L^2_sH^1_y\) bound in three dimensions.

For the projected error equation
\[
\partial_sE=\nu\Delta E
-\mathbb P\operatorname{div}(W\otimes E+E\otimes W+E\otimes E)+F,
\]
test distributionally against \(\Psi_R(s)\) and transfer the time derivative onto \(\Psi_R\). Each term has the following bound:

1. **Time derivative of the test.**
\[
\left|\int E\cdot\partial_s\Psi_R\,dy\,ds\right|
\le \|E\|_{L^2_sL^2_y}\,
\|\partial_s\Psi_R\|_{L^2_sL^2_y}
\lesssim C_\Phi R_0^{-1/2}\|E\|_{L^2_sL^2_y}.
\]
No \(\partial_sE\) estimate is used.

2. **Viscosity.**
\[
\left|\int\nabla E:\nabla\Psi_R\right|
\le \|\nabla E\|_{L^2_sL^2_y}
\|\nabla\Psi_R\|_{L^2_sL^2_y}
\lesssim R_0^{-3/2}\|\nabla E\|_{L^2_sL^2_y}.
\]

3. **Cross convection.** Since \(W\in L^\infty_sL^6_y\) and \(E\in L^2_sL^6_y\), one has \(W\otimes E,E\otimes W\in L^2_sL^3_y\). Thus
\[
\left|\int (W\otimes E+E\otimes W):\nabla\Psi_R\right|
\lesssim \|W\|_{L^\infty_sL^6_y}
\|E\|_{L^2_sL^6_y}
\|\nabla\Psi_R\|_{L^2_sL^{3/2}_y}
\lesssim R_0^{-1}.
\]

4. **Quadratic convection.** Since \(E\in L^2_sL^6_y\), \(E\otimes E\in L^1_sL^3_y\). Use the *L-infinity-in-time* test bound:
\[
\left|\int E\otimes E:\nabla\Psi_R\right|
\le \|E\|_{L^2_sL^6_y}^2
\|\nabla\Psi_R\|_{L^\infty_sL^{3/2}_y}
\lesssim R_0^{-1}.
\]
The quadratic term need not be upgraded to L2 in time.

5. **Pressure.** A pure pressure gradient pairs to zero exactly because \(\operatorname{div}\Psi_R=0\) and \(\Psi_R\) has zero trace. If using the Leray projection, verify its distributional pairing agrees with this solenoidal test; do not replace nonlocal pressure by a local estimate without its harmonic component.

6. **Profile residual.** This remains independent. If \(F=\operatorname{div}G+\nabla q\) with \(G\in L^2_sL^2_y\), the solenoidal test annihilates \(\nabla q\), and the stress contribution is O(R0^-3/2). Alternatively, a separately certified pointwise tail \(|F|\lesssim |y|^{-\beta}\) gives the annular estimate in DSS_ANNULAR_RESIDUAL_DECAY_THRESHOLD_20261206_GPT62.md. A mere global L2 residual bound is not enough to make it negligible relative to an R0^-1/2 signal.

## Endpoint and weak-regularity obligations

On a finite interval \([s_0,S]\), the distributional integration-by-parts identity requires an admissible time-dependent test and the relevant weak traces. If \(E\in L^\infty_sL^2_y\), then
\[
|\langle E(S),\Psi_{R(S)}\rangle|
\le \|E\|_{L^\infty_sL^2_y}R(S)^{-1/2}\|\Phi\|_2
\longrightarrow0
\]
as \(S\to\infty\). The initial pairing must be bounded below independently by the candidate profile certificate.

Further checks are required:
- Establish the exact projected error equation and viscosity normalization.
- Justify the time-dependent test in the weak formulation by smooth approximation, including the expanding support and cutoff/Bogovskii construction.
- Check every annulus remains in the region where the assumed profile/error bounds hold.
- Keep constants uniform in the certificate parameter and time phase.
- Establish the residual bound independently, without circular use of the tracking estimate.
- Prove a separate theorem that forces the limiting signal to vanish; the above estimates alone do not create a contradiction.

## Disposition

The temporal oscillation counterexample shows that energy bounds do not control \(\partial_sE\). The weak-form calculation shows this derivative estimate may be unnecessary: the explicit \(\partial_s\Psi_R\) is square-integrable in time and can pair with \(E\in L^2_sL^2_y\). The cross and quadratic nonlinearities also admit natural pairings with the scaled gradient test. This removes one artificial regularity hurdle, while leaving residual control, weak-test justification, signal certification and the final contradiction open.
