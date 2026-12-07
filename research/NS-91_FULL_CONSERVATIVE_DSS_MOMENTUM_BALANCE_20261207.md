# NS-91 — Full conservative DSS momentum balance for the degree-minus-three tail

**Date:** 2026-12-07
**Branch:** `research/NS-91-full-conservative-dss-momentum-balance-20261207`
**Status:** Exact annular identity derived; algebraic regression test specified. This is a compatibility result, not a blowup theorem.

## Objective

Close the gap between the isolated degree-(-3) velocity-defect calculation (NS-70) and the complete conservative similarity-momentum equation. Determine whether a nonconstant log-periodic degree-one radial moment is forbidden, or whether the leading nonlinear, pressure, viscous, and similarity-time fluxes balance it.

## Scope and assumptions

Work with the unforced backward-similarity equation
[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
+\nabla\cdot(W\otimes W)+\nabla P-\nu\Delta W=0,
\qquad \nabla\cdot W=0.
]
Let (0<a<R), (A_{a,R}=\{y:a<|y|<R\}), and (\omega=y/|y|). All identities are vector-valued.

This note addresses the phase-locked logarithmic tail class used in NS-70/NS-72. A relative-periodic rotating profile must be written in a co-rotating frame, with its rotation generator included in the annular identity.

## 1. Exact annular conservative identity

Define
[
M(s;a,R)=\int_{A_{a,R}}W(s,y)\,dy,
\qquad
S(r)=\int_{\partial B_r}W\,dS,
]
and
[
\Phi(r)=\int_{\partial B_r}
\left[(W\cdot\omega)W+P\omega-\nu\partial_rW\right]dS.
]
Integrating the profile equation over (A_{a,R}), using
[
\int_{A_{a,R}}y\cdot\nabla W\,dy
=R S(R)-a S(a)-3M,
]
and applying the divergence theorem to convection, pressure and viscosity gives
[
\boxed{
\partial_sM-M+\frac R2S(R)-\frac a2S(a)
+\Phi(R)-\Phi(a)=0.
}
\tag{1}
]
No asymptotic or periodicity assumption is used in (1).

## 2. Solenoidal degree-minus-three tail

Let
[
E(s,y)=r^{-3}C(s,\xi,\omega),
\qquad \xi=\log r-\frac{s}{2},
\qquad r=|y|.
]
Write (C=c_r\omega+C_T), with (C_T\cdot\omega=0), and set
[
b(s,\xi)=\int_{\mathbb S^2}C(s,\xi,\omega)\,d\omega,
\qquad
c(s,\xi)=\int_{\mathbb S^2}\omega(C\cdot\omega)\,d\omega.
]
The divergence equation is
[
\partial_\xi c_r-c_r+\operatorname{div}_{\mathbb S^2}C_T=0.
]
Multiplying by (\omega_j), integrating on the sphere, and using
(\nabla_{\mathbb S^2}\omega_j=e_j-\omega_j\omega) gives the vector identity
[
\boxed{b=\partial_\xi c.}
\tag{2}
]
Consequently,
[
M_E(s;a,R)=\int_{A_{a,R}}E\,dy
=c(s,\xi_R)-c(s,\xi_a),
\tag{3}
]
where (\xi_r=\log r-s/2). Also,
[
\frac r2\int_{\partial B_r}E\,dS
=\frac12 b(s,\xi_r).
\tag{4}
]
Differentiating (3) at fixed (a,R) and combining with (4) yields
[
\partial_sM_E+\frac R2S_E(R)-\frac a2S_E(a)
=\int_{\xi_a}^{\xi_R}\partial_s b(s,\xi)\,d\xi.
\tag{5}
]
Thus the full linear similarity contribution of (E) is
[
\partial_sM_E-M_E+\frac R2S_E(R)-\frac a2S_E(a)
=\int_{A_{a,R}}r^{-3}(\partial_s C-C)\,dy.
\tag{6}
]
Equivalently, the similarity generator
(L=\partial_s+\frac12+\frac12y\cdot\nabla) obeys
[
L(E)=r^{-3}(\partial_s C-C).
\tag{7}
]
For (C) independent of explicit (s), (6) reduces to
(-M_E=-[c(\xi_R)-c(\xi_a)]).

