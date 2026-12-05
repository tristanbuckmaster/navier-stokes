# Global pressure dipole coefficient from the homogeneous-tail stress flux

**Date:** 2026-12-05  
**Status:** conditional boundary identity for a smooth global profile with differentiable velocity and pressure tails.  
**Extends:** PRESSURE_POISSON_DIPOLE_MATCHING.md.

## 1. Assumptions

Let \(W,q\) be smooth on \(\mathbb R^3\), with
\[
\nabla\cdot W=0,\qquad
-\Delta q=\partial_i\partial_j(W_iW_j).
\]
Assume the far-field velocity has the differentiable homogeneous tail
\[
W(R\theta)=R^{-1}A(\theta)+o(R^{-1}),
\]
with enough derivative control that
\[
R^3\partial_j(W_iW_j)(R\theta)\longrightarrow N_i(\theta)
\]
uniformly on \(\mathbb S^2\). Incompressibility gives
\(\partial_j(W_iW_j)=(W\cdot\nabla)W_i\).

Assume also a differentiable pressure expansion
\[
q(R\theta)=R^{-2}\Pi(\theta)+o(R^{-2}),\qquad
R^3\partial_rq(R\theta)\longrightarrow-2\Pi(\theta),
\]
uniformly on the sphere. Smoothness at the origin ensures that no inner
boundary term appears when integrating over \(B_R\).

These are explicit far-field hypotheses. In particular, the pressure
expansion must be verified; it is not inferred from the velocity bound
alone.

## 2. Two exact first-moment identities

Put \(T_{ij}=W_iW_j\) and
\(g=\partial_i\partial_jT_{ij}=-\Delta q\).

First, integrating the double divergence by parts twice gives
\[
\boxed{
\int_{B_R}y_k g\,dy
=\int_{\partial B_R}
\left(y_k n_i\partial_jT_{ij}-n_jT_{kj}\right)dS.
}
\tag{1}
\]

Second, using \(g=-\Delta q\) and integrating by parts gives
\[
\boxed{
\int_{B_R}y_k(-\Delta q)\,dy
=\int_{\partial B_R}
\left(qn_k-y_k\partial_nq\right)dS.
}
\tag{2}
\]
The left sides of (1) and (2) are identical.

## 3. Evaluate the two boundary limits

For the stress expression (1), use
\[
T_{kj}(R\theta)=R^{-2}A_kA_j+o(R^{-2}),
\quad
\partial_jT_{ij}(R\theta)=R^{-3}N_i+o(R^{-3}).
\]
Since \(y_k=R\theta_k\), \(n=\theta\), and \(dS=R^2d\sigma\),
\[
\lim_{R\to\infty}\int_{\partial B_R}
\left(y_k n_i\partial_jT_{ij}-n_jT_{kj}\right)dS
=
\int_{\mathbb S^2}
\left(\theta_k\theta_iN_i-A_kA_r\right)d\sigma,
\tag{3}
\]
where \(A_r=A\cdot\theta\).

For the pressure expression (2), the assumed pressure asymptotics give
\[
\begin{aligned}
\lim_{R\to\infty}\int_{\partial B_R}
\left(qn_k-y_k\partial_nq\right)dS
&=\int_{\mathbb S^2}\Pi\theta_k\,d\sigma
+2\int_{\mathbb S^2}\Pi\theta_k\,d\sigma\\
&=3\int_{\mathbb S^2}\Pi(\theta)\theta_k\,d\sigma.
\end{aligned}
\tag{4}
\]

Equating (3) and (4) yields the exact matching identity
\[
\boxed{
3\int_{\mathbb S^2}\Pi(\theta)\theta_k\,d\sigma
=
\int_{\mathbb S^2}
\left(\theta_k\theta_iN_i-A_kA_r\right)d\sigma.
}
\tag{5}
\]

## 4. The dipole coefficient is fixed by the tail stress flux

Decompose the angular pressure coefficient as
\[
\Pi(\theta)=\Pi_\perp(\theta)+a\cdot\theta,
\qquad
\Pi_\perp\perp\operatorname{span}\{\theta_1,\theta_2,\theta_3\}.
\]
Using
\[
\int_{\mathbb S^2}\theta_j\theta_k\,d\sigma
=\frac{4\pi}{3}\delta_{jk},
\]
the left side of (5) is \(4\pi a_k\). Hence
\[
\boxed{
a_k=\frac1{4\pi}
\int_{\mathbb S^2}
\left(\theta_k\theta_iN_i-A_kA_r\right)d\sigma.
}
\tag{6}
\]

This fixes the \(l=1\) harmonic ambiguity left by the local angular
pressure equation, without assuming a separate Newtonian multipole
expansion. It does require the global Poisson equation, smoothness at
the origin, and the differentiable pressure and velocity asymptotics
listed above.

The corresponding harmonic pressure term
\(r^{-2}a\cdot\theta\) contributes
\[
\nabla(r^{-2}a\cdot\theta)
=r^{-3}\big(a-3(a\cdot\theta)\theta\big)
\]
to the \(r^{-3}\) profile residual.

## 5. Consequence for the forced \(r^{-3}\) velocity correction

The previous subleading-tail analysis showed that the \(r^{-3}\)
velocity coefficient is uniquely slaved to the leading residual
\[
F_A=-\nu\Delta(r^{-1}A)
+(r^{-1}A\cdot\nabla)(r^{-1}A)+\nabla q_0.
\]
The local angular Poisson equation determines the component of
\(\Pi\) orthogonal to \(l=1\). Formula (6) now determines the remaining
dipole coefficient from the leading velocity stress flux. Thus, under
the stated global asymptotics, all components of the leading pressure
coefficient needed in \(F_A\) are fixed by the leading tail \(A\).

This closes a dependency in the \(r^{-3}\) correction calculation:
the pressure dipole is not a free fitting parameter.

## 6. Scope and limitations

- The identity is conditional on a differentiable \(r^{-1}\) velocity
  tail and a differentiable \(r^{-2}\) pressure expansion.
- The pressure expansion is an independent hypothesis; it must be
  established for the actual profile or certificate.
- Smoothness at the origin is used to eliminate an inner boundary
  contribution.
- If the profile has a singular inner boundary or a different pressure
  normalization, the corresponding inner or normalization term must
  be retained.
- This result fixes a pressure coefficient; it does not construct a
  profile, prove stability, or establish finite-time blow-up.
