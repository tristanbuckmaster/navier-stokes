# DSS recurrence defect: mean/fluctuation decomposition

**Date:** 2026-12-06  
**Status:** conditional lemma for a smooth fixed-cell periodic pullback only. Not profile existence or a blow-up theorem.  
**Parent:** `DSS_MEAN_FREE_SPECTRAL_GAP_RECURRENCE_20261206.md`.

Let $q(s,z)$ be a smooth divergence-free solution on the unit three-torus:
$$
q_s+\frac12q+\ell^{-1}(q\cdot\nabla)q
=-\ell^{-1}\nabla\pi+\nu\ell^{-2}\Delta q,
\qquad \ell(s)=Le^{s/2},\quad L,\nu>0.
$$
Write $m(s)=\int_{\mathbb T^3}q(s,z)\,dz$ and $v=q-m$. Periodicity and incompressibility imply
$$
m'+\frac12m=0,\qquad m(s+T)=e^{-T/2}m(s).
$$
The fluctuation $v$ is mean-free. Its energy identity and the unit-torus Poincare inequality (Fourier convention $e^{2\pi i n\cdot z}$) give
$$
\|v(s+T)\|_2\le\beta(s,T)\|v(s)\|_2,
\quad
\beta=\exp[-T/2-\kappa(s)(1-e^{-T})],
\quad
\kappa(s)=4\pi^2\nu L^{-2}e^{-s}.
$$
Indeed, $d\|v\|_2^2/ds+[1+8\pi^2\nu L^{-2}e^{-s}]\|v\|_2^2\le0$.

Let $U$ be an L2-isometry induced by a torus isometry and its orthogonal vector action. It preserves constants and the mean-free subspace. For the recurrence defect
$$
D_T(s)=\|q(s+T)-Uq(s)\|_2,
$$
orthogonality of constants and mean-free fields yields the exact decomposition
$$
D_T^2=|e^{-T/2}m-Um|^2+\|v(s+T)-Uv(s)\|_2^2.
$$
Reverse triangle therefore gives
$$
\boxed{D_T^2\ge(1-e^{-T/2})^2|m|^2+(1-\beta)^2\|v\|_2^2.}
$$
This retains separate recurrence defects instead of applying one undifferentiated estimate to the whole field.

If $A\in O(3)$ is the action of $U$ on constant vectors, keep the exact mean term:
$$
|e^{-T/2}m-Am|^2=(1+e^{-T})|m|^2-2e^{-T/2}\langle m,Am\rangle.
$$
On a two-dimensional rotation plane of angle $\theta$, the exact factor is
$$
\sqrt{1+e^{-T}-2e^{-T/2}\cos\theta}.
$$
This can be strictly stronger than the generic $1-e^{-T/2}$ bound when the rotation has no invariant vector in the relevant subspace.

Certificate-friendly rational bounds follow from $e^{-x}\le(1+x)^{-1}$ and $1-e^{-T}\ge T/(T+1)$:
$$
1-e^{-T/2}\ge\frac{T}{T+2},\qquad
1-\beta\ge1-\frac1{(1+T/2)(1+\kappa(s)T/(T+1))}.
$$
The fluctuation factor is strictly larger than $T/(T+2)$ for $\kappa(s)>0$. Substitution in the boxed inequality gives a componentwise rational recurrence lower bound.

**Limits.** This does not show that an $\mathbb R^3$ DSS profile pulls back to a fixed periodic torus; it does not justify an expanding similarity lattice; and the spectral-gap gain vanishes as $s\to\infty$. It is not a contradiction to the Alpöge–Buckmaster construction. Application requires an explicit domain/pullback, mean, torus action, and recurrence norm for the actual candidate profile.
