# Backward-DSS vorticity equation and enstrophy balance

Date: 2026-12-05  
Status: necessary identity for candidate-profile auditing; not a blow-up proof.

## 1. Rescaled vorticity equation

Use the backward-DSS variables

\[
\tau=T-t,\qquad s=-\log\tau,\qquad y=x/\sqrt{\tau},
\]

and write

\[
u(t,x)=\tau^{-1/2}W(s,y),\qquad
\omega(t,x)=\nabla_x\times u=\tau^{-1}\Omega(s,y),
\qquad \Omega=\nabla_y\times W.
\]

The physical vorticity equation is

\[
\partial_t\omega+(u\cdot\nabla)\omega
=(\omega\cdot\nabla)u+\nu\Delta\omega.
\]

Substitution gives the exact rescaled equation

\[
\Omega_s+\Omega+\frac12(y\cdot\nabla)\Omega
+(W\cdot\nabla)\Omega
=(\Omega\cdot\nabla)W+\nu\Delta\Omega,
\qquad \nabla\cdot W=0.
\]

Let \(S(W)=\frac12(\nabla W+\nabla W^T)\) be the symmetric strain tensor. Since the antisymmetric part of \(\nabla W\) has zero quadratic form,

\[
\Omega\cdot((\Omega\cdot\nabla)W)
=\Omega^T S(W)\Omega.
\]

Thus only the strain component aligned with vorticity contributes to enstrophy production.

## 2. Localized enstrophy identity

Set \(f=|\Omega|^2\), and let \(\chi_R\) be a smooth compactly supported cutoff. Multiply the rescaled vorticity equation by \(\chi_R\Omega\) and integrate. With

\[
E_R(s)=\int \chi_R|\Omega|^2\,dy,\qquad
D_R(s)=\int \chi_R|\nabla\Omega|^2\,dy,
\]

one obtains

\[
\begin{aligned}
\frac12\partial_s E_R+\frac14 E_R+\nu D_R
={}&\int\chi_R\,\Omega^T S(W)\Omega\,dy\\
&+\frac14\int(y\cdot\nabla\chi_R)|\Omega|^2\,dy\\
&+\frac12\int(W\cdot\nabla\chi_R)|\Omega|^2\,dy\\
&-\nu\int\nabla\chi_R\cdot(\Omega\cdot\nabla\Omega)\,dy.
\end{aligned}
\]

The final three terms are cutoff/flux errors. They must not be discarded without decay or integrability estimates. This localized identity is the safe starting point when the profile has borderline spatial decay.

If the cutoff errors vanish as \(R\to\infty\), and the required integrals are finite, then

\[
\frac12\partial_s\|\Omega\|_2^2
+\frac14\|\Omega\|_2^2
+\nu\|\nabla\Omega\|_2^2
=\int_{\mathbb R^3}\Omega^T S(W)\Omega\,dy.
\]

If in addition the profile is periodic in \(s\) with period \(P\), averaging over one period yields

\[
\frac1P\int_0^P\int_{\mathbb R^3}\Omega^T S(W)\Omega\,dy\,ds
=
\frac1{4P}\int_0^P\|\Omega(s)\|_2^2\,ds
+\frac{\nu}{P}\int_0^P\|\nabla\Omega(s)\|_2^2\,ds.
\]

This is a necessary balance: average vortex stretching must be positive and must pay both the similarity-dilation term and viscous enstrophy dissipation.

## 3. Geometric consequence

Where \(\Omega\ne0\), define

\[
\lambda_\parallel(s,y)
=\frac{\Omega^T S(W)\Omega}{|\Omega|^2}.
\]

Then the period-averaged identity states that the vorticity-weighted average of \(\lambda_\parallel\) is positive. A candidate periodic profile with nonpositive aligned strain everywhere cannot satisfy the identity if the cutoff errors vanish and the profile has nonzero vorticity.

This does not require the strain to be positive definite. It requires sustained positive stretching specifically along the vorticity direction, in a weighted integral sense.

## 4. Scaling consistency

For the same backward-DSS ansatz,

\[
\|\omega(t)\|_2=\tau^{-1/4}\|\Omega(s)\|_2,
\qquad
\|\nabla\omega(t)\|_2=\tau^{-3/4}\|\nabla\Omega(s)\|_2.
\]

Consequently, physical enstrophy, viscous enstrophy dissipation, vortex stretching, and the time derivative of enstrophy all scale as \(\tau^{-1/2}\) or \(\tau^{-3/2}\) at the level of the corresponding squared/integrated terms. The rescaled identity is dimensionally consistent.

## 5. Tail and boundary audit

A velocity bound \(W=O(|y|^{-1})\) does not alone imply the derivative bounds needed to remove the cutoff terms. If one separately proves

\[
\Omega=O(|y|^{-2}),\qquad \nabla\Omega=O(|y|^{-3}),
\]

then the three boundary terms vanish along expanding spheres:

- dilation flux: \(R\int_{\partial B_R}|\Omega|^2=O(R^{-1})\);
- transport flux: \(\int_{\partial B_R}|W||\Omega|^2=O(R^{-3})\);
- diffusion flux: \(\int_{\partial B_R}|\Omega||\nabla\Omega|=O(R^{-3})\).

These are illustrative sufficient pointwise tails. If only integral decay is available, prove cutoff-error convergence directly. Never infer \(\nabla W=O(|y|^{-2})\) merely from \(W=O(|y|^{-1})\).

## 6. Audit checklist for a candidate DSS profile

1. Derive \(\Omega=\nabla\times W\) from the exact profile, including any rotation or discrete-time symmetry.
2. Establish \(\Omega\in L^2_y\) and \(\nabla\Omega\in L^2_y\), or retain the cutoff formulation.
3. Prove the three cutoff errors vanish over a period.
4. Compute or rigorously bound the aligned strain integral \(\int\Omega^T S(W)\Omega\).
5. Check that its period average balances the dilation and viscous terms.
6. If the profile has a nonzero vorticity field but no positive aligned stretching, identify the missing flux or a violated hypothesis.

The certificate currently unavailable from the authors prevents evaluating these quantities for their actual profile. This note records a necessary identity and the exact estimates that must accompany its use; it does not establish or refute the announced theorem.
