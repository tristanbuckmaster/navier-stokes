# NS-69 — Sharp same-space inverse bound and reduced infinite-series summability

**Date:** 2026-12-07 UTC  
**Parent:** NS-68 infinite homogeneous pressure parity gap  
**Classification:** proved spectral refinement and conditional convergence improvement; not a Navier–Stokes profile or blow-up construction.

## 1. Correction to the inverse estimate

For n >= 2, let
\[
\mathcal L_n=-\Delta_{\mathbb S^2}-n(n-1)
\]
restricted to spherical harmonics with inversion parity (-1)^n. Its eigenvalues are
\[
\mu_{n,L}=L(L+1)-n(n-1),\qquad L\equiv n\pmod 2.
\]
The resonance L=n-1 is excluded, and the sharp gap is
\[
\inf_{L\equiv n\ (2)}|\mu_{n,L}|=2(n-1),
\]
attained at L=n-2. Since every spectral Sobolev norm H^s has the same diagonal weights on the input and output, those weights cancel in the operator norm. Consequently, for every s >= 0,
\[
\boxed{
\|\mathcal L_n^{-1}\|_{H^s_{\rm parity}\to H^s_{\rm parity}}
\leq [2(n-1)]^{-1}.
}
\]
The constant is sharp, by the degree L=n-2 eigenspace.

The factor-n estimate in NS-68 is not needed for the same-space map H^2 to H^2. The ratio (1+L(L+1))/|mu| used there instead estimates the different map L^2 to H^2; it remains a valid, weaker bound for that map.

## 2. Improved pressure coefficient estimate

Retain the NS-68 source estimate
\[
\|g_{jk}\|_{H^2}
\le C(1+j+k)^2
\|a_j\|_{H^4}\|a_k\|_{H^4}.
\]
For n=j+k >= 2, parity removes L=n-1. Applying the sharp same-space inverse bound gives
\[
\|b_{jk}\|_{H^2}
\le {C(1+n)^2\over 2(n-1)}
\|a_j\|_{H^4}\|a_k\|_{H^4}
\le C'(1+n)\|a_j\|_{H^6}\|a_k\|_{H^6}.
\]
Thus the pressure coefficient loses one power of homogeneity index compared with the NS-68 estimate.

## 3. Weaker sufficient summability condition

Let
\[
A_j=R_0^{-j}\|a_j\|_{H^6},\qquad R_0>1.
\]
A sufficient condition for the exterior velocity and its spatial derivatives through order two to converge uniformly, and for the pressure series to converge absolutely in H^2(S^2), is
\[
\boxed{\sum_{j\ge1}(1+j)^2 A_j<\infty.}
\tag{H2}
\]
Indeed, the two-derivative velocity bound is controlled by the second moment sum. For the pressure,
\[
\sum_{j,k\ge1}R_0^{-(j+k)}\|b_{jk}\|_{H^2}
\le C\sum_{j,k}(1+j+k)A_jA_k<\infty,
\]
which follows already from the first moment, hence from (H2). The source series has the quadratic index factor in the NS-68 estimate and is summable under the second moment. These estimates justify local distributional termwise inversion; pointwise classical regularity of the pressure requires the corresponding higher angular derivative estimates.

NS-68 assumed the stronger eighth-moment condition. (H2) is a sufficient improvement, not an optimal threshold.

## 4. Scope

This only removes the specified homogeneous radial logarithmic pressure resonance for an expansion satisfying (H2). It does not show that a DSS profile has such an expansion, satisfy (H2), solve the momentum equation, match a smooth finite-energy core, or generate blow-up. The source estimate inherited from NS-68 is an explicit analytic dependency and must be checked in any application.

## 5. Exact regression

Run `python3 -B research/test_ns69_sharp_parity_inverse.py`. The test checks the sharp parity gap and the distinct L2-to-H2 and same-Hs multiplier bounds over an integer grid. It does not prove the functional-analytic product estimates or profile existence.

