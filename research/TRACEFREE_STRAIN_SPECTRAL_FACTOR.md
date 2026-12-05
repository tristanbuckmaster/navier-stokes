# Sharp trace-free spectral factor in the enstrophy-weighted strain bound

**Date:** 2026-12-05  
**Status:** exact algebraic refinement of a conditional functional estimate; not a profile construction or blow-up theorem.

## 1. Trace-free strain constraint

For a divergence-free velocity or profile, the symmetric strain
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T})
\]
is symmetric and trace-free. Let its real eigenvalues be \(\lambda_1,\lambda_2,\lambda_3\), with sum zero. For any selected eigenvalue \(\lambda_i\), the other two sum to \(-\lambda_i\), so
\[
\lambda_j^2+\lambda_k^2\geq
\tfrac12(\lambda_j+\lambda_k)^2
=\tfrac12\lambda_i^2.
\]
Consequently
\[
\|S\|_F^2=\lambda_1^2+\lambda_2^2+\lambda_3^2
\geq\tfrac32\lambda_i^2,
\qquad
\boxed{\lambda_{\max}(S)^2\leq\tfrac23\|S\|_F^2.}
\]
The constant is sharp: eigenvalues \((2a,-a,-a)\) attain equality for \(a\geq0\).

## 2. Improvement to the weighted second-moment estimate

The existing Sobolev–Calderón–Zygmund estimate uses
\[
\int |\Omega|^2\lambda_{\max}(S)^2
\leq \|\Omega\|_4^2\|S\|_4^2
\leq C_* B_s^{1/2}D_s^{3/2},
\]
where \(B_s=\|\Omega(s)\|_2^2\), \(D_s=\|\nabla\Omega(s)\|_2^2\), and \(C_*=C_{GN}^4C_{CZ}^2\). Since the pointwise spectral inequality holds for every trace-free symmetric matrix, apply it before Hölder:
\[
\begin{aligned}
\int |\Omega|^2\lambda_{\max}(S)^2
&\leq \tfrac23\int |\Omega|^2\|S\|_F^2\\
&\leq \tfrac23 C_* B_s^{1/2}D_s^{3/2}.
\end{aligned}
\]
Thus, under the same uniform enstrophy and time-integrability hypotheses as the prior estimate,
\[
\boxed{
Q\leq \tfrac23 C_*\frac{B_*^{1/2}}{B}
\int_0^T D_s^{3/2}\,ds.
}
\]
This improves the previous explicit prefactor by one third without adding assumptions.

## 3. Scope and limitations

- The gain uses only symmetry and incompressibility; it is independent of the profile equation.
- The factor \(2/3\) is algebraically optimal if the only information used is that \(S\) is symmetric and trace-free.
- It does not resolve the missing PDE control of \(B_*\) or \(\int D_s^{3/2}\,ds\).
- It does not provide a numerical value for the analytic Sobolev and Riesz-transform constants.
- It neither establishes existence of the proposed discretely self-similar profile nor proves blow-up.

## 4. Verification

Run `python3 -B research/check_tracefree_strain_spectral_factor.py`. The checker exhausts a finite rational grid of trace-free eigenvalue triples and verifies sharp equality. The proof above, not the finite test, establishes the continuum inequality.
