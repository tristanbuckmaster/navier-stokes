# Finite-energy cancellation of the canonical pressure dipole moment

Date: 2026-12-07
Status: rigorous conditional distributional identity; requires weighted integrability to identify the ordinary radial moment. Not a blow-up result.

## Claim

For a divergence-free profile \(W\in L^2(\mathbb R^3)\), the canonical pressure satisfies, distributionally,
\[
\Delta q=-\partial_i\partial_j(W_iW_j).
\]
Set \(F_{ij}=W_iW_j\). Since \(F\in L^1(\mathbb R^3)\), its degree-one pressure-source dipole moment vanishes whenever that moment is defined as an absolutely convergent integral:
\[
\boxed{\int_{\mathbb R^3}x_a\,\Delta q(x)\,dx=0.}
\tag{1}
\]
Here \(x_a=a\cdot x\) for any fixed unit vector \(a\).

## Proof by cutoff

Choose a smooth radial cutoff \(\chi\) with \(\chi=1\) on the unit ball and \(\chi=0\) outside the ball of radius two. Let
\[
\phi_R(x)=x_a\chi(|x|/R).
\]
Its second derivatives vanish for \(|x|<R\) and \(|x|>2R\), and satisfy
\[
|\partial_i\partial_j\phi_R|\le C_\chi/R.
\]
Using the distributional pressure equation,
\[
\langle\Delta q,\phi_R\rangle
=-\int_{\mathbb R^3}F_{ij}\,\partial_i\partial_j\phi_R\,dx,
\]
so
\[
|\langle\Delta q,\phi_R\rangle|
\le \frac{C_\chi}{R}
\int_{R<|x|<2R}|W(x)|^2\,dx
\le \frac{C_\chi}{R}\|W\|_2^2\longrightarrow0.
\]
If \(x_a\Delta q\in L^1\), dominated convergence gives
\[
\langle\Delta q,\phi_R\rangle
\longrightarrow\int x_a\Delta q\,dx,
\]
which proves (1).

If the degree-one coefficient is \(h_1(r)(a\cdot\omega)\) and its radial moment is absolutely convergent, then
\[
\int x_a\Delta q\,dx
=\frac{4\pi}{3}\int_0^\infty r^3h_1(r)\,dr.
\]
Consequently the Green moment \(M_3\) from the preceding note is zero.

## Consequence for the l=1 Green formula

Under the additional hypotheses needed for the Green representation and absolute moment convergence, the canonical pressure cannot supply a nonzero compact-source dipole coefficient \(q_1\sim c r^{-2}\), nor the corresponding \(q_1'\sim -2c r^{-3}\) term. The generic Green formula remains correct, but its moment parameter is constrained to \(M_3=0\) for this double-divergence source.

This does **not** imply that \(q_1'\) is rapidly decaying. If \(h_1\) is not weighted-integrable, the ordinary moment may not exist; even when it does, the tail term
\[
B(r)=\int_r^\infty h_1(s)\,ds
\]
in \(q_1'=(2/3)r^{-3}A-(1/3)B\) still requires a quantitative estimate. Finite energy alone gives \(F\in L^1\), not the pointwise or weighted tail bounds needed to close the Q5/DSS momentum source.

## Research implication

The next pressure task is no longer to assume an arbitrary nonzero \(M_3\). It is to establish the actual weighted source integrability and bound \(B(r)\) from the profile's finite-energy and derivative information. If a claimed profile has an apparent nonzero dipole moment, check whether it arises from a noncanonical harmonic pressure, a boundary term, a failure of weighted integrability, or an inconsistent pressure sign/gauge.

This result is only a pressure-moment cancellation lemma. It does not control the nonlinear coefficient \(n_1\), prove a full source cancellation, construct a profile, or establish blow-up.

Regression: `check_dss_l1_pressure_dipole_cancellation.py` checks the exact angular normalization and the cutoff derivative scaling used in the estimate.
