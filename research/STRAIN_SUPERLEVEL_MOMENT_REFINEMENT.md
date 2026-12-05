# First/second-moment strain-tail bound with the low-strain contribution retained

**Date:** 2026-12-05  
**Status:** rigorous abstract probability inequality; conditional application to a periodic Navier–Stokes profile.  
**Scope:** improves the Cauchy–Schwarz tail estimate by retaining the contribution of the sub-threshold region. It supplies no new PDE estimate or profile existence result.

Let \(X\ge0\) be measurable on a probability space, with
\[
\mathbb E X\ge\kappa>0,\qquad
\mathbb E X^2\le Q,\qquad Q\ge\kappa^2.
\]
Fix \(0\le c<\kappa\), and set \(p=\mathbb P(X>c)\), \(\delta=\kappa-c\).

On \(\{X\le c\}\), one has \(X\le c\). On the tail, Cauchy–Schwarz gives
\[
\mathbb E[X\mathbf1_{X>c}]\le
\sqrt{p\,\mathbb E[X^2\mathbf1_{X>c}]}
\le\sqrt{pQ}.
\]
Consequently
\[
\kappa\le\mathbb E X
\le c(1-p)+\sqrt{pQ}.
\]
Thus every admissible tail probability satisfies
\[
\boxed{\delta+cp\le\sqrt{Qp}.}
\]
For \(c>0\), squaring and solving the resulting quadratic yields
\[
\boxed{
p\ge
\frac{Q-2c\delta-\sqrt{Q^2-4Qc\delta}}{2c^2}
=
\frac{2\delta^2}
{Q-2c\delta+\sqrt{Q^2-4Qc\delta}}.
}
\]
The rationalized expression is numerically preferable. For \(c=0\), this reduces continuously to \(p\ge\kappa^2/Q\).

If a global support bound \(X\le M\) is independently known, combine this with the sharp first-moment estimate:
\[
p\ge\max\left\{
\frac{\kappa-c}{M-c},
\frac{2(\kappa-c)^2}
{Q-2c(\kappa-c)+\sqrt{Q^2-4Qc(\kappa-c)}}
\right\}.
\]

**Important limitation.** The new bound uses only the first two moments and nonnegativity; it is not asserted to be optimal among all moment-constrained distributions. The improvement over \((\kappa-c)^2/Q\) comes from retaining the factor \(1-p\) in the low-strain contribution. It is useful only if a PDE argument independently supplies a finite enstrophy-weighted second moment
\[
Q=B^{-1}\overline{\int |\Omega|^2\lambda_{\max}(S)^2\,dy}.
\]
A finite-grid maximum or unweighted norm is not a substitute. Establishing this PDE bound remains the substantive open step.

For the periodic profile application, the preceding enstrophy identity gives \(\mathbb E_\mu X\ge\kappa=\tfrac14+\nu A/B\), with \(d\mu=B^{-1}|\Omega|^2\,dy\,ds\). The abstract lemma then applies if the full-period, full-space \(Q\) is rigorously finite.

## Reproduction

Run:
`python3 -B research/check_strain_superlevel_moment_refinement.py`

The checker evaluates the radical formula independently, checks the equivalent quadratic inequality, verifies the \(c=0\) limit and confirms improvement over the earlier Cauchy–Schwarz bound on a nontrivial exact-rational test case.
