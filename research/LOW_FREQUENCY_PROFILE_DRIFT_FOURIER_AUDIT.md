# Fourier-space dilation audit for low-frequency profile concentration

**Date:** 2026-12-05  
**Status:** exact operator identity and stationary-family obstruction; not a profile existence theorem or blow-up result.  
**Parent:** `LOW_FREQUENCY_SCALE_OBSTRUCTION.md`, branch `research/low-frequency-scale-obstruction-20261205`.

## 1. Question

The spatial dilation family \(\phi_L(y)=\phi(y/L)\) defeats any whole-space Poincare estimate comparing \(\|\Delta\phi\|_2\) to \(\|\nabla\phi\|_2\). But it is not a solution of the self-similar profile equation. What term in the profile equation detects this low-frequency concentration?

Use the unforced three-dimensional profile equation
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]
Let
\[
\mathcal D W=\frac12(y\cdot\nabla W+W).
\]

## 2. Exact Fourier representation

Use \(\widehat f(\xi)=\int_{\mathbb R^3}e^{-iy\cdot\xi}f(y)\,dy\). For a Schwartz field (and by distributional extension whenever the terms are defined),
\[
\widehat{y\cdot\nabla W}
=-3\widehat W-\xi\cdot\nabla_\xi\widehat W.
\]
Therefore
\[
\boxed{\widehat{\mathcal D W}
=-\widehat W-\frac12\xi\cdot\nabla_\xi\widehat W.}
\]
Since \(\nabla\cdot W=0\), the drift field \(\mathcal D W\) is also divergence-free:
\[
\nabla\cdot(y\cdot\nabla W)
=\nabla\cdot W+y\cdot\nabla(\nabla\cdot W)=0.
\]
Thus the Leray projection does not remove this drift contribution. In Fourier variables, for \(\xi\ne0\), the pressure-free equation is
\[
\boxed{
\partial_s\widehat W+\nu|\xi|^2\widehat W
+i\mathbb P(\xi)_{ik}\xi_j\widehat{W_jW_k}
-\left(1+\frac12\xi\cdot\nabla_\xi\right)\widehat W=0,
}
\]
where \(\mathbb P(\xi)=I-\xi\otimes\xi/|\xi|^2\). The nonlinear term is written as \(\nabla\cdot(W\otimes W)\), using incompressibility.

This identifies the missing mechanism in a purely spatial scaling argument: the similarity-dilation operator is order zero in physical amplitude and is not suppressed when the profile is dilated to large spatial scales.

## 3. Exact scaling of the stationary low-frequency test family

Take a nonzero \(\phi\in C_c^\infty(\mathbb R^3;\mathbb R^3)\) with \(\nabla\cdot\phi=0\), and put \(W_L(y)=\phi(y/L)\). Then
\[
\|\mathcal D W_L\|_2=L^{3/2}\|\mathcal D\phi\|_2,
\quad
\|(W_L\cdot\nabla)W_L\|_2
=L^{1/2}\|(\phi\cdot\nabla)\phi\|_2,
\quad
\|\Delta W_L\|_2=L^{-1/2}\|\Delta\phi\|_2.
\]
The pressure-free stationary residual is the Leray projection
\[
\mathcal R_L=\mathbb P\big[-\nu\Delta W_L+(W_L\cdot\nabla)W_L+\mathcal D W_L\big]
=-\nu\Delta W_L+\mathbb P[(W_L\cdot\nabla)W_L]+\mathcal D W_L.
\]
Here \(\Delta W_L\) and \(\mathcal D W_L\) are divergence-free, while the nonlinear term need not be. Since \(\mathbb P\) is an \(L^2\) contraction, \(\|\mathbb P[(W_L\cdot\nabla)W_L]\|_2\le\|(W_L\cdot\nabla)W_L\|_2\). The reverse triangle inequality therefore gives
\[
\boxed{
\|\mathcal R_L\|_2
\ge L^{3/2}\|\mathcal D\phi\|_2
-L^{1/2}\|(\phi\cdot\nabla)\phi\|_2
-\nu L^{-1/2}\|\Delta\phi\|_2.
}
\]
Moreover \(\|\mathcal D\phi\|_2>0\) for every nonzero compactly supported \(\phi\): if \(\mathcal D\phi=0\), then along each ray \(r\theta\), \(r\partial_r\phi+\phi=0\), so \(r\phi(r\theta)\) is constant in \(r\); compact support forces that constant, and hence \(\phi\), to vanish. It follows that
\[
\|\mathcal R_L\|_2\longrightarrow\infty
\qquad (L\to\infty).
\]

**Conclusion:** the static compactly supported low-frequency family that defeats a Poincare gap is strongly excluded as an approximate stationary similarity profile. This is a profile-operator obstruction, not a universal lower bound for \(A/B\) over all time-dependent profiles.

## 4. What this does not prove

A time-dependent family may have \(\partial_sW\) of order \(L^{3/2}\), potentially cancelling the drift term. The stationary estimate above does not control that cancellation by itself. A weighted temporal coercivity estimate for fixed rotational recurrence is now given in `WEIGHTED_TEMPORAL_DILATION_COERCIVITY.md`; it excludes the specific tail-compatible family `W_L=L^{-1} phi(s,y/L)` under uniform weighted derivative bounds. It does not rule out arbitrary oscillatory or DSS profiles. A general extension to arbitrary profiles still needs control of high-frequency concentration, modulation, and the full profile PDE.

The Fourier identity also requires sufficient regularity/decay to interpret the transform and nonlinear product; for critical \(r^{-1}\) tails it must be stated distributionally or with cutoffs and justified limits.

## 5. Decisive next tests

1. **Completed:** the follow-up note
   LOW_FREQUENCY_TEMPORAL_DILATION_COERCIVITY_20261205.md proves an exact
   period-averaged dilation coercivity identity for every spatial derivative
   order m >= 1. It rules out cancellation of the derivative-space drift by
   time modulation alone.
2. Combine the m=2 and higher-order residual inequalities with the
   strain-moment hierarchy, seeking a profile-specific contradiction or a
   stronger relation between A and B.
3. Add the exact drift residual as a diagnostic to any profile solver;
   evaluate it separately from viscosity and nonlinearity.
4. Do not infer a whole-profile coercive estimate from the stationary-family
   result or from the bounded-shape family exclusion.

**Evidence classification:** exact Fourier identity; exact dilation scaling; rigorous exclusion of the specified stationary test family from small-residual profile sequences. No existence, stability, certificate verification, or finite-time blow-up claim.
