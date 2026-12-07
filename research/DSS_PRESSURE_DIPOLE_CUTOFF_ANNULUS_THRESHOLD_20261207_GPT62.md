# Cutoff-annulus scaling for the noncompact DSS pressure dipole

Date: 2026-12-07
Status: exact conditional cutoff estimate; no profile construction or blow-up conclusion.

## Statement

Let T_R be a smooth symmetric tensor on R^3 with tail
|T(x)| <= C |x|^{-2-delta}, |x| >= R0,
for some delta > 0. Let chi be a fixed smooth radial cutoff equal to one on B_1 and zero outside B_2, and define p_{R,k}(x)=x_k chi(x/R). For F=partial_i partial_j T_ij, interpreted distributionally, the cutoff-annulus contribution to the dipole moment is

I_{R,k}= integral T_ij partial_i partial_j p_{R,k} dx,

and satisfies |I_{R,k}| <= C_chi C R^{-delta}.

In particular, the cutoff-annulus error vanishes as R tends to infinity whenever the tensor tail is strictly better than r^{-2}. At the borderline |T|=O(r^{-2}), this estimate is only O(1); it does not justify passage of the dipole moment to the limit. If T has a leading homogeneous r^{-2} angular tensor, its contraction with the fixed annular Hessian must be evaluated explicitly. Angular cancellation may improve the bound, but cannot be assumed from pointwise decay.

## Proof

The Hessian of p_{R,k}=x_k chi(x/R) is supported in R <= |x| <= 2R and obeys |D^2 p_{R,k}| <= C_chi/R there: differentiating x_k contributes one factor R on the annulus and each derivative of chi contributes R^{-1}. Hence

|I_{R,k}| <= C_chi/R integral_{R<=|x|<=2R} |T(x)| dx
<= C_chi C/R integral_R^{2R} r^{-2-delta} r^2 dr
<= C'_chi C R^{-delta}.

This is the exact scaling threshold in three dimensions.

## Application to the DSS pressure audit

For T=W tensor W and a candidate velocity tail W=O(r^{-1}), the natural tensor bound is only T=O(r^{-2}), precisely the borderline delta=0. Therefore compact-core and compact-core/tail cross-term cancellation does not settle the tail-tail dipole: the cutoff-annulus contribution can remain order one. The degree-one pressure coefficient must be computed from the leading angular tensor, including its angular contraction with D^2(x_k chi), and the limit must be shown to exist independently of the cutoff profile.

If instead an independently established improvement W=O(r^{-1-delta/2}) holds, then T=O(r^{-2-delta}) and the cutoff-annulus dipole error vanishes at rate R^{-delta}. Do not assume this stronger decay: it may be incompatible with the proposed DSS asymptotics and must be derived from the profile equation.

## Exact limitations

- This is a tensor cutoff estimate, not a statement that the full pressure dipole is nonzero.
- At delta=0 it gives no convergence result.
- It does not rule out cancellation among angular modes or between different tail contributions.
- It does not prove existence or nonexistence of a DSS profile.
- It does not verify the Alpöge-Buckmaster certificate or establish blow-up.

## Falsifiable next step

For the actual candidate, extract the leading angular coefficient A_ij(omega) in T_ij=r^{-2}A_ij(omega)+o(r^{-2}). Compute the annular functional
J_k(chi)= integral_{1<=|y|<=2} A_ij(y/|y|)|y|^{-2} partial_i partial_j[y_k chi(y)] dy.
Compare it for at least two admissible radial cutoffs. A cutoff-independent limit requires the relevant annular contribution to vanish or a separately proved compensating tail term. Retain rotating-Floquet boundary terms when averaging in similarity time.
