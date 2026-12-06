# Moving Bogovskii test: energy-class bounds do not control the time derivative

Date: 2026-12-06
Status: exact functional counterexample to a proposed estimate; not a Navier–Stokes solution and not a counterexample to the profile theorem.
Parent: MASTER_PROMPT.md; related DSS_MOVING_BOGOVSKII_TIME_DERIVATIVE_ENERGY_CLASS_OBSTRUCTION_20261206T2325Z_GPT62.md from the X24 working notes.

## Claim

There is no constant C such that, for all smooth compactly supported-in-space vector fields E on a fixed annulus A and time interval I=(0,2pi),
\[
\|\partial_s E\|_{L^2(I;W^{-1,p'}(A))}
\le C\left(\|E\|_{L^2(I;H^1(A))}
+\|E\|_{L^\infty(I;L^6(A))}\right),
\qquad 1<p'<\infty.
\]
The failure already occurs for a one-dimensional temporal oscillation multiplying a fixed spatial test field. It persists even when the spatial test field is divergence-free.

## Construction and proof

Choose a nonzero vector potential \(a\in C_c^\infty(A)^3\) whose curl is nonzero, and set \(\phi=\nabla\times a\). Then \(\phi\in C_c^\infty(A)^3\), \(\operatorname{div}\phi=0\), and \(\phi\ne0\). Define
\[
E_N(s,y)=N^{-1/2}\sin(Ns)\phi(y),\qquad N=1,2,\ldots.
\]
Then
\[
\|E_N\|_{L^2_sH^1_y}
\le C_I N^{-1/2}\|\phi\|_{H^1},
\qquad
\|E_N\|_{L^\infty_sL^6_y}
\le N^{-1/2}\|\phi\|_6.
\]
But
\[
\partial_sE_N=N^{1/2}\cos(Ns)\phi(y),
\]
so
\[
\|\partial_sE_N\|_{L^2_sW^{-1,p'}_y}
=N^{1/2}\|\cos(Ns)\|_{L^2(0,2\pi)}
\|\phi\|_{W^{-1,p'}(A)}.
\]
Since \(\phi\ne0\), the last spatial norm is positive. The ratio of the derivative norm to the sum of the two energy-class norms is bounded below by a positive constant times N. It is therefore unbounded.

This is an exact functional counterexample on a fixed bounded annulus, within the divergence-free class. It does not solve the PDE and does not disprove any estimate that uses additional information from the projected error equation.

## Consequence for the moving-annulus argument

A proposed moving-test proof cannot infer the required time derivative estimate solely from
\[
E\in L^2_sH^1_y\cap L^\infty_sL^6_y.
\]
Any such estimate must use additional temporal information from the equation, residual, or stronger hypotheses.

For the projected error equation
\[
\partial_sE=\nu\Delta E
-\mathbb P\operatorname{div}(W\otimes E+E\otimes W+E\otimes E)+F,
\]
each term must be estimated in the precise dual space of the time-dependent Bogovskii test. In particular:
- \(\Delta E\) is naturally controlled in a negative Sobolev space using \(\nabla E\in L^2_sL^2_y\), but expanding-domain constants must be tracked.
- If \(W\in L^\infty_sL^6_y\) and \(E\in L^2_sL^6_y\), then \(W\otimes E\in L^2_sL^3_y\); the divergence and dual exponents must be explicit.
- \(E\otimes E\in L^1_sL^3_y\) at this level, which is not automatically an \(L^2_s\) estimate.
- The profile residual F requires an independent bound; it cannot be bounded by the annular tracking estimate that it is meant to prove.
- Pressure must be removed by exact solenoidal pairing or handled through the Leray projection, including nonlocal and harmonic components.
- The derivative of the moving cutoff/Bogovskii correction and all radius-dependent constants must be included.

## Falsification / repair criteria

The moving-test route remains viable if the actual equation yields sufficient temporal regularity in the exact dual space, with constants uniform in the annulus radius, or if a different weak formulation avoids differentiating the test. If neither is available, this particular proof route is blocked. Do not silently assume the missing derivative bound.

## Disposition

The energy-class-only inference is rigorously false, even on divergence-free fields. The first remaining task is to write the complete distributional projected error equation and prove each term belongs to the exact dual space required by the chosen moving test. This result narrows the proof obligation; it does not establish a candidate profile, certificate, or blow-up.
