# Peak strain-eigenvalue obstruction for periodic self-similar profiles

**Date:** 2026-12-05
**Status:** exact conditional necessary estimate from the period-averaged vorticity identity.
**Scope:** smooth unforced 3D profiles with the polynomial decay and similarity-periodicity hypotheses in `PERIODIC_PROFILE_ENSTROPHY_POLYNOMIAL_TAIL_AUDIT.md`; not a profile construction or blow-up theorem.

## 1. Identity and strain tensor

Let \(W\) be a divergence-free profile, \(\Omega=\nabla\times W\), and
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}).
\]
The antisymmetric part of \(\nabla W\) vanishes when contracted with \(\Omega\otimes\Omega\). The period-averaged vorticity-enstrophy identity is
\[
\overline{\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy}
=\nu\overline{\|\nabla\Omega\|_2^2}
+\tfrac14\overline{\|\Omega\|_2^2}.
\]
Write \(B=\overline{\|\Omega\|_2^2}\) and \(A=\overline{\|\nabla\Omega\|_2^2}\). For a nontrivial decaying profile, \(A,B>0\).

## 2. Bound stretching by the largest strain eigenvalue

At each point, the real symmetric matrix \(S\) obeys the Rayleigh-quotient bound
\[
\Omega\cdot S\Omega\le \lambda_{\max}(S)|\Omega|^2.
\]
Let
\[
\Lambda=\operatorname*{ess\,sup}_{s\in[0,S],\,y\in\mathbb R^3}
\lambda_{\max}(S(s,y)).
\]
If \(\Lambda\) is finite, integrate the pointwise inequality over space and one similarity period. Combining with the exact identity gives
\[
\nu A+\tfrac14 B
\le \Lambda B.
\]
Since \(B>0\),
\[
\boxed{\Lambda\ge \tfrac14+\nu\frac{A}{B}>\tfrac14.}
\]
If \(\Lambda=+\infty\), the strict lower-bound conclusion is automatic in the extended-real sense.

Thus every nontrivial profile in this class must exhibit a positive principal strain eigenvalue exceeding the similarity-drift threshold somewhere in essential-supremum sense. The estimate is independent of any Gagliardo–Nirenberg constant and requires no time-Hölder interpolation.

## 3. Interpretation and limitations

- This is a necessary peak-in-space-and-time strain condition, not a sufficient condition for singularity.
- It is compatible with smooth profiles: it does not say that the strain becomes unbounded.
- It does not prove that a candidate profile exists or that the profile can be matched to smooth finite-energy initial data.
- The quantitative refinement \(\nu A/B\) depends on the candidate's enstrophy-to-vorticity ratio.
- The result uses the exact period-averaged identity; omitting the similarity-drift term would incorrectly remove the \(1/4\) threshold.

## 4. Candidate-profile diagnostic

For a numerically represented profile, compute the largest eigenvalue of the symmetric velocity-gradient tensor and enclose its essential supremum rigorously. A certified upper bound \(\Lambda_{\rm upper}\le1/4\) rules out the candidate under the stated profile hypotheses. A certified upper bound below \(1/4+\nu A/B\) is a stronger rejection. Passing this test is only necessary, never sufficient.

The companion exact-rational test checks the algebraic implication from the averaged identity. It does not compute a profile or certify eigenvalues.
