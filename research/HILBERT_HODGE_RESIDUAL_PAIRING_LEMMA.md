# Hilbert-space formulation of the Hodge-projected residual pairing

## Theorem

Let $D=\mathbb R^3$ or $\mathbb T^3$, and let $W\in L^2(0,P;H^2(D;\mathbb R^3))$
satisfy $\nabla\cdot W=0$. Set $\Omega=\nabla\times W$. For any
$F\in L^2(0,P;L^2(D;\mathbb R^3))$, define the distributional residual
$\rho=\nabla\times F\in L^2(0,P;H^{-1}(D))$. Then
$$
\boxed{
\int_0^P\langle\Omega,\rho\rangle_{H^1,H^{-1}}\,dt
=
\int_0^P\int_D(-\Delta W)\cdot\mathbb PF\,dx\,dt.
}
$$
Here $\mathbb P$ is the $L^2$ Leray/Helmholtz orthogonal projection. Consequently,
$$
\left|\int_0^P\langle\Omega,\rho\rangle\,dt\right|
\leq
\|\nabla\Omega\|_{L^2_{t,x}}\,
\|\mathbb PF\|_{L^2_{t,x}}.
$$

## Proof

Since $W\in H^2$ and is divergence-free,
$\Omega\in H^1$, $\nabla\cdot\Omega=0$, and
$$
\nabla\times\Omega
=\nabla\times(\nabla\times W)
=\nabla(\nabla\cdot W)-\Delta W
=-\Delta W\in L^2.
$$
The distributional curl adjoint identity, first on smooth test fields and
then by density in the $H^1$ / $H^{-1}$ duality, gives
$$
\langle\Omega,\nabla\times F\rangle
=\int_D(\nabla\times\Omega)\cdot F\,dx.
$$
The vector field $\nabla\times\Omega=-\Delta W$ is divergence-free.
By the defining orthogonality of the Leray projection,
$$
\int_D(\nabla\times\Omega)\cdot F
=\int_D(\nabla\times\Omega)\cdot\mathbb PF.
$$
Finally, the div-curl identity on $\mathbb R^3$ (for $H^1$ fields) and
on the torus gives
$$
\|\nabla\times\Omega\|_2^2+\|\nabla\cdot\Omega\|_2^2
=\|\nabla\Omega\|_2^2.
$$
Since $\nabla\cdot\Omega=0$, this yields
$\|\nabla\times\Omega\|_2=\|\nabla\Omega\|_2$.
Cauchy--Schwarz in space-time proves the bound.

## Periodic mean and domain qualifications

On $\mathbb T^3$, $\mathbb PF$ retains the harmonic constant mode of $F$.
The pairing above is nevertheless insensitive to it because
$\int_{\mathbb T^3}\nabla\times\Omega\,dx=0$. Thus no zero-mean
assumption on $F$ is needed for this pairing theorem. By contrast, the
separate norm identity
$\|\mathbb PF\|_2=\|\nabla\times F\|_{\dot H^{-1}}$
does require the periodic mean correction or a zero-mean hypothesis,
as documented in the companion Fourier audit.

On $\mathbb R^3$, the stated $L^2$ hypotheses exclude constant harmonic
fields. No boundary-domain version is asserted: bounded domains require
boundary conditions and the corresponding Helmholtz projection to be
specified before the integration-by-parts step is valid.

## Relevance and evidence boundary

This supplies a precise function-space statement for the pressure-free
residual estimate used in approximate self-similar profile audits. It
allows the residual curl to be interpreted in $H^{-1}$ while the
Leray-projected velocity residual is measured in $L^2$.

It is an a-posteriori estimate for a given $W,F$. It does not construct
a profile, certify an approximate profile, prove the stability bridge,
or establish finite-time blow-up.
