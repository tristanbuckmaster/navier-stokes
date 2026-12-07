# Degree-one source projection for a homogeneous inverse-radius DSS tail

Date: 2026-12-07
Status: exact conditional angular identity plus a pressure-cancellation example; no candidate profile is assumed to satisfy these hypotheses.

## 1. Tail and divergence constraint

On an exterior region, suppose a leading homogeneous tail has the form
\[
W_{-1}(r,\omega)=r^{-1}(A_r(\omega)\omega+A_T(\omega)),
\qquad A_T\cdot\omega=0.
\]
The divergence equation is
\[
A_r+\operatorname{div}_{S^2}A_T=0.
\]
Assume the canonical pressure has a homogeneous degree -2 component
\[
q_{-2}(r,\omega)=r^{-2}Q(\omega).
\]
This is an angular asymptotic model; lower-order remainders and log-resonant terms must be treated separately before applying it to an actual DSS profile.

## 2. Exact radial nonlinear-plus-pressure coefficient

Since \(\nabla\cdot W_{-1}=0\),
\[
(W_{-1}\cdot\nabla)W_{-1}=\operatorname{div}(W_{-1}\otimes W_{-1}).
\]
In an orthonormal spherical frame, the radial component of the tensor divergence is
\[
(\operatorname{div}(W_{-1}\otimes W_{-1}))_r
=r^{-3}\left[-|A_T|^2+\operatorname{div}_{S^2}(A_rA_T)\right].
\]
The radial pressure gradient is \(\partial_rq_{-2}=-2r^{-3}Q\). Therefore the combined radial source is
\[
F(\omega)=r^3\left[((W_{-1}\cdot\nabla)W_{-1})_r+(\nabla q_{-2})_r\right]
=-|A_T|^2+\operatorname{div}_{S^2}(A_rA_T)-2Q.
\]

Define its degree-one vector coefficient by orthogonal projection onto \(\{c\cdot\omega:c\in\mathbb R^3\}\):
\[
c_1=\frac{3}{4\pi}\int_{S^2}F(\omega)\,\omega\,d\omega.
\]
Using surface integration by parts componentwise and \(\nabla_{S^2}\omega=P_T\),
\[
\int_{S^2}\operatorname{div}_{S^2}(A_rA_T)\,\omega\,d\omega
=-\int_{S^2}A_rA_T\,d\omega,
\]
so
\[
\boxed{c_1=\frac{3}{4\pi}\int_{S^2}
\left[-|A_T|^2\omega-A_rA_T-2Q\omega\right]d\omega.}
\]
This is the exact combined coefficient: nonlinear and pressure pieces cannot be bounded or discarded independently when the target is their degree-one cancellation.

Under the radial mode normalization in `DSS_L1_PERIOD_AVERAGED_PROFILE_SOURCE_IDENTITY_20261207_GPT62.md`, if this coefficient is the full borderline \(r^{-3}\) source and the viscous radial mode is \(o(r^{-3})\), the limiting full-ball defect is
\[
M_\infty=\frac{4\pi}{3}c_1
=\int_{S^2}\left[-|A_T|^2\omega-A_rA_T-2Q\omega\right]d\omega.
\]
Thus the momentum-trace gate is an explicit angular integral involving the canonical pressure coefficient.

## 3. Pressure equation and gauge

The pressure is constrained by
\[
\Delta q_{-2}=-\partial_i\partial_j(W_{-1,i}W_{-1,j}).
\]
Writing \(H(\omega)=r^4\partial_i\partial_j(W_{-1,i}W_{-1,j})\), the angular equation is
\[
(\Delta_{S^2}-2)Q=-H.
\]
The operator has eigenvalues \(-\ell(\ell+1)-2\), so it has no spherical-harmonic kernel. This fixes the homogeneous degree -2 pressure coefficient in this asymptotic class. Any different pressure convention or nonhomogeneous remainder must be recorded explicitly.

## 4. Exact parity cancellation example: rigid rotational tail

Take \(b=e_3\), \(A_r=0\), and \(A_T=b\times\omega\). With \(z=\omega_3\), the canonical pressure coefficient is \(Q=(1-z^2)/2\). Indeed \(H=2(1-2z^2)\) and \((\Delta_{S^2}-2)Q=-H\). The combined radial source is therefore \(F=-2(1-z^2)\), not pointwise zero. It is even under \(\omega\mapsto-\omega\), so \(\int_{S^2}F(\omega)\omega\,d\omega=0\) and the degree-one coefficient vanishes exactly by parity. This is a useful sign/normalization check: a nonzero tangential inverse-radius velocity tail does not by itself force a nonzero degree-one momentum defect, but the cancellation is a projection cancellation rather than pointwise cancellation.

## 5. Proof obligations before applying to the candidate profile

1. Extract \(A_r,A_T\) from the actual leading tail, including any twisted spatial rotation in the DSS period.
2. Derive \(Q\) from the canonical pressure Poisson equation, with the correct gauge and all resonant/logarithmic terms.
3. Prove the lower-order tail contributes \(o(r^{-3})\) to the combined radial source, or compute its contribution as well.
4. Evaluate the angular integral with outward-rounded enclosures if certificate data are used.
5. Keep the viscous radial coefficient separate until its asymptotic order is proved.

This identity is a conditional analytic reduction and an exact parity-cancellation example. It does not establish the candidate profile, its certificate, or Navier–Stokes blow-up.