## 3. Leading residual flux cancels the tail moment

Let
[
W_0=r^{-1}G(\xi,\omega),\qquad P_0=r^{-2}H(\xi,\omega),
]
and define its conservative momentum residual
[
R_0=\nabla\cdot(W_0\otimes W_0)+\nabla P_0-\nu\Delta W_0.
]
Suppose the degree-(-3) correction is the one required by the order-(r^{-3}) profile equation:
[
R_0=-L(E)=r^{-3}(C-\partial_sC).
\tag{8}
]
Define the leading boundary flux
[
\Phi_0(r)=\int_{\partial B_r}
\left[(W_0\cdot\omega)W_0+P_0\omega-\nu\partial_rW_0\right]dS.
]
The divergence theorem and (8) give
[
\Phi_0(R)-\Phi_0(a)
=\int_{A_{a,R}}R_0\,dy
=-\int_{A_{a,R}}L(E)\,dy.
\tag{9}
]
Equation (9) cancels the degree-(-3) linear contribution (6) exactly in the full annular identity (1).

In the (s)-independent phase-locked case, (9) becomes
[
\boxed{
\Phi_0(R)-\Phi_0(a)=c(\xi_R)-c(\xi_a).
}
\tag{10}
]
Therefore the nonconstant Fourier modes of the leading boundary flux agree with those of the degree-one radial moment:
[
\widehat{\Phi_0}(n)=\widehat c(n),\qquad n\ne0.
\tag{11}
]
A nonconstant (c) is compatible with the full conservative balance; it is carried by the leading residual flux.

## 4. Fourier cross-check against NS-72

For the (s)-independent leading pair, let
[
g=G\cdot\omega,\qquad G_T=G-g\omega,
]
[
\mathcal N_G=g(\partial_\xi-1)G+G_T\cdot\nabla_{\mathbb S^2}G,
]
[
M_G=\int_{\mathbb S^2}\omega(G\cdot\omega)\,d\omega,
\quad
N_G=\int_{\mathbb S^2}\omega(\mathcal N_G\cdot\omega)\,d\omega,
\quad
H_1=\int_{\mathbb S^2}H\omega\,d\omega.
]
The identities
[
\Delta W_0=r^{-3}\left[(\partial_\xi^2-\partial_\xi)G+
\Delta_{\mathbb S^2}^{\rm cart}G\right],
\qquad
\int_{\mathbb S^2}\omega\cdot
\Delta_{\mathbb S^2}^{\rm cart}G\,d\omega=-2M_G
]
give
[
c_C=N_G+H_1'-2H_1-\nu(M_G''-M_G'-2M_G).
]
For Fourier frequency (\kappa_n=2\pi n/S),
[
\boxed{
\widehat c_C(n)=
\nu(\kappa_n^2+i\kappa_n+2)\widehat M_G(n)
+\widehat N_G(n)
+(i\kappa_n-2)\widehat H_1(n).
}
\tag{12}
]
This recovers the degree-one coefficient formula used in NS-72. Equation (11) supplies an independent boundary-flux check for the same nonzero modes.

## 5. Why the isolated defect is not a no-go theorem

The isolated NS-70 quantity is
[
D_R(E)=M_E-\frac R2S_E(R)
=c(\xi_R)-c(\xi_a)-\frac12\partial_\xi c(\xi_R).
\tag{13}
]
For a nonzero Fourier mode (c(\xi)=A e^{i\kappa\xi}), its outer-radius coefficient is
[
\left(1-\frac{i\kappa}{2}\right)A e^{i\kappa\xi_R},
]
which does not converge as (R\to\infty). But the complete identity also contains the similarity-time derivative and the leading flux. Equations (5)–(10) show exactly how those terms cancel.

Therefore the nonconvergence of (13) alone cannot exclude a DSS profile. A genuine obstruction would require a separate candidate-specific estimate proving that the remaining leading flux has no matching nonconstant modes. No such estimate has been established here.

## 6. Remainder bookkeeping

