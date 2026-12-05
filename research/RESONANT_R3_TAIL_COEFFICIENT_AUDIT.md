# Conditional uniqueness of the r^-3 tail coefficient for a DSS Navier–Stokes profile

**Status:** conditional asymptotic lemma; not a blowup theorem  
**Research target:** the backward discretely self-similar profile in the unforced 3D Navier–Stokes construction.

## 1. Profile equation and hypotheses

Use similarity variables in which the profile satisfies
[
\partial_s W+\frac12 W+\frac12(y\cdot\nabla)W+(W\cdot\nabla)W
=-\nabla q+\nu\Delta W,\qquad \nabla\cdot W=0.
]

Assume a relative-periodicity relation for some period \(S>0\) and fixed orthogonal map \(Q\in O(3)\):
[
W(s+S,y)=QW(s,Q^T y),\qquad
q(s+S,y)=q(s,Q^T y)+c(s),
]
where the pressure gauge \(c(s)\) is spatially constant.

For the conditional tail calculation, assume uniformly in \(s\) and \(\theta\in S^2\) a differentiable expansion
[
W(s,r\theta)=r^{-1}A(s,\theta)+r^{-3}C(s,\theta)+R_W(s,r,\theta),
]
with
\(\partial_s R_W=o(r^{-3})\), \(\nabla R_W=o(r^{-4})\), and
\(\Delta R_W=o(r^{-5})\). Assume also
[
q(s,r\theta)=r^{-2}P(s,\theta)+R_q(s,r,\theta),
\qquad \nabla R_q=o(r^{-3}).
]
The coefficient \(P\) is denoted by \(P\) here to avoid confusing it with the orthogonal map \(Q\). No logarithmic term is included in this hypothesis.

These are additional asymptotic assumptions. The known pointwise decay estimates \(W=O(r^{-1})\), \(\nabla W=O(r^{-2})\), \(\nabla^2W=O(r^{-3})\) alone do not automatically imply this expansion.

## 2. Leading coefficient is stationary in similarity time

Let \(a(s,y)=r^{-1}A(s,\theta)\). Homogeneity gives
[
(y\cdot\nabla)a=-a.
]
Consequently the linear similarity drift
\(\frac12a+\frac12(y\cdot\nabla)a\) vanishes.

The nonlinear term, pressure gradient and diffusion are all of order \(r^{-3}\). Comparing the \(r^{-1}\) coefficient in the profile equation therefore gives
[
\partial_s A=0.
]
Thus the leading \(r^{-1}\) angular profile is stationary in \(s\), even when the full profile is only relatively periodic.

The divergence constraint at this order is
[
A_r+\operatorname{div}_{S^2}A_T=0,
]
where \(A=A_r\theta+A_T\) is the radial/tangential decomposition.

## 3. The r^-3 coefficient equation

Define the homogeneous extension \(a(y)=r^{-1}A(\theta)\) and
[
\mathcal N_A(\theta)
:=r^3\big((a\cdot\nabla)a\big)(r\theta).
]
This is independent of \(r\), since \(a\) has degree \(-1\).

For a Cartesian component of a homogeneous field,
[
\Delta(r^\lambda f(\theta))
=r^{\lambda-2}\left(\lambda(\lambda+1)f+\Delta_{S^2}^{\rm comp}f\right).
]
At \(\lambda=-1\), the radial coefficient \(\lambda(\lambda+1)\) vanishes. Here \(\Delta_{S^2}^{\rm comp}\) means the scalar spherical Laplacian applied separately to the three Cartesian components; it is not an unspecified vector-Laplacian convention.

The pressure expansion gives
[
-\nabla(r^{-2}P)
=r^{-3}\left(2P\theta-\nabla_{S^2}P\right).
]
The similarity drift on \(r^{-3}C\) is
\(\frac12(1-3)r^{-3}C=-r^{-3}C\).

Comparing the \(r^{-3}\) terms yields
[
(\partial_s-1)C=F_A(s,\theta),
]
where
[
F_A
=2P\theta-\nabla_{S^2}P
+\nu\Delta_{S^2}^{\rm comp}A
-\mathcal N_A.
]
The pressure coefficient \(P\) has deliberately been allowed to depend on \(s\); time-independence should only be used if established from the chosen canonical pressure normalization and its asymptotics.

