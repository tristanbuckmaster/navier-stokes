# NS-68 — Infinite homogeneous expansions: parity gap and a sufficient no-log pressure criterion

**Date:** 2026-12-07 UTC  
**Parent:** NS-67 all-orders homogeneous pressure-resonance exclusion  
**Classification:** conditional analytic extension of an algebraic lemma; not a Navier–Stokes profile or blow-up construction.

## Purpose

NS-67 treats finite sums of homogeneous fields. A formal DSS or asymptotic profile may instead have an infinite homogeneous expansion. The finite-sum parity argument extends only after convergence and termwise differentiation are justified. This note records a sufficient, deliberately strong convergence hypothesis and isolates the uniform spectral gap that prevents logarithmic radial pressure terms.

## Angular Poisson operator

For an integer \(n\ge2\), define
\[
\mathcal L_n=-\Delta_{\mathbb S^2}-n(n-1).
\]
On a spherical harmonic of degree \(L\), its eigenvalue is
\[
\mu_{n,L}=L(L+1)-n(n-1).
\]
The zero eigenvalue occurs at \(L=n-1\). If the source has inversion parity \((-1)^n\), only degrees \(L\equiv n\pmod 2\) occur. Thus \(L=n-1\) is excluded.

For every nonnegative integer \(L\equiv n\pmod2\),
\[
|\mu_{n,L}|\ge 2(n-1).
\]
Indeed, for \(L\le n-2\), the closest admissible degree is \(n-2\), where \(\mu=-2(n-1)\); for \(L\ge n\), the closest is \(n\), where \(\mu=2n\). The eigenvalue is monotone on either side of its real zero. Consequently the inverse on the parity subspace has the sharp \(L^2\) spectral bound
\[
\|\mathcal L_n^{-1}g\|_{L^2(\mathbb S^2)}
\le \frac{1}{2(n-1)}\|g\|_{L^2(\mathbb S^2)}.
\]

More generally, for the inhomogeneous spectral \(H^2\) norm on \(\mathbb S^2\),
\[
\|\mathcal L_n^{-1}g\|_{H^2}
\le n\|g\|_{H^2}
\]
on the parity subspace. Indeed, with \(\lambda=L(L+1)\) and \(N=n(n-1)\), the squared-frequency weight ratio is \((1+\lambda)/|\lambda-N|\). If \(\lambda<N\), this is at most \((1+N)/(2(n-1))\le n\); if \(\lambda>N\), it is at most \(1+(1+N)/(2n)\le n\). These two cases cover every admissible degree. Since \(H^2(\mathbb S^2)\hookrightarrow C^0(\mathbb S^2)\), this gives a pointwise bound for the angular pressure coefficient once \(g\in H^2\).

## Infinite-series criterion

Let
\[
U_j(r\omega)=r^{-j}a_j(\omega),\qquad j\ge1,
\]
where \(a_j\in C^\infty(\mathbb S^2;\mathbb R^3)\),
\[
a_j(-\omega)=(-1)^j a_j(\omega),\qquad
\operatorname{div}U_j=0.
\]
Fix \(R_0>1\). Assume the strong summability condition
\[
\sum_{j\ge1}(1+j)^8R_0^{-j}\|a_j\|_{H^6(\mathbb S^2)}<\infty.
\tag{H}
\]
Then \(u=\sum_jU_j\) and its spatial derivatives through order two converge uniformly on every exterior region \(r\ge R_0\), and the quadratic source
\[
S=\partial_a\partial_b(u_au_b)
\]
is the locally uniform sum of its ordered homogeneous cross-sources \(S_{jk}\).

For each pair \(j,k\), put \(n=j+k\). The angular coefficient \(g_{jk}\) in
\[
S_{jk}(r,\omega)=r^{-n-2}g_{jk}(\omega)
\]
has parity \((-1)^n\). Hence its \(L=n-1\) spherical-harmonic component vanishes. The angular equation
\[
\mathcal L_n b_{jk}=g_{jk}
\]
therefore has a unique solution in the same parity subspace with zero component in the forbidden degree. The corresponding pressure term
\[
p_{jk}(r,\omega)=r^{-n}b_{jk}(\omega)
\]
solves \(-\Delta p_{jk}=S_{jk}\) and contains no \(r^{-n}\log r\) term.

More explicitly, the angular expression for the two Cartesian derivatives gives
\[
\|g_{jk}\|_{H^2(\mathbb S^2)}
\le C(1+j+k)^2
\|a_j\|_{H^4(\mathbb S^2)}\|a_k\|_{H^4(\mathbb S^2)}.
\]
The preceding \(H^2\) multiplier bound therefore yields
\[
\|b_{jk}\|_{H^2}
\le C(1+j+k)^3\|a_j\|_{H^6}\|a_k\|_{H^6}.
\]
The Sobolev embedding \(H^2(\mathbb S^2)\hookrightarrow C^0\), together with (H), makes
\[
\sum_{j,k\ge1}R_0^{-(j+k)}\|b_{jk}\|_{C^0}<\infty.
\]
Thus the pressure series converges absolutely and uniformly for \(r\ge R_0\), and termwise application of the Laplacian is justified locally after the analogous derivative estimate (or on \(r\ge R_0+\varepsilon\) by the extra radial decay). The power \(8\) in (H) is a convenient sufficient buffer, not an optimized threshold. The pressure is fixed by excluding additional harmonic terms; boundary/gauge choices remain separate.

## Proof obligations and limits

1. The parity rule is exact and profile-independent.
2. The spectral gap \(2(n-1)\) is exact and sharp on the parity subspace.
3. Hypothesis (H) is intentionally stronger than finite energy; it supplies convergence and derivative interchange rather than being inferred from an energy bound.
4. This proves absence of the specified homogeneous logarithmic resonances for this convergent expansion. It does not prove that a DSS profile has such an expansion or satisfies (H).
5. It does not solve the momentum equation, produce a smooth core, match an exterior tail to finite-energy data, or establish blow-up.
6. Other pressure contributions, including an independently chosen harmonic field and boundary matching, must still be treated.

## Exact regression

`python3 -B research/test_ns68_infinite_parity_gap.py`

checks the integer spectral-gap inequality over a large grid and checks the nearest admissible modes where equality is attained. The regression is algebraic; it does not numerically validate the functional-analytic convergence assertion.

