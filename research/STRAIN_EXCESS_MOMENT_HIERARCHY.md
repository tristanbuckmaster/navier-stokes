# Higher strain-excess moments from the averaged vorticity identity

**Date:** 2026-12-05
**Status:** real-exponent extension of the integer-indexed threshold-integration hierarchy; exact conditional consequence of the periodic-profile averaged enstrophy identity.
**Scope:** smooth, spatially decaying, similarity-time periodic profiles satisfying the hypotheses stated below. This is a necessary profile constraint, not a profile construction or a blow-up theorem.

## 1. Starting inequality

Let
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\Omega=\nabla\times W,\qquad
\lambda=\lambda_{\max}(S),
\]
and let the overbar denote the space-time average over one similarity period. Set
\[
A=\overline{\|\nabla\Omega\|_2^2},\qquad
B=\overline{\|\Omega\|_2^2}.
\]
Assume \(A,B>0\), all displayed integrals are finite, and
\[
\overline{\int \Omega\cdot S\Omega}
=\nu A+\tfrac14B.
\]
The Rayleigh inequality gives, for every \(s\geq0\),
\[
\overline{\int (\lambda-\tfrac14-s)_+|\Omega|^2}
\geq \nu A-sB. \tag{1}
\]

Assume also the essential upper bound \(\lambda\leq M\) almost everywhere, with \(M>1/4\), and write \(\delta=M-1/4\), \(X=(\lambda-1/4)_+\).

## 2. Moment hierarchy

For any real \(p>1\) and \(x\in[0,\delta]\), the elementary identity
\[
p(p-1)\int_0^\delta (x-s)_+s^{p-2}\,ds=x^p
\]
holds. Multiply (1) by the nonnegative weight \(p(p-1)s^{p-2}\), integrate from \(0\) to \(\delta\), and apply Tonelli to the nonnegative left-hand integrand. This yields
\[
\begin{aligned}
\overline{\int X^p|\Omega|^2}
&\geq p(p-1)\int_0^\delta
s^{p-2}(\nu A-sB)\,ds\\
&=p\nu A\delta^{p-1}-(p-1)B\delta^p.
\end{aligned}
\]
Thus
\[
\boxed{
\overline{\int (\lambda-\tfrac14)_+^p|\Omega|^2}
\geq p\nu A\delta^{p-1}-(p-1)B\delta^p.
} \tag{2}
\]

For \(p=2\), this recovers the second-moment estimate. For \(p=3\), it gives
\[
\overline{\int X^3|\Omega|^2}
\geq 3\nu A\delta^2-2B\delta^3.
\]
The right-hand side is positive whenever
\[
0<\delta<\frac{p}{p-1}\frac{\nu A}{B}.
\]

## 3. Jensen consistency check

Let \(a=\nu A/B\). At \(\delta=a\), the right-hand side of (2) is exactly \(B a^p\). This is an algebraic consistency check and does not establish sharpness of the profile constraint for Navier–Stokes profiles.

## 4. Redundancy with Jensen's inequality

There is a stronger bound that does not require the upper cutoff \(M\). The case \(s=0\) of (1) gives
\[
\overline{\int X|\Omega|^2}\geq\nu A.
\]
Apply Jensen to the finite measure \(d\mu=|\Omega|^2\,dx\,ds\), whose total mass is \(B\). For every \(p\geq1\) for which the moment is finite,
\[
\boxed{
\overline{\int X^p|\Omega|^2}
\geq B\left(\frac{\nu A}{B}\right)^p.
} \tag{3}
\]
The cutoff-integrated lower bound (2) never exceeds (3). Indeed, with \(a=\nu A/B\) and \(r=\delta/a\), its ratio to the Jensen bound is
\[
p r^{p-1}-(p-1)r^p\leq1,
\]
because this function increases on \((0,1)\), decreases on \((1,\infty)\), and equals one at \(r=1\). Thus the integrated hierarchy is a useful consistency check and a cutoff-dependent certificate, but it does **not** improve the unconditional moment lower bound supplied by Jensen. The optimum over the artificial cutoff parameter \(\delta\) is exactly the Jensen bound, attained at \(\delta=\nu A/B\).

This is an important negative result for research prioritization: do not count the cutoff integration as a stronger blow-up obstruction. To obtain genuinely new information, a future estimate must use structure beyond the first weighted moment and convexity—for example, profile-equation constraints, spatial localization, directional geometry, or a rigorously controlled tail.

## 5. Limitations and next use

The integrated estimate is conditional on the averaged enstrophy identity, finiteness needed for Tonelli, and a rigorous global essential-supremum bound \(\lambda\leq M\). A finite-grid maximum does not supply that bound without validated interpolation and tail control. Neither (2) nor (3) implies that a profile exists, that it is dynamically accessible, or that a Navier–Stokes solution blows up.

A useful next step is to seek profile-equation information that is independent of the averaged first moment and Jensen convexity. Any comparison must keep the same measure \(|\Omega|^2\,dx\,ds\) and must not replace essential bounds by sampled maxima.
