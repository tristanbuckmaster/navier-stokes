# Similarity profile equation closes the Bogovskii cutoff time-derivative bound

- **Date:** 2026-12-06
- **Task:** NS-07-S4
- **Classification:** R1 conditional analytic estimate.
- **Parent:** NS-07 finite-energy localized-DSS-core reconstruction.
- **Dependencies:** NS-07-S3 solenoidal cutoff construction; MOVING_CUTOFF_DILATION_CANCELLATION.md.

## 1. Purpose

The existing fixed-physical-radius cutoff construction obtains a small Bogovskii-correction time residual if the rescaled annular profile derivative obeys a decay hypothesis with exponent sigma>1/2. This note derives that decay from the similarity profile equation, rather than assuming a separate time-tail estimate, provided the profile has uniform first- and second-spatial-derivative tails.

The pressure is nonlocal. A kernel-splitting estimate gives a logarithmic pressure-gradient tail, which is still more than sufficient for the Bogovskii threshold.

## 2. Similarity equation and spatial hypotheses

Use the convention
\[
\tau=T-t,\qquad s=-\log\tau,\qquad y=x/\sqrt{\tau},
\qquad u(t,x)=\tau^{-1/2}W(s,y),\qquad p(t,x)=\tau^{-1}P(s,y).
\]
Then the unforced Navier--Stokes equation becomes
\[
\mathcal L W+(W\cdot\nabla)W+\nabla P=\nu\Delta W,
\qquad
\mathcal L=\partial_s+\frac12(1+y\cdot\nabla).
\tag{2.1}
\]
Assume W is C1 in s and C2 in y, uniformly on the similarity-time interval, and that for r=|y|>=r_0,
\[
|W(s,y)|\le A_0r^{-1},\qquad
|\nabla W(s,y)|\le A_1r^{-2},\qquad
|\nabla^2W(s,y)|\le A_2r^{-3}.
\tag{2.2}
\]
Assume also that the profile is smooth on the core and
\[
M_0=\sup_s\|\nabla(W\otimes W)(s,\cdot)\|_{L^1(B_{2r_0})}<\infty.
\tag{2.3}
\]
The constants are uniform in s. The canonical pressure is
\[
P=\mathcal R_i\mathcal R_j(W_iW_j).
\]

## 3. Pressure-gradient tail from the double-Riesz kernel

Put F=W tensor W and g_k=partial_k F. From (2.2),
\[
|g_k(y)|\le G_0|y|^{-3},\qquad
|\nabla g_k(y)|\le G_1|y|^{-4},
\tag{3.1}
\]
where one may take G_0=2A_0A_1 and G_1=2(A_1^2+A_0A_2), up to fixed tensor-norm factors.

The kernel K_ij of the double-Riesz operator is a Calderón--Zygmund kernel: away from the origin, |K_ij(z)|<=C|z|^-3, and its spherical mean vanishes. Distributional local terms are bounded by |g_k(x)|. Since derivatives commute with Riesz transforms,
\[
\partial_kP=\mathcal R_i\mathcal R_j g_{k,ij}.
\]
For |x|=r>=4r_0, split the principal-value integral into |x-y|<r/2 and its complement.

- On |x-y|<r/2, subtract g_k(x) using the zero spherical mean. The mean-value estimate |g_k(y)-g_k(x)|<=C G_1 r^-4 |x-y| gives a contribution O(G_1 r^-3).
- On |y|<=r/2, the kernel is O(r^-3), while the integral of |g_k| is at most M_0+C G_0 log(r/r_0), giving O(r^-3(M_0+G_0 log(r/r_0))).
- On r/2<|y|<2r with |x-y|>=r/2, the pointwise bounds and volume give O(G_0r^-3).
- On |y|>=2r, integrate |y|^-3|g_k(y)|=O(G_0|y|^-6), again giving O(G_0r^-3).

Thus, with a constant depending only on the displayed tail/core bounds and the Riesz kernels,
\[
\boxed{
|\nabla P(s,y)|
\le C_P |y|^{-3}\left(1+\log\frac{|y|}{r_0}\right),
\qquad |y|\ge4r_0.
}
\tag{3.2}
\]
The logarithm is harmless for the cutoff scaling below.

## 4. The moving-scale derivative is the profile operator