If
[
W=W_0+E+\mathcal R,quad
\mathcal R=O(r^{-3-\delta}),quad
\nabla\mathcal R=O(r^{-4-\delta}),
]
and the pressure remainder after the leading global dipole is (O(r^{-4})), then the outer boundary corrections from (W_0E), (E^2), (\partial_rE), and the pressure remainder are respectively (O(R^{-2})), (O(R^{-4})), (O(R^{-2})), and (O(R^{-2})). Terms involving (\mathcal R) are smaller by (R^{-\delta}) under the corresponding product bounds.

These estimates explain why the leading (O(1)) flux in (9) cannot be discarded. They are conditional bookkeeping estimates; they do not certify the candidate profile's actual remainder.

## 7. Research consequences and next gates

1. Do not use convergence of the isolated NS-70 velocity defect as a necessary condition for the full profile.
2. For the actual numerical profile, compute both (c_C) from the residual and (\Phi_0) from the boundary flux; verify (11) with outward-rounded interval bounds.
3. Include the explicit-(s) term in (6) for time-periodic coefficients.
4. Include the rotation generator when working in a co-rotating DSS frame.
5. Prove candidate-specific (O(R^{-2})) flux remainder bounds, including the global pressure dipole and exterior tail.
6. Keep the certificate-to-profile and profile-to-blowup theorems as separate proof obligations.

**Conclusion:** this result closes an algebraic gap in the momentum-defect analysis. It neither constructs the exact profile nor proves finite-time blowup. It identifies the complete flux identity that a future certificate audit must verify.


## 8. Relative-periodic rotation and the 19-fold symmetry

In the original (non-rotating) frame, identity (1) remains exact for a relative-periodic profile; the coefficient fields simply obey a twisted monodromy. If
[
C(\xi+S,\omega)=R C(\xi,R^{-1}\omega),
]
then a change of variables on the sphere gives
[
c(\xi+S)=R c(\xi).
]
If the exact profile retains an (m\)-fold rotational symmetry about the same axis as (R), with (m\ge2), the vector (c) must lie on that axis. The monodromy rotation fixes this axial vector, so (c) is strictly (S)-periodic even when the full profile is only relative-periodic. For the proposed 19-fold symmetry, this reduces the degree-one vector moment to its axial component, provided the exact construction preserves that symmetry.

Alternatively, in a co-rotating frame with skew generator (J y=e_3\times y) and angular speed (\Omega), the equation gains
[
\mathcal R_\Omega W=-\Omega(Jy\cdot\nabla)W+\Omega JW.
]
Because (Jy) is tangent to every sphere and divergence-free,
[
\int_{A_{a,R}}(Jy\cdot\nabla)W\,dy=0.
]
The annular identity becomes
[
\partial_sM+\Omega JM-M+\frac R2S(R)-\frac a2S(a)
+\Phi(R)-\Phi(a)=0.
]
The correction residual must then cancel the full generator (L+\mathcal R_\Omega). Do not apply the non-rotating Fourier formula (12) to a co-rotating representation without adding this term.

## 9. Candidate-specific certificate check

For the non-rotating phase-locked reduction, independently compute
[
\mathcal E_n=
\widehat{\Phi_0}(n)-
\left[
\nu(\kappa_n^2+i\kappa_n+2)\widehat M_G(n)
+\widehat N_G(n)
+(i\kappa_n-2)\widehat H_1(n)
\right].
]
The exact identity requires (\mathcal E_n=0) for every nonzero Fourier mode. For the relative-periodic candidate, perform the corresponding axial or Floquet-projected check, retaining the rotation convention.

The numerical certificate should bound every component of (\mathcal E_n) with outward-rounded intervals, and include truncation, quadrature, differentiation, and exterior-tail errors. This is an independent consistency check, not a replacement for the certificate-to-profile fixed-point proof.


### Period convention for the Fourier check

In (12), (S) means the actual period in the logarithmic radial phase (\xi), not automatically the period of the similarity-time variable (s). If the DSS time period is (S_s), then (\xi=\log r-s/2) shifts by (S_s/2) over one time period. The radial monodromy length is therefore (S_s/2), subject to any smaller period induced by the symmetry. Derive the exact monodromy from the paper's convention before setting (\kappa_n=2\pi n/S); do not assume the reported approximate period (0.36) is both periods.
