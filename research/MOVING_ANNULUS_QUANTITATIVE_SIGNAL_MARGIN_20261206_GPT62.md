# Moving annulus: quantitative signal-margin criterion

Date: 2026-12-06
Status: conditional weak-form criterion; no certificate instantiation or blow-up theorem.
Parents: DSS_ANNULAR_RESIDUAL_DECAY_THRESHOLD_20261206_GPT62.md; MOVING_ANNULAR_TEST_WEAK_FORM_PAIRING_REPAIR_20261206_GPT62.md.

## Conditional proposition

Let \(\Phi\in H^1_0(A_1)^3\) be divergence-free on a fixed smooth annulus, and define
\[
R(s)=R_0e^{(s-s_0)/2},\qquad \Psi_R(y)=R(s)^{-2}\Phi(y/R(s)).
\]
Suppose a divergence-free error E satisfies
\[
E\in L^\infty_sL^2_y\cap L^2_sL^2_y\cap L^2_sH^1_y\cap L^2_sL^6_y,
\]
and, distributionally,
\[
\partial_sE=\nu\Delta E-\mathbb P\operatorname{div}
(W\otimes E+E\otimes W+E\otimes E)+F,
\qquad W\in L^\infty_sL^6_y.
\]
Assume the moving test is admissible in the weak formulation and the residual obeys either:
(a) \(F=\operatorname{div}G+\nabla q\), with \(G\in L^2_sL^2_y\); or
(b) a uniform pointwise tail \(|F(s,y)|\le C_F|y|^{-\beta}\) on the swept annuli, with \(\beta>3/2\).

Define \(J(s)=\langle E(s),\Psi_{R(s)}\rangle\). The weak-form identity and dilation estimates imply
\[
|J(S)-J(s_0)|\le A R_0^{-1/2}+B R_0^{-1}+D R_0^{-3/2}
+H R_0^{1-\beta}\quad\text{in case (b)},
\]
for almost every finite S. Here A depends on \(\Phi\) and \(\|E\|_{L^2_sL^2_y}\); B depends on \(\Phi,\|W\|_{L^\infty L^6},\|E\|_{L^2L^6}\); D depends on \(\nu,\Phi,\|\nabla E\|_{L^2L^2}\) and, in case (a), \(\|G\|_{L^2L^2}\); H is the tail constant in case (b). All constants are independent of S and R0 once the annular tail hypotheses are uniform. In case (a), set H=0.

If the initial signal satisfies
\[
J(s_0)\ge c_*R_0^{-1/2},\qquad c_*>0,
\]
and the smallness/margin conditions
\[
A\le c_*/4,\qquad
B R_0^{-1/2}+D R_0^{-1}+H R_0^{3/2-\beta}\le c_*/4
\quad\text{in case (b)}
\]
hold (omit the H-term in case (a)), then \(J(S)\ge(c_*/2)R_0^{-1/2}\) for almost every S. But the finite-energy endpoint gives
\[
|J(S)|\le\|E\|_{L^\infty_sL^2_y}\,R(S)^{-1/2}\|\Phi\|_2\to0
\]
as \(S\to\infty\), a contradiction. Thus the full set of assumptions cannot simultaneously hold.

## Derivation of the error budget

The test identities are
\[
\|\partial_s\Psi_R\|_2\lesssim R^{-1/2},\quad
\|\nabla\Psi_R\|_2\lesssim R^{-3/2},\quad
\|\nabla\Psi_R\|_{3/2}\lesssim R^{-1}.
\]
Their geometric-time norms give:
- Time term: \(\int |E\cdot\partial_s\Psi_R|\lesssim R_0^{-1/2}\|E\|_{L^2L^2}\).
- Viscosity: \(\int |\nabla E:\nabla\Psi_R|\lesssim R_0^{-3/2}\|\nabla E\|_{L^2L^2}\).
- Cross convection: \(\int |(W\otimes E+E\otimes W):\nabla\Psi_R|\lesssim R_0^{-1}\|W\|_{L^\infty L^6}\|E\|_{L^2L^6}\).
- Quadratic convection: \(\int |E\otimes E:\nabla\Psi_R|\lesssim R_0^{-1}\|E\|_{L^2L^6}^2\).
- Residual case (a): pressure vanishes against \(\Psi_R\); stress term is \(O(R_0^{-3/2}\|G\|_{L^2L^2})\).
- Residual case (b): the annular-tail lemma gives \(O(R_0^{1-\beta})\), which is absorbed into B/R0 for \(\beta\ge2\), or more generally into a term smaller than the signal for \(\beta>3/2\) after choosing R0 large.

No estimate for \(\partial_sE\) is used.

## What this does and does not establish

This is a conditional contradiction criterion for a *finite-energy tracking error with a certified nonzero moving-annulus signal*. It identifies the exact quantitative bridge needed between a DSS profile/certificate and a finite-energy physical solution: the leading time-pairing coefficient A must be strictly smaller than the signal, and the remaining residual/nonlinear/viscous budget must fit inside the remaining margin.

It does not show that the Alpöge–Buckmaster construction supplies such an E, signal, residual bound, or smallness. In particular, the unreleased certificate, profile-to-smooth-data map, exact weak-test admissibility, and the relation between E and the approximate profile remain to be checked. A missing hypothesis invalidates the application, not the conditional proposition.
