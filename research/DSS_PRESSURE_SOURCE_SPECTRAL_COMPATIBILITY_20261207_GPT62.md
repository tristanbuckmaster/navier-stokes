# Spectral compatibility and source-based pressure-gradient bound

**Date:** 2026-12-07  
**Status:** exact conditional spherical-harmonic consequence of the homogeneous pressure equation. It is a certificate audit criterion, not a profile construction.

## Setup

Let the degree -4 pressure source have angular expansion
\[
-\Delta q=r^{-4}S(\omega),
\]
and seek a pure homogeneous degree -2 pressure tail
\[
q=r^{-2}B(\omega).
\]
Then
\[
(-\Delta_{S^2}-2)B=S.
\]
Let \(\Pi_\ell\) denote orthogonal projection onto spherical harmonics of degree \(\ell\), with normalized sphere L2 norm \(\|F\|_2^2=(4\pi)^{-1}\int_{S^2}|F|^2\).

## Resonant dipole compatibility

Since the eigenvalue of \(-\Delta_{S^2}\) on degree one is 2, the operator \(-\Delta_{S^2}-2\) has a degree-one kernel. Therefore a pure homogeneous solution requires
\[
\boxed{\Pi_1 S=0.}
\]
If \(\Pi_1S\ne0\), the corresponding particular solution necessarily contains a resonant logarithmic term. For a degree-one harmonic Y,
\[
-\Delta\big(r^{-2}\log r\,Y(\omega)\big)=3r^{-4}Y(\omega),
\]
so the forced coefficient is \(\frac13 r^{-2}\log r\,\Pi_1S\). Its gradient has a logarithmically growing \(r^{-3}\) coefficient and is incompatible with a uniform bound \(|\nabla q|\le C_q(1+r)^{-3}\), unless another assumption in the pure homogeneous tail ansatz fails.

## Source-based lower bound

For \(\ell\ge2\),
\[
\Pi_\ell B=\frac{\Pi_\ell S}{\ell(\ell+1)-2}.
\]
Parseval gives
\[
\operatorname{Var}(B)=\sum_{\ell\ge1}\|\Pi_\ell B\|_2^2
\ge\sum_{\ell\ge2}\frac{\|\Pi_\ell S\|_2^2}{(\ell(\ell+1)-2)^2}.
\]
Combining with the angular H1 pressure-gradient inequality yields
\[
\boxed{
C_q^2\ge 4b_0^2+6\sum_{\ell\ge2}
\frac{\|\Pi_\ell S\|_2^2}{(\ell(\ell+1)-2)^2}.
}
\]
If the degree -1 divergence-free velocity tail has tangential part A_T, then \(2|b_0|=\langle|A_T|^2\rangle\), so the first term is the square of its normalized tangential-energy mean.

## Proof notes

The degree-one compatibility is the Fredholm orthogonality condition for the self-adjoint angular operator. The logarithmic particular solution follows by differentiating the radial Laplacian indicial polynomial at its repeated resonant exponent. For degrees at least two, invert the diagonal spherical-harmonic operator. Orthogonality and Parseval yield the variance lower bound. The previous angular H1 theorem supplies the pressure-gradient inequality.

## Limits and use

The result assumes the source and pressure admit the stated homogeneous leading expansions and that differentiated remainders are uniform enough to pass to the gradient bound. A nonzero degree-one source rules out this *pure homogeneous* pressure ansatz under the stated gradient decay; it does not rule out all possible DSS profiles. The source projections must be computed or interval-certified from the candidate velocity tail. This does not establish profile existence or finite-time blow-up.
