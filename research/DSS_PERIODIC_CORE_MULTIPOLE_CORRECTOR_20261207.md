# Periodic core-multipole corrector: exact Fourier resolvent

Date: 2026-12-07 UTC
Classification: exact linear/Fourier lemma conditional on a certified periodic pressure moment; not a profile or blow-up theorem.

## 1. Periodic forcing equation

For a time-dependent core moment, the degree-minus-four coefficient solves
[
(\partial_s-\lambda)Z_4(s,\omega)=-P_3(s,\omega),
\qquad \lambda=3/2,
]
with the DSS twisted-period boundary condition. In co-rotating angular coordinates, each angular coefficient is periodic in (s). The unique bounded periodic solution is the forward exponential resolvent
[
Z_4(s)=\int_0^\infty e^{-\lambda t}P_3(s+t)\,dt.
]
The integral converges for bounded periodic (P_3), is periodic, and differentiating under the integral gives (Z_4'-\lambda Z_4=-P_3). Uniqueness follows because a homogeneous solution is (Ce^{\lambda s}), which cannot be periodic for (\lambda>0) unless (C=0).

For a single Fourier mode (P_3(s)=P_c\cos(ns)+P_s\sin(ns)), the scalar resolvent acts on the cosine source as
[
(\partial_s-\lambda)^{-1}(-\cos ns)
=\frac{\lambda\cos(ns)-n\sin(ns)}{\lambda^2+n^2}.
]
The sine mode follows by phase shift. This gives an explicit mode-by-mode certificate target; the operator norm on (L^\infty) is at most (1/\lambda=2/3).

## 2. Incompressibility is preserved

For every (s), if (Q(s,\cdot)) is a degree-two spherical harmonic, then
[
P_3=-3\omega Q+\nabla_{S^2}Q,quad
\omega\cdot P_3=-3Q,quad
\operatorname{div}_{S^2}(P_3)_T=-6Q.
]
Therefore
[
\operatorname{div}(r^{-4}P_3)
=r^{-5}[ -2(-3Q)-6Q]=0.
]
The periodic resolvent is a scalar time convolution and hence preserves this angular solenoidal subspace. Thus the time-dependent corrector remains divergence-free, provided the source at each time is exactly the degree-two multipole source. For twisted DSS, conjugate by the fixed angular rotation over one period; the same statement holds in the co-rotating frame.

## 3. Regression

Run:
```bash
python3 research/check_dss_periodic_core_corrector.py
```
The checker uses exact rational Fourier coefficients for several frequencies and verifies the angular divergence identity.

## 4. Limits and next proof obligation

This resolves the linear periodic ODE and the divergence compatibility of its degree-two source. It does not certify that the actual Navier–Stokes profile has a finite core tensor moment, that the moment is periodic with the required twisted symmetry, or that the canonical pressure remainder has the required order. Those nonlocal pressure and differentiated-tail estimates remain the decisive PDE obligations.
