# Vorticity-form enstrophy balance for a periodic self-similar profile

**Date:** 2026-12-05  
**Status:** exact conditional identity; independent formulation of the gradient-enstrophy balance, not a blow-up theorem.  
**Target:** smooth unforced 3D incompressible Navier–Stokes on R^3.

## 1. Profile and vorticity equations

Use the backward similarity variables
\[
\tau=T-t,\quad s=-\log\tau,\quad y=x/\sqrt{\tau},
\quad u(t,x)=\tau^{-1/2}W(s,y),\quad p(t,x)=\tau^{-1}q(s,y).
\]
The profile equation is
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]
Set \(\Omega=\nabla\times W\). The curl of the transport term is
\[
\nabla\times((W\cdot\nabla)W)
=(W\cdot\nabla)\Omega-(\Omega\cdot\nabla)W.
\]
Also,
\[
\nabla\times((y\cdot\nabla)W)
=(y\cdot\nabla)\Omega+\Omega.
\]
The latter identity contains an additional \(\Omega\) from differentiating the explicit coordinate factor \(y\). Including the separate \(W/2\) term, the vorticity equation becomes
\[
\partial_s\Omega-\nu\Delta\Omega+(W\cdot\nabla)\Omega
-(\Omega\cdot\nabla)W+\tfrac12(y\cdot\nabla)\Omega+\Omega=0.
\]

## 2. Vorticity enstrophy identity

Assume \(W,\Omega\) are smooth, periodic in \(s\) with period \(S\), and decay sufficiently rapidly in space, uniformly over one period, so all integrations by parts are justified and boundary terms vanish. Pair the vorticity equation with \(\Omega\).

The time and viscous terms are
\[
\int \partial_s\Omega\cdot\Omega=\tfrac12\frac{d}{ds}\|\Omega\|_2^2,
\qquad
-\nu\int\Delta\Omega\cdot\Omega=\nu\|\nabla\Omega\|_2^2.
\]
The transport term vanishes by incompressibility:
\[
\int (W\cdot\nabla)\Omega\cdot\Omega
=\tfrac12\int W\cdot\nabla|\Omega|^2=0.
\]
The stretching term is
\[
-\int ((\Omega\cdot\nabla)W)\cdot\Omega
=-\int \Omega_i\Omega_j\partial_j W_i.
\]
In three dimensions the similarity drift contributes
\[
\tfrac12\int(y\cdot\nabla\Omega)\cdot\Omega
=-\tfrac34\|\Omega\|_2^2,
\]
while the final \(+\Omega\) term contributes \(+\|\Omega\|_2^2\). Thus
\[
\boxed{\tfrac12\frac{d}{ds}\|\Omega\|_2^2
+\nu\|\nabla\Omega\|_2^2
-\int\Omega_i\Omega_j\partial_jW_i
+\tfrac14\|\Omega\|_2^2=0.}
\]

Averaging over one similarity period gives the necessary condition
\[
\boxed{\operatorname{avg}_s\int\Omega_i\Omega_j\partial_jW_i
=\nu\operatorname{avg}_s\|\nabla\Omega\|_2^2
+\tfrac14\operatorname{avg}_s\|\Omega\|_2^2.}
\]
Consequently, any nontrivial profile in this class must have strictly positive period-averaged vortex stretching. This is a signed requirement, not a contradiction: vortex stretching can be positive.

## 3. Cross-check against the gradient formulation

For divergence-free smooth fields with the stated decay,
\[
\|\nabla\Omega\|_2^2=\|\Delta W\|_2^2,
\qquad
\|\Omega\|_2^2=\|\nabla W\|_2^2.
\]
The cubic identity is
\[
\int (W\cdot\nabla)W\cdot(-\Delta W)
=-\int\Omega_i\Omega_j\partial_jW_i.
\]
Therefore the period-averaged vorticity identity is exactly equivalent to the gradient-enstrophy identity
\[
\operatorname{avg}_s N(W)
=-\nu\operatorname{avg}_s\|\Delta W\|_2^2
-\tfrac14\operatorname{avg}_s\|\nabla W\|_2^2.
\]
This gives two independently implementable evaluations of the same nonlinear balance: a gradient-cubic contraction and a vorticity-stretching contraction. Their agreement is a useful diagnostic for any candidate profile code.

## 4. Research implications

1. A candidate profile must exhibit positive mean stretching large enough to pay both viscous dissipation and the positive similarity-drift cost.
2. The stretching contraction must be evaluated with the full strain tensor; pointwise vorticity magnitude alone does not determine its sign.
3. Numerical work should compute the stretching term in both the vorticity and gradient formulations and report a rigorous error enclosure for their difference.
4. Period closure of \(\|\Omega\|_2^2\) is essential; a transient positive stretching burst is not enough.
5. The exact identity supplies a necessary filter for candidate profiles and can reject a profile if a rigorous upper bound on mean stretching is smaller than the required right-hand side.

## 5. Scope limitations

The hypotheses (smoothness, spatial decay, and similarity-time periodicity) are assumptions, not established properties of the Alpöge–Buckmaster profile. The identity neither constructs a profile nor verifies its certificate, stability, or matching to smooth finite-energy initial data. It proves neither blow-up nor global regularity for the original equation.

