# NS-32 — Log-periodic DSS mean-pressure and scalar-source identity

Date: 2026-12-07
Task: NS-32
Base: canonical `main` at 5e993e165e06bdf216da45c887b1d541851df8ea
Evidence: R1 conditional identity; exact-rational algebraic regression only.

## Statement

Let
\[
W(s,r,\theta)=r^{-1}A(\xi,\theta),\qquad
\xi=\log r-\frac{s}{2},
\]
be a smooth leading tail on \((\mathbb R/L\mathbb Z)_\xi\times S^2\), with
\(A=A_r\theta+A_t\), \(A_t\cdot\theta=0\), and leading incompressibility
\[
A_r+\partial_\xi A_r+\operatorname{div}_{S^2}A_t=0. \tag{1}
\]
Assume the leading momentum and pressure equations have the canonical form
\[
(2-\partial_\xi)Q
=-\Delta_S A_r-\partial_{\xi\xi}A_r-\partial_\xi A_r
+A_t\cdot\nabla_S A_r-|A|^2+A_r\partial_\xi A_r, \tag{2}
\]
\[
(\partial_{\xi\xi}-3\partial_\xi+2+\Delta_S)Q=-g. \tag{3}
\]
Here \(p=r^{-2}Q(\xi,\theta)\), and \(g\) is the leading scaled pressure source, equivalently the leading coefficient of
\(r^4\,\partial_iW_j\,\partial_jW_i\) under the stated ansatz and pressure convention.

Then the exact period/sphere mean identities are
\[
\boxed{2\int Q=-\int |A_t|^2,\qquad
       \int g=\int |A_t|^2.} \tag{4}
\]
All integrals in (4) are over one \(\xi\)-period and \(S^2\).

In particular, the scalar (\(\ell=0,n=0\)) pressure coefficient is nonpositive and is strictly negative whenever \(A_t\not\equiv0\). The period-mean scalar pressure source is nonnegative and equals the tangential tail energy. This is a compatibility identity, not a pointwise sign statement for \(g\).

## Proof

Integrate (2) over the periodic cylinder. The \(\xi\)-derivative terms and spherical Laplacian integrate to zero. By integration by parts on the closed sphere and (1),
\[
\begin{aligned}
\int A_t\cdot\nabla_S A_r
&=-\int (\operatorname{div}_S A_t)A_r\\
&=\int(A_r+\partial_\xi A_r)A_r\\
&=\int A_r^2,
\end{aligned}
\]
because \(\int A_r\partial_\xi A_r=0\) by periodicity. Thus the \(+\int A_r^2\) term cancels the radial part of \(-\int|A|^2\), leaving
\(2\int Q=-\int|A_t|^2\).

Integrating (3) over the same cylinder eliminates both \(\xi\)-derivatives and \(\Delta_S Q\), giving \(2\int Q=-\int g\). Combining the two equalities proves (4).

## Fourier resolvent and what this does not say

For \(Q_{n\ell m}e^{i\omega_n\xi}Y_{\ell m}\), \(\omega_n=2\pi n/L\), the pressure multiplier is
\[
\lambda_{\ell,n}=2-\ell(\ell+1)-\omega_n^2-3i\omega_n.
\]
For \(\ell=0\),
\[
|\lambda_{0,n}|^2=(\omega_n^2+1)(\omega_n^2+4)\ge4,
\]
so the scalar pressure resolvent has norm at most \(1/2\). At \(n=0\), (4) fixes the scalar mean exactly:
\[
\langle Q\rangle_{\xi,S^2}
=-\frac{1}{2\,L\,|S^2|}\int_0^L\int_{S^2}|A_t|^2\,d\sigma\,d\xi.
\]
The identity gives no pointwise lower bound on \(Q\), no control of nonzero angular harmonics, and no existence of a profile.

The \(\ell=1\) resonance is separate. Its zero log-frequency compatibility must be established from the actual DSS symmetry; an equal-shift paired-rotation hypothesis can remove all \(\ell=1\) modes, but this is not implied by (4). Do not conflate the scalar mean identity with that representation-theoretic condition.

## Scope and open obligations

- The result is conditional on a smooth periodic leading tail satisfying (1)–(3), including the stated canonical pressure gauge.
- It is an exact mean identity; it does not prove the leading tail exists, is nonzero, or matches a finite-energy core.
- It does not supply the missing Alpöge–Buckmaster certificate or independently verify Appendix B.
- It does not prove a Navier–Stokes blow-up solution.
- The next useful step is to check (4) against the exact pressure/source normalization in the candidate's full profile equations and, if applicable, incorporate the identity into the certificate's scalar pressure compatibility checks.