Fix a physical cutoff radius R_phys>0. Its similarity radius is
\[
R(s)=R_{\rm phys}e^{s/2},\qquad R'(s)/R(s)=1/2.
\]
On the fixed annulus A={1<|z|<2}, define
\[
\widetilde W_R(s,z)=R(s)W(s,R(s)z).
\]
Differentiating at fixed z gives the exact identity
\[
\begin{aligned}
\partial_s\widetilde W_R
&=R'W+R\partial_sW+RR' z\cdot\nabla W\\
&=R\left[\partial_sW+\frac12(W+y\cdot\nabla W)\right]_{y=Rz}\\
&=R(\mathcal LW)(s,Rz).
\end{aligned}
\tag{4.1}
\]
By (2.1),
\[
\mathcal LW=\nu\Delta W-(W\cdot\nabla)W-\nabla P.
\]
The first two terms are O(r^-3) by (2.2), and (3.2) controls the pressure term. Therefore
\[
\boxed{
\|\partial_s\widetilde W_R(s,\cdot)\|_{L^2(A)}
\le C R^{-2}\left(1+\log\frac{R}{r_0}\right),
\qquad R\ge4r_0.
}
\tag{4.2}
\]

## 5. Bogovskii correction and exact dilation cancellation

Choose the same fixed cutoff chi and fixed bounded Bogovskii operator as in the solenoidal cutoff construction. Set
\[
f_R(s,z)=\nabla\chi(z)\cdot\widetilde W_R(s,z),
\qquad b_R(s)=\mathcal B[-f_R(s)],
\qquad B_R(s,y)=R(s)^{-1}b_R(s,y/R(s)).
\]
Because chi and the Bogovskii operator are fixed,
\[
\|\partial_s b_R\|_{H^1(A)}
\le C_{\mathcal B,\chi}\|\partial_s\widetilde W_R\|_{L^2(A)}
\le C R^{-2}\left(1+\log\frac{R}{r_0}\right).
\tag{5.1}
\]
Differentiating B_R and using R'/R=1/2 gives the exact cancellation
\[
\boxed{
\mathcal L B_R
=\left(\partial_s+\frac12(1+y\cdot\nabla)\right)B_R
=R^{-1}(\partial_s b_R)(s,y/R).
}
\tag{5.2}
\]
Since the annulus scales by R^3,
\[
\boxed{
\|\mathcal L B_R\|_{L^2_y}
=R^{1/2}\|\partial_s b_R\|_{L^2_z}
\le C R^{-3/2}\left(1+\log\frac{R}{r_0}\right).
}
\tag{5.3}
\]
In particular, for any fixed epsilon>0 this is O(R^{-3/2+epsilon}); choosing epsilon=1/2 gives O(R^-1). Equivalently, (4.2) satisfies the earlier rescaled-tail hypothesis with any exponent sigma<2, and hence with some sigma>1/2.

For completeness, the cutoff part has its own exact cancellation:
\[
\mathcal L(\chi_R W)=\chi_R\mathcal LW,
\qquad
\partial_s\chi_R+\frac12y\cdot\nabla\chi_R=0.
\]
Thus no separate derivative of the moving cutoff is introduced.

## 6. What this closes, and what it does not

This derives the C1-in-s Bogovskii-correction residual bound from the similarity profile equation and spatial tail regularity. It removes the need to postulate an independent decay estimate for the time derivative of the rescaled annular profile.

The remaining hypotheses are substantial and unproved for an actual nonzero DSS profile:
- the uniform 1/r, 1/r^2, and 1/r^3 bounds for W, its first derivative, and its second derivative;
- uniform smoothness/core control needed in the pressure-kernel split;
- existence of the nonzero profile itself.

The estimate does not prove nonlinear stability, transition-annulus matching to an exterior solution, stable-manifold persistence, smooth finite-energy reconstruction, or finite-time breakdown. It is not a blow-up proof.

## 7. Reproduction

Run:

    python3 -B research/check_dss_profile_equation_bogovskii_time_decay.py

The exact-rational checker verifies the moving-scale derivative and radius exponents only. The profile equation, Calderón--Zygmund kernel split, and Bogovskii estimates are the analytic arguments above.


## Relation to the moving-corrector time-regularity obstruction

This estimate does not contradict the obstruction recorded in PR #1146. That obstruction shows that spatial decay assumptions alone do not control arbitrary time oscillation of a moving cutoff/Bogovskii corrector. Here the additional Navier–Stokes similarity profile equation is used to recover the time derivative, and the canonical Riesz-pressure representation is used to bound the nonlocal pressure gradient. The conclusion remains conditional on the stated uniform spatial derivative tails and the uniform core L1 bound for grad(W tensor W); it does not derive those hypotheses from finite energy or profile existence.
