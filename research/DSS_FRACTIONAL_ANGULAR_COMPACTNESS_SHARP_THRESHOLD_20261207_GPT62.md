# Fractional angular regularity threshold for DSS pressure-monopole compactness

**Date:** 2026-12-07  
**Status:** sharp compactness criterion for angular spectral approximation. Conditional analytic lemma; not a blow-up result.

## Theorem

Let \(I=[0,P]\), and let \(a_n,a\) be scalar or componentwise vector fields on \(I\times S^2\). Define

\[
\|g\|_{L^2(I;H^s(S^2))}^2
=\int_I\sum_{\ell,m}
 (1+\ell(\ell+1))^s|g_{\ell m}(t)|^2dt.
\]

Fix any \(s>0\). Suppose

1. \(\sup_n\|a_n\|_{L^2H^s}\le M\) and \(\|a\|_{L^2H^s}\le M\);
2. for each finite \(L\), \(P_{\le L}a_n\to P_{\le L}a\) strongly in \(L^2(I\times S^2)\).

Then \(a_n\to a\) strongly in \(L^2(I\times S^2)\), with

\[
\|a_n-a\|_{L^2}
\le \|P_{\le L}(a_n-a)\|_{L^2}
+\frac{2M}{[1+(L+1)(L+2)]^{s/2}}.
\]

The proof is the spectral-tail estimate: for every \(g\),

\[
\|(1-P_{\le L})g\|_{L^2}^2
\le [1+(L+1)(L+2)]^{-s}\|g\|_{L^2H^s}^2.
\]
Choose \(L\) large and then pass to the finite-mode limit.

## Sharpness at s=0

The strict condition \(s>0\) cannot be dropped if the only other hypothesis is convergence of each fixed finite-mode projection. Choose a normalized spherical harmonic \(Y_n\) of degree \(n\), constant in phase time, and set \(a_n=Y_n\), \(a=0\). Then

- \(\|a_n\|_{L^2(I\times S^2)}=\sqrt P\) for every \(n\);
- for every fixed \(L\), \(P_{\le L}a_n=0\) once \(n>L\), so every finite projection converges strongly to zero;
- nevertheless \(a_n\not\to0\) strongly in L2.

Thus boundedness in L2 (the s=0 case) plus fixed-mode convergence does not prevent energy escape to arbitrarily high angular frequencies. Any argument passing the quadratic pressure monopole through spectral limits needs a genuinely positive angular regularity bound, or a different uniform-integrability/tail-tightness hypothesis.

## Consequence for the pressure monopole

For a degree -1 divergence-free leading field, the homogeneous pressure monopole is the quadratic functional

\[
b_0(t)=-\frac1{8\pi}\int_{S^2}|a_T(t,\omega)|^2d\omega.
\]

The strong L2 conclusion for any \(s>0\) implies convergence of its phase integral by

\[
\left|\int_I\!\int_{S^2}(|a_{n,T}|^2-|a_T|^2)\right|
\le \|a_{n,T}-a_T\|_2(\|a_{n,T}\|_2+\|a_T\|_2).
\]

The threshold is therefore not specifically H1: any positive angular Sobolev exponent suffices. H1 is a convenient certificate-level sufficient condition, not a mathematically minimal one.

## Relevance and limitations

This sharpens the certificate audit. If a proposed DSS approximation supplies only an L2 angular bound and convergence of low modes, the monopole cannot yet be passed to the limit. A uniform H^s bound for any s>0 is enough. Alternatively, a direct uniform high-mode tail estimate can replace Sobolev regularity.

The public certificate/profile data remain unavailable. This theorem does not establish that the candidate satisfies any positive angular regularity bound, does not match the homogeneous particular pressure to the canonical whole-space Riesz pressure, and does not prove or refute the claimed blow-up construction.

## Exact regression

Run `python3 -B research/check_dss_fractional_angular_compactness_sharp_threshold_20261207.py`. The checker verifies the spectral tail exponent for integer s=1,2 on exact rational finite harmonic arrays and the s=0 escaping-mode counterexample. The infinite-dimensional theorem is proved above; the finite regression is only an arithmetic consistency check.