## 4. Unique relatively periodic solution

The bounded solution of
\((\partial_s-1)C=F_A\) is
[
C_*(s,\theta)
=-\int_0^\infty e^{-\tau}F_A(s+\tau,\theta)\,d\tau.
]
The integral converges whenever \(F_A\) is bounded. Differentiating under the integral and integrating by parts gives
\(\partial_s C_*-C_*=F_A\).

Because \(A\), the pressure coefficient, and the profile transform equivariantly under the fixed orthogonal map, \(F_A\) has the same relative-periodicity. The integral therefore gives a relatively periodic \(C_*\).

If \(C_1,C_2\) are two relatively periodic solutions, their difference is
[
D(s,\theta)=e^sD_0(\theta).
]
Relative periodicity implies
[
e^S D_0(\theta)=Q D_0(Q^T\theta).
]
The action of \(Q\in O(3)\) preserves the angular \(L^2\) norm, so
\(e^S\|D_0\|_2=\|D_0\|_2\). Since \(S>0\), \(D_0=0\).

Hence the r^-3 coefficient is uniquely determined within the bounded relatively periodic class by the leading profile and its pressure coefficient:
[
\boxed{C(s,\theta)=-\int_0^\infty e^{-\tau}F_A(s+\tau,\theta)\,d\tau.}
]
If \(P\) is independent of \(s\), then \(F_A\) is independent of \(s\) and this simplifies to \(C=-F_A\).

This uniqueness argument works for both proper rotations and reflections. The velocity and pressure are polar/scalar fields; if vorticity is used in a companion calculation, it must transform as an axial vector, \(\omega_Q=\det(Q)Q\omega(Q^T y)\).

## 5. Divergence compatibility at order r^-3

For a vector field \(r^\lambda B(\theta)\) in three dimensions,
[
\nabla\cdot(r^\lambda B)
=r^{\lambda-1}\left((\lambda+2)B_r+
\operatorname{div}_{S^2}B_T\right).
]
Thus the \(r^{-3}\) coefficient must satisfy
[
\operatorname{div}_{S^2}C_T-C_r=0.
]
Applying this angular divergence operator to
\((\partial_s-1)C=F_A\) shows that the source must obey the same compatibility condition:
[
\operatorname{div}_{S^2}(F_A)_T-(F_A)_r=0.
]
For an actual divergence-free profile this follows by comparing the divergence of the full profile equation at the corresponding order. It is also a useful independent consistency test for any proposed numerical tail data.

## 6. Logarithmic terms: what can and cannot be concluded

If the pressure expansion has no \(r^{-2}\log r\) term and one tentatively adds
\(r^{-3}\log r\,D(s,\theta)\) to the velocity expansion, the coefficient of \(r^{-3}\log r\) in the profile equation is
[
(\partial_s-1)D=0.
]
Relative periodicity then forces \(D=0\) by the same norm argument. Thus no velocity logarithm is compatible with the stated no-log pressure expansion.

This does **not** by itself rule out logarithmic pressure terms. A complete no-log theorem must use the pressure Poisson equation together with the canonical pressure normalization and the relevant far-field function space to exclude a possible harmonic contribution. That step remains an explicit proof obligation.

## 7. How this helps the blowup programme

If a computer-assisted DSS profile certificate supplies \(A\), \(P\), and a measured or certified \(C\), the identity above gives a strong independent check:
- compare the certified \(C\) with the unique integral resolvent of \(F_A\);
- verify the angular divergence compatibility;
- test whether the pressure normalization is consistent with the claimed tail;
- detect a missing pressure or velocity logarithm;
- avoid incorrectly imposing strict periodicity when the profile is periodic only up to an orthogonal map.

## 8. Limitations and next lemma

This is a conditional asymptotic coefficient theorem, not a construction of \(W\), not a proof that the required expansion exists, and not a finite-time blowup result.

The next substantive task is to determine whether the profile equation plus the actual decay and pressure estimates in the Alpöge–Buckmaster construction imply the required differentiable expansion. If they do not, derive a weaker coefficient identity in weighted distributions or formulate a certificate-level tail test that does not assume a full asymptotic expansion.
