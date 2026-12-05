# Riesz-normalized pressure dipole from the far-field velocity

**Date:** 2026-12-05  
**Status:** conditional multipole identity with an explicit nonzero example  
**Purpose:** determine the degree-one harmonic pressure coefficient left free by the local pressure Poisson equation.

## 1. Pressure normalization

Let W be a smooth divergence-free whole-space profile and define
\[
N=(W\cdot\nabla)W,\qquad
S=\partial_iW_j\,\partial_jW_i.
\]
Since div W=0,
\[
N_i=\partial_j(W_jW_i),\qquad
S=\partial_iN_i=\partial_i\partial_j(W_iW_j).
\]
The pressure equation is
\[
\Delta q=-S.
\]
Use the canonical whole-space Riesz normalization
\[
q=\mathcal R_i\mathcal R_j(W_iW_j),
\]
where \(\mathcal R_i\) has Fourier multiplier i xi_i/|xi|. Equivalently,
\[
q(x)=\int_{\mathbb R^3}\frac{S(y)}{4\pi|x-y|}\,dy
\]
when the Newtonian potential is well-defined in the relevant distributional/decay class. Here G(x)=1/(4 pi |x|) satisfies -Delta G=delta.

This normalization fixes harmonic pressure additions. In particular, a degree-one harmonic pressure dipole is not an arbitrary gauge term.

## 2. Far-field assumptions

Assume the differentiated asymptotic conditions
\[
W(r,\theta)=r^{-1}A(\theta)+O(r^{-1-\varepsilon}),
\qquad
\nabla W=\nabla(r^{-1}A)+O(r^{-2-\varepsilon})
\]
for some epsilon>0, with enough uniform angular regularity to justify the boundary limits below. Write
\[
A=f(\theta)\theta+X(\theta),\qquad X\cdot\theta=0,
\qquad f+\operatorname{div}_{S^2}X=0.
\]
These are stronger hypotheses than a pointwise O(r^-1) bound. They imply
\[
N(r,\theta)=r^{-3}N_A(\theta)+O(r^{-3-\varepsilon}),
\quad
S(r,\theta)=r^{-4}S_A(\theta)+O(r^{-4-\varepsilon}),
\]
where N_A=r^3(a dot grad)a and a=r^-1 A.

The exact homogeneous divergence-free annular identity gives Pi_1 S_A=0. Therefore the first moment of the leading r^-4 source vanishes shell-by-shell in the degree-one projection; the faster-decaying remainder has an absolutely convergent first moment. Thus
\[
M_k=\lim_{R\to\infty}\int_{|y|<R} y_k S(y)\,dy
\]
is well-defined under these assumptions.

## 3. Dipole moment from boundary fluxes

Because S=div N, integration by parts on B_R gives
\[
\int_{B_R}y_kS\,dy
=\int_{\partial B_R}y_k\,N\cdot n\,dS-\int_{B_R}N_k\,dy.
\]
The second term is itself a boundary flux:
\[
\int_{B_R}N_k\,dy
=\int_{\partial B_R}W_k(W\cdot n)\,dS.
\]
Using W=r^-1 A+o(r^-1) and N=r^-3 N_A+o(r^-3), the two limits are
\[
\lim_{R\to\infty}\int_{\partial B_R}y_k N\cdot n\,dS
=\int_{S^2}\theta_k(N_A)_r\,d\omega,
\]
\[
\lim_{R\to\infty}\int_{\partial B_R}W_k(W\cdot n)\,dS
=\int_{S^2}A_k f\,d\omega.
\]
Consequently,
\[
\boxed{
M=\int_{S^2}\left[\theta (N_A)_r-fA\right]d\omega.
}
\]

For A=f theta+X, the radial nonlinear coefficient is
\[
(N_A)_r=X\cdot\nabla_{S^2}f-|A|^2.
\]
Using div_S X=-f and integration by parts on S2,
\[
\int_{S^2}\theta_k X\cdot\nabla_{S^2}f\,d\omega
=-\int_{S^2}fX_k\,d\omega
+\int_{S^2}f^2\theta_k\,d\omega.
\]
Substitution yields the simpler exact formula
\[
\boxed{
M=-\int_{S^2}\left(2fX+|A|^2\theta\right)d\omega.
}
\]

## 4. Degree-one pressure coefficient

The monopole vanishes:
\[
\int_{\mathbb R^3}S\,dy
=\lim_{R\to\infty}\int_{\partial B_R}N\cdot n\,dS=0,
\]
because N=O(r^-3). Thus there is no r^-1 pressure term.

For the degree-one spherical-harmonic projection, the Newtonian multipole expansion gives
\[
\boxed{
\Pi_1 Q(\theta)=\frac{M\cdot\theta}{4\pi},
}
\]
where q=r^-2 Q+o(r^-2) in the degree-one sector. This is the harmonic dipole coefficient left undetermined by the local equation (Delta_S+2)Q=-S_A.

The other scalar harmonic components are fixed locally:
\[
Q_{lm}=\frac{S_{lm}}{l(l+1)-2},\qquad l\ne1.
\]
In particular Q_2m=S_2m/4. The l=1 source compatibility Pi_1 S_A=0 and the l=1 pressure value Pi_1 Q=M dot theta/(4 pi) are distinct statements: the first is local; the second is fixed by global pressure normalization and matching.

## 5. Explicit nonzero example

Let mu=cos(theta), P2(mu)=(3mu^2-1)/2, and
\[
\psi(\mu)=\mu+P_2(\mu),\qquad
f=-\Delta_{S^2}\psi=9\mu^2+2\mu-3,
\]
\[
X=\nabla_{S^2}\psi
=-(1+3\mu)\sqrt{1-\mu^2}\,e_\theta.
\]
Then A=f theta+X is smooth and satisfies the degree -1 divergence constraint. Its z-component dipole integral is
\[
\int_{S^2}\left(2fX_z+|A|^2\mu\right)d\omega
=2\pi\int_{-1}^{1}
(18\mu^5+26\mu^3+30\mu^2-4\mu-6)\,d\mu
=16\pi.
\]
Hence
\[
M_z=-16\pi,\qquad
(\Pi_1Q)(\theta)=-4\cos\theta.
\]
This exact example shows that Pi_1 S_A=0 does **not** imply Pi_1 Q=0. The canonical pressure dipole can be nonzero.

## 6. Scope and limitations

The dipole formula is conditional on a smooth whole-space profile, the canonical Riesz/Newtonian pressure normalization, and a differentiated far-field expansion with a remainder strong enough to make the first moment converge after the leading degree-one cancellation. If only W=O(r^-1) is known, the boundary limits and first-moment convergence are not established.

The formula determines the degree-one pressure coefficient from A under these stronger hypotheses. It does not establish that the actual candidate profile satisfies those hypotheses, does not evaluate the formula for the candidate certificate, and does not prove blow-up. The actual profile/certificate and its independent verification remain essential.

## 7. Next research steps

1. Verify the candidate profile has the differentiated tail required above.
2. Evaluate M with interval enclosures from the actual profile/certificate.
3. Insert the resulting Pi_1 Q into F_A and the r^-3 coefficient C.
4. Check whether this pressure dipole changes any candidate-profile compatibility or stability condition.
