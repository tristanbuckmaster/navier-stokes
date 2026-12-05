# Optimized threshold for the full strain-excess moment hierarchy

**Date:** 2026-12-05  
**Status:** exact optimization of a conditional necessary inequality; not a blow-up theorem.

Let
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\quad
\Omega=\nabla\times W,\quad
\lambda=\lambda_{\max}(S),
\]
and suppose a smooth, decaying, similarity-periodic profile satisfies
\[
\overline{\int\Omega\cdot S\Omega}=\nu A+\tfrac14B,
\quad A=\overline{\|\nabla\Omega\|_2^2}>0,
\quad B=\overline{\|\Omega\|_2^2}>0,
\quad \lambda\le M.
\]
Set \(\delta=M-\tfrac14>0\). The integrated threshold argument gives, for every real \(q\ge2\),
\[
H_q:=\overline{\int(\lambda-\tfrac14)_+^q|\Omega|^2}
\ge q\nu A\delta^{q-1}-(q-1)B\delta^q.
\tag{1}
\]
This is a necessary condition under the stated profile and integration hypotheses.

## Exact optimization in the cap

Define
\[
F_q(d)=q\nu A d^{q-1}-(q-1)B d^q,
\qquad 0<d\le\delta.
\]
Differentiation gives
\[
F_q'(d)=q(q-1)d^{q-2}(\nu A-Bd).
\]
Thus the unconstrained maximizer is \(d_*=\nu A/B\), and the best threshold bound available from (1) is obtained at
\[
\widehat d=\min\{\nu A/B,\ M-1/4\}.
\]
In particular,
\[
\boxed{H_q\ge q\nu A\widehat d^{q-1}-(q-1)B\widehat d^q.}
\tag{2}
\]
If the cap reaches the optimizer, \(M-1/4\ge\nu A/B\), then
\[
\boxed{H_q\ge\frac{(\nu A)^q}{B^{q-1}}.}
\tag{3}
\]
If the cap is smaller, (2) is the exact cap-limited expression and is positive precisely when
\[
M-1/4<\frac{q}{q-1}\frac{\nu A}{B}.
\]

For q=2 this recovers the optimized second-moment estimate. The q=1 endpoint is separately represented by the first-moment inequality; the differentiable optimization above is stated for q>=2.

## What this does and does not imply

- It optimizes the family of necessary moment lower bounds; it does not prove that any profile exists.
- It does not establish an upper bound on \(H_q\), nor show a contradiction with the profile equation.
- To obtain a nonexistence result one still needs an independently proved upper estimate for the same moment, compatible with the exact profile assumptions.
- A pointwise/grid maximum for \(\lambda\) is not a certified global cap without validated interpolation and tail control.
- The profile identity and all integrations by parts must be justified in the function class used.

## Reproducibility

Run:
`python3 research/check_optimized_strain_excess_hierarchy.py`

The companion test uses exact rational arithmetic for integer q=2,...,8, both cap-limited and unconstrained branches, and invalid inputs. It checks the algebraic optimizer, not a PDE solution.
