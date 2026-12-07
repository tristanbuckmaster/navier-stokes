# NS-102 — Covariant vector spherical harmonics under axial rotation

Date: 2026-12-07
Evidence: R1 representation-theoretic identity with finite-mode numerical regression.
Scope: exact covariance of the standard vector spherical-harmonic families; no DSS profile or Navier–Stokes blow-up claim.

## Statement

Let \(R_\phi\) be rotation about the third axis and define the covariant action on vector fields over \(S^2\) by
\[
(\mathcal U_\phi F)(\omega)=R_\phi F(R_{-\phi}\omega).
\]
For scalar spherical harmonics with convention
\[
Y_\ell^m(\theta,\varphi)=P_\ell^m(\cos\theta)e^{im\varphi}
\]
(up to a normalization independent of \(\varphi\)), define
\[
\mathbf Y_{\ell m}^{r}=Y_\ell^m\omega,\quad
\mathbf Y_{\ell m}^{e}=\nabla_{S^2}Y_\ell^m,\quad
\mathbf Y_{\ell m}^{o}=\omega\times\nabla_{S^2}Y_\ell^m.
\]
For every admissible index, each nonzero family satisfies
\[
\mathcal U_\phi\mathbf Y_{\ell m}^{a}
=e^{-im\phi}\mathbf Y_{\ell m}^{a},
\qquad a\in\{r,e,o\}.
\]
Thus the covariant vector action introduces no additional spin shift.

## Proof

The radial identity follows from \(R_\phi R_{-\phi}\omega=\omega\) and
\(Y_\ell^m(R_{-\phi}\omega)=e^{-im\phi}Y_\ell^m(\omega)\).

For the gradient, rotations are isometries of the sphere and their differentials transport the spherical gradient:
\[
R_\phi[(\nabla_{S^2}Y)(R_{-\phi}\omega)]
=\nabla_{S^2}(Y\circ R_{-\phi})(\omega)
=e^{-im\phi}\nabla_{S^2}Y(\omega).
\]
Rotations preserve the Euclidean cross product, so the same identity holds for
\(\omega\times\nabla_{S^2}Y\).

The divergence-free constraint is equivariant under rotations. Any subspace defined by rotationally equivariant linear constraints is invariant under \(\mathcal U_\phi\); restriction to such an invariant subspace cannot change the eigencharacter of a vector already in that subspace. In a radial/poloidal decomposition, incompressibility couples radial coefficients but does not alter the azimuthal character.

## Floquet consequence

With \(\rho=\phi/(2\pi)\) and similarity-time period \(P\), the twisted frequencies are
\[
\lambda_{n,m}=\frac{2\pi}{P}(n-m\rho),\qquad n\in\mathbb Z.
\]
For reduced rational \(\rho=p/q\), the smallest nonzero angular phase is \(1/q\), attained by an azimuthal index \(m_0\) satisfying \(m_0p\equiv\pm1\pmod q\). In general the minimizer is not \(m=1\). For irrational \(\rho\), Dirichlet approximation yields nonzero phases arbitrarily close to zero as \(|m|\to\infty\). Exact fixed modes require separate compatibility/gauge conditions.

## Validation and limitations

The companion pure-Python regression evaluates the radial, poloidal and toroidal covariant actions for all \(-\ell\le m\le\ell\le8\), several polar/azimuthal points and several rotation angles. It uses the associated-Legendre recurrence and derivative identity, not a discretized spherical grid.

This validates finite-mode covariance numerically; the proof above is the analytic argument. The result does not identify the monodromy angle of a particular Navier–Stokes profile, prove any source-to-receiver estimate, establish a profile, or imply blow-up. The PDE source/receiver and profile-existence obligations remain open.
