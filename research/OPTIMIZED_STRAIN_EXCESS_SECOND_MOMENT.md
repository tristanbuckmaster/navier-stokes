# Optimized strain-excess second-moment bound

**Date:** 2026-12-05
**Status:** exact optimization of the integrated vorticity-enstrophy identity.
**Scope:** conditional on the smooth, decaying, similarity-periodic profile assumptions and a certified essential upper bound for the principal strain. This is a necessary profile constraint, not a blow-up theorem.

Let
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\quad
\Omega=\nabla\times W,\quad
\lambda=\lambda_{\max}(S),
\]
and define the period-averaged quantities
\[
A=\overline{\|\nabla\Omega\|_2^2}>0,\qquad
B=\overline{\|\Omega\|_2^2}>0.
\]
Assume the exact averaged identity
\[
\overline{\int \Omega\cdot S\Omega}=\nu A+\tfrac14 B
\]
and a rigorous global upper bound \(\lambda\le M\) almost everywhere, with \(M>1/4\).

For every \(c\in[1/4,M]\), the Rayleigh inequality yields
\[
\overline{\int(\lambda-c)_+|\Omega|^2}
\ge \nu A-(c-\tfrac14)B.
\]
Integrating from \(1/4\) to \(M\) gives
\[
\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\ge 2\nu A\delta-B\delta^2,
\qquad \delta=M-\tfrac14.
\]
The right side is a concave quadratic in \(\delta\), maximized at \(\delta=\nu A/B\). Since the admissible interval is \(0<\delta\le M-1/4\), its best value is attained at
\[
\delta_* = \min\left\{\frac{\nu A}{B},M-\frac14\right\}.
\]
Consequently,
\[
\boxed{
\overline{\int(\lambda-\tfrac14)_+^2|\Omega|^2}
\ge
\begin{cases}
\dfrac{(\nu A)^2}{B},&
M-\tfrac14\ge\dfrac{\nu A}{B},\\[6pt]
2\nu A(M-\tfrac14)-B(M-\tfrac14)^2,&
0<M-\tfrac14<\dfrac{\nu A}{B}.
\end{cases}
}
\]
In particular, if the certified strain cap reaches the unconstrained optimizer, the enstrophy-weighted variance of the principal-strain excess has a lower bound \((\nu A)^2/B\). This removes the arbitrary threshold parameter from the strongest consequence of this one-parameter integration argument.

The conclusion is still conditional: the identity and global cap must hold for the actual profile, not just on a finite grid. The inequality does not construct a profile, establish dynamical accessibility, or imply a singularity for Navier–Stokes.
