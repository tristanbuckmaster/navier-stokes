# Compact-core and core-tail pressure dipole cancellation

Date: 2026-12-07
Status: exact conditional moment lemma; no candidate profile or blow-up solution is constructed.

## Statement

Let $C\in C_c^\infty(\mathbb R^3;\mathbb R^3)$ and let $V\in C^2(\mathbb R^3;\mathbb R^3)$ be any smooth field on a neighbourhood of $\operatorname{supp} C$. Define the symmetric compactly supported tensor
\[
T_{ij}=C_iC_j+C_iV_j+V_iC_j
\]
and its double-divergence source $F=\partial_i\partial_jT_{ij}$. Then
\[
\int F\,dx=0,\qquad \int x_kF\,dx=0,
\]
and
\[
\int x_kx_\ell F\,dx=2\int T_{k\ell}\,dx.
\]
Thus the Newtonian pressure solving $-\Delta q=F$ has neither a monopole $r^{-1}Y_0$ nor a dipole $r^{-2}Y_1$ exterior term. Its first possible multipole is quadrupolar, of order $r^{-3}$.

## Proof

Because $C$ is compactly supported, each product $C_iC_j$, $C_iV_j$, and $V_iC_j$ is compactly supported, even though $V$ need not be. Hence $T\in C_c^2$ (take $C,V$ smooth for the classical statement). For every polynomial $\phi$ of degree at most two, integration by parts twice gives
\[
\int \phi F\,dx=\int T_{ij}\partial_i\partial_j\phi\,dx.
\]
For $\phi=1$ and $\phi=x_k$, the Hessian vanishes. For $\phi=x_kx_\ell$, its Hessian is $\delta_{ik}\delta_{j\ell}+\delta_{i\ell}\delta_{jk}$; symmetry of $T$ gives the stated second moment. Taylor expansion of the Newtonian kernel then gives the multipole conclusion.

## Correction to the earlier compact-core note

The core-tail cross tensor is compactly supported: its support is contained in $\operatorname{supp} C$. It therefore has the same exact monopole/dipole cancellation as the core-core tensor. The earlier statement that this cross tensor is not compactly supported was incorrect and is superseded by this note.

The tail-tail tensor $V\otimes V$ remains noncompact and is not covered. For a decomposition $W=C+V$, the full pressure source splits into core-core, core-tail, and tail-tail pieces; only the first two receive the compact-support moment cancellation automatically.

## Limits and application

For a cutoff decomposition of a noncompact profile, the cutoff core is compact, so the result applies to its core and core-tail pieces at each fixed cutoff. It does not bound the tail-tail contribution uniformly as the cutoff radius tends to infinity. Nor does it eliminate cutoff-annulus errors arising when the decomposition itself is changed.

The next application is to compute the tail-tail degree-one source and the cutoff dependence explicitly, then determine whether its coefficient cancels the similarity-drift term in the projected radial equation. No such cancellation is assumed here.

No profile existence, certificate verification, regularity theorem, or finite-time blow-up conclusion follows from this lemma.
