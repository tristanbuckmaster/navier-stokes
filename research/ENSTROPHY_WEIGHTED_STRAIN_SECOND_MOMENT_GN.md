# Enstrophy-weighted strain second moment: a conditional Sobolev–Calderón–Zygmund bound

**Date:** 2026-12-05  
**Status:** conditional functional estimate; not a profile existence or blow-up theorem.  
**Motivation:** supply an analytic sufficient condition for finiteness of the second moment used in `STRAIN_SUPERLEVEL_SECOND_MOMENT.md`, while exposing the exact similarity-time integrability still required.

## 1. Quantity to control

Let \(W(s,y)\) be a smooth divergence-free profile on \(\mathbb R^3\), let \(\Omega=\nabla\times W\), and let \(S=(\nabla W+\nabla W^T)/2\). Over a similarity-time period \([0,T]\), define
\[
B=\int_0^T\|\Omega(s)\|_2^2\,ds>0,
\qquad
Q=B^{-1}\int_0^T\int_{\mathbb R^3}|\Omega|^2\lambda_{\max}(S)^2\,dy\,ds.
\]
Since the incompressible strain is symmetric and trace-free in three dimensions, its sharp spectral bound is \(\lambda_{\max}(S)^2\le \tfrac23|S|_F^2\). Apply this pointwise before Hölder to gain the sharp algebraic factor \(2/3\).

## 2. Fixed-time estimate

For each fixed \(s\), set
\[
B_s=\|\Omega(s)\|_2^2,\qquad D_s=\|\nabla\Omega(s)\|_2^2.
\]
The three-dimensional Gagliardo–Nirenberg inequality gives
\[
\|\Omega\|_4\le C_{GN}\|\Omega\|_2^{1/4}\|\nabla\Omega\|_2^{3/4}.
\]
The Biot–Savart relation expresses each component of \(\nabla W\), and hence \(S\), as a finite linear combination of order-zero Riesz transforms of \(\Omega\). Boundedness of these transforms on \(L^4(\mathbb R^3)\) therefore gives
\[
\|S\|_4\le C_{CZ}\|\Omega\|_4,
\]
where \(C_{CZ}\) includes the finite-dimensional tensor/operator constants. Hölder then yields
\[
\begin{aligned}
\int_{\mathbb R^3}|\Omega|^2\lambda_{\max}(S)^2\,dy
&\le \tfrac23\int_{\mathbb R^3}|\Omega|^2|S|_F^2\,dy\\
&\le \tfrac23\|\Omega\|_4^2\|S\|_4^2\\
&\le \tfrac23 C_{GN}^4C_{CZ}^2\|\Omega\|_2\|\nabla\Omega\|_2^3\\
&=\tfrac23 C_* B_s^{1/2}D_s^{3/2}.
\end{aligned}
\]
This estimate is scale-consistent in three dimensions.

## 3. Period-integrated consequence

If \(B_s\le B_*<\infty\) for every \(s\in[0,T]\) and \(D_s^{3/2}\) is integrable in similarity time, then
\[
\boxed{
Q\le \tfrac23 C_*\frac{B_*^{1/2}}{B}\int_0^T D_s^{3/2}\,ds<\infty.
}
\]
A convenient stronger sufficient hypothesis is \(\sup_sD_s<\infty\), in which case
\[
Q\le C_*\frac{T B_*^{1/2}D_*^{3/2}}{B}.
\]
These are genuine upper bounds, unlike the lower moment inequalities in the existing strain-superlevel hierarchy.

## 4. What this does and does not close

- The factor \(2/3\) is sharp among all symmetric trace-free 3-by-3 matrices, attained by eigenvalues \((2a,-a,-a)\), \(a>0\); see TRACEFREE_STRAIN_SPECTRAL_FACTOR.md and its exact-rational checker.
- This supplies a rigorous route to finiteness of the enstrophy-weighted second strain moment for profiles with uniform-in-time enstrophy and the stated time-integrable derivative control.
- It does **not** derive \(B_*\) or \(\int D_s^{3/2}\,ds\) from the averaged profile enstrophy identity alone. In particular, an average bound on \(D_s\) does not control its time \(L^{3/2}\) norm.
- It does not provide a numerical value for \(C_*\). A computer-assisted certificate would need explicit constants for the chosen domain, Fourier convention and Riesz-transform norm.
- The whole-space Riesz-transform step requires the usual decaying/tempered Biot–Savart setting; periodic domains require the corresponding mean-zero periodic multiplier estimate.
- The estimate does not imply blow-up or existence of a discretely self-similar profile. It only makes the missing functional hypotheses for the second-moment lemma precise.

## 5. Reproduction

Run `python3 -B research/check_enstrophy_weighted_strain_second_moment_gn.py`. The checker verifies the interpolation exponents, Hölder exponents and similarity-time integrability requirement with exact rational arithmetic. It does not numerically certify the analytic constants.
