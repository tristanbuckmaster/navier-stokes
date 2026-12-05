# Sharp trace-free strain factor in the Sobolev second-moment estimate

**Date:** 2026-12-05
**Status:** exact finite-dimensional sharpening of the conditional Sobolev estimate. No new PDE regularity hypothesis or blow-up theorem is claimed.

## 1. Trace-free strain geometry

For an incompressible velocity field, the strain
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T})
\]
is symmetric and trace-free because \(\operatorname{tr}S=\nabla\cdot W=0\).

Let its eigenvalues be \(\lambda_1,\lambda_2,\lambda_3\), with
\(\lambda_1+\lambda_2+\lambda_3=0\). For any eigenvalue \(\lambda_i\), the other two sum to \(-\lambda_i\). Therefore
\[
\lambda_j^2+\lambda_k^2
\ge \frac{(\lambda_j+\lambda_k)^2}{2}
=\frac{\lambda_i^2}{2}.
\]
It follows that
\[
|S|_F^2=\lambda_1^2+\lambda_2^2+\lambda_3^2
\ge \frac32\lambda_i^2.
\]
In particular,
\[
\boxed{\lambda_{\max}(S)^2\le\frac23|S|_F^2.}
\]
The constant is sharp: equality holds for eigenvalues proportional to \((2,-1,-1)\).

## 2. Improved weighted second-moment estimate

Retain the assumptions and notation of STRAIN_SECOND_MOMENT_SOBOLEV_CONTROL.md:
\[
A(s)=\|\nabla\Omega(s)\|_2^2,\quad
B(s)=\|\Omega(s)\|_2^2,
\]
with period averages \(\bar A,\bar B>0\) and finite essential suprema \(A_*,B_*\). Let
\[
\|\Omega\|_6\le C_\Omega\|\nabla\Omega\|_2,\qquad
\|S\|_6\le C_S\|\nabla S\|_2.
\]
Using the sharp trace-free factor before Hölder,
\[
\begin{aligned}
\int |\Omega|^2\lambda_{\max}(S)^2
&\le \frac23\|\Omega\|_6^2\|S\|_3^2\\
&\le \frac23 C_\Omega^2C_S
\|\nabla\Omega\|_2^2\|S\|_2\|\nabla S\|_2.
\end{aligned}
\]
For divergence-free fields on \(\mathbb R^3\), Plancherel gives
\[
\|S\|_2^2=\tfrac12B(s),\qquad
\|\nabla S\|_2^2=\tfrac12A(s).
\]
Thus
\[
\int |\Omega|^2\lambda_{\max}(S)^2
\le \frac{C_\Omega^2C_S}{3}A(s)^{3/2}B(s)^{1/2}.
\]
Since
\[
A(s)^{3/2}B(s)^{1/2}
\le \sqrt{A_*B_*}\,A(s),
\]
the enstrophy-weighted strain second moment satisfies
\[
\boxed{
Q\le \widehat Q_{\rm tf}:=
\frac{C_\Omega^2C_S}{3}
\sqrt{A_*B_*}\frac{\bar A}{\bar B}.
}
\]
This improves the previous coefficient \(C_\Omega^2C_S/2\) by the exact factor \(2/3\), without strengthening the regularity assumptions.

## 3. Consequence for the superlevel-mass bound

If \(X=\lambda_{\max}(S)\), \(\mathbb E_\mu X\ge\kappa>c\ge0\), and the preceding Sobolev estimate gives \(Q\le\widehat Q_{\rm tf}\), then feasibility requires \(\widehat Q_{\rm tf}\ge\kappa^2\). Otherwise the assumed profile class is excluded. When feasible, the joint moment result yields
\[
\mu(X>c)\ge
\frac{(\kappa-c)^2}
{\widehat Q_{\rm tf}-\kappa^2+(\kappa-c)^2}.
\]
A separately certified cap \(X\le M\) permits taking the maximum with \((\kappa-c)/(M-c)\).

## 4. Limits and next obligation

This is a sharp algebraic improvement inside a conditional Sobolev argument. It does not supply numerical bounds for \(A_*,B_*,\bar A,\bar B\), prove those bounds from the profile equation, or verify that the candidate profile belongs to this Sobolev class. Those remain the decisive PDE/certificate obligations.

## 5. Reproduction

Run:
python3 -B research/check_tracefree_strain_sobolev_sharpening.py

The exact-rational regression checks the eigenvalue inequality on a finite grid of trace-free triples, its sharp equality case, and the exact \(2/3\) prefactor ratio. The analytic proof above establishes the general inequality.
