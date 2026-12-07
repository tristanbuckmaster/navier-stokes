# DSS angular H1 compactness gate for the homogeneous pressure monopole

**Date:** 2026-12-07  
**Status:** rigorous conditional compactness lemma. It does not verify any unpublished profile/certificate and does not prove blow-up.

## Purpose

The degree-zero homogeneous pressure coefficient for a smooth divergence-free degree -1 leading field is

\[
 b_0(s)=-\frac{1}{8\pi}\int_{S^2}|a_T(s,\omega)|^2\,d\omega.
\]

To pass this quadratic quantity from finite angular-mode approximations to a limiting profile, coefficientwise convergence alone is insufficient: energy can escape to arbitrarily high spherical harmonics. The missing compactness input can be stated quantitatively as a phase-integrated angular H1 bound.

## Theorem (phase-space compactness)

Let \(I=[0,P]\), and let \(a_n,a:I\times S^2\to\mathbb R^3\) be measurable tangent fields (the same argument applies componentwise to arbitrary vector fields). Use the spectral convention

\[
\|g(s,\cdot)\|_{H^1(S^2)}^2
=\sum_{\ell=0}^{\infty}\sum_{m=-\ell}^{\ell}
 (1+\ell(\ell+1))|g_{\ell m}(s)|^2.
\]

Assume

1. \(\sup_n\int_I\|a_n(s)\|_{H^1(S^2)}^2\,ds\le M^2\), and \(a\in L^2(I;H^1(S^2))\) with the same bound;
2. for every finite angular cutoff \(L\), the projection \(P_{\le L}a_n\to P_{\le L}a\) strongly in \(L^2(I\times S^2)\).

Then \(a_n\to a\) strongly in \(L^2(I\times S^2)\). More precisely,

\[
\|a_n-a\|_{L^2(I\times S^2)}
\le \|P_{\le L}(a_n-a)\|_{L^2}
 +\frac{2M}{\sqrt{1+(L+1)(L+2)}}.
\]

## Proof

For the high-mode tail, Parseval and the monotonicity of \(1+\ell(\ell+1)\) give

\[
\|(1-P_{\le L})a_n\|_{L^2(I\times S^2)}^2
\le \frac{1}{1+(L+1)(L+2)}
\int_I\|a_n(s)\|_{H^1}^2 ds.
\]

The same bound holds for \(a\). The triangle inequality yields the displayed estimate. First choose \(L\) large, then use the assumed finite-mode convergence. This proves strong convergence.

**Convention check:** the H1 norm uses the eigenvalue weight to the first power, \(1+\ell(\ell+1)\), not its square. If a note writes \([1+\ell(\ell+1)]^\sigma\), then \(\sigma=1\) is H1. The tail *squared* factor is \([1+(L+1)(L+2)]^{-1}\); the norm tail has its square root.

## Corollary (continuity of the pressure monopole)

Let \(a_{n,T}\) and \(a_T\) be tangential projections. Strong L2 convergence and the uniform L2 bound imply

\[
\left|\int_I\!\int_{S^2}
 (|a_{n,T}|^2-|a_T|^2)\,d\omega ds\right|
\le \|a_{n,T}-a_T\|_{L^2}
 (\|a_{n,T}\|_{L^2}+\|a_T\|_{L^2})\to0.
\]

Consequently the phase-integrated homogeneous pressure monopole converges:

\[
\int_I b_{0,n}(s)ds\longrightarrow\int_I b_0(s)ds.
\]

The quantitative error is bounded by

\[
\frac{1}{8\pi}\|a_{n,T}-a_T\|_2
 (\|a_{n,T}\|_2+\|a_T\|_2).
\]

## Relevance to the unforced DSS candidate

This supplies a clean compactness gate for passing a numerically approximated angular tail to the sign-definite pressure-monopole identity. It does **not** supply the hypotheses. In particular, the unpublished certificate/profile must provide (or the PDE must imply):

- a uniform phase-integrated angular H1 bound for the relevant tangential leading coefficients;
- convergence of every fixed finite harmonic projection;
- uniform differentiated asymptotics connecting the profile to its degree -1 leading coefficient;
- canonical pressure matching for the full noncompact profile.

The spatial decay \(|W(y)|\lesssim(1+|y|)^{-1}\) alone does not imply the angular H1 bound or low-mode convergence. Nor does this lemma turn a pressure coefficient into a contradiction: the pressure-gradient decay \(r^{-3}\) permits an \(r^{-2}\) pressure monopole.

## Exact regression

Run `python3 -B research/check_dss_angular_h1_compactness_pressure_monopole_20261207.py`. The regression uses rational finite harmonic coefficient arrays to check the exact spectral tail factor and quadratic continuity bound. It tests finite-dimensional bookkeeping only; the theorem above supplies the infinite-dimensional proof.
