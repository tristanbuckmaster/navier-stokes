# Rotating-DSS degree-one tail rigidity from the Floquet boundary term

**Date:** 2026-12-07
**Status:** exact conditional asymptotic corollary of the rotating-DSS identity; no profile is constructed.
**Parent:** `DSS_ROTATING_DEGREE_ONE_FLOQUET_MOMENTUM_TRACE_20261207_GPT62.md`.

## Theorem (leading radial dipole must lie on the rotation axis)

Let (Q\in SO(3)), (P>0), and suppose a smooth divergence-free profile and its canonical pressure satisfy the rotating recurrence
\[
W(s+P,y)=QW(s,Q^Ty),\qquad q(s+P,y)=q(s,Q^Ty).
\]
Let (f(s,r)\in\mathbb R^3) be the degree-one radial coefficient defined in equation (2) of the parent note. Assume the projected equation (4) there holds and, as (r\to\infty),
\[
f(0,r)=r^{-1}a_0+o(r^{-1}),
\tag{1}
\]
\[
\bar f(r)=r^{-1}\bar a+\rho(r),\quad
\rho=o(r^{-1}),\quad \rho'=o(r^{-2}),
\tag{2}
\]
with differentiated bounds
\[
\bar f'=O(r^{-2}),\qquad \bar f''=O(r^{-3}),
\tag{3}
\]
and a source estimate
\[
\bar n(r)+\bar q_1'(r)=O(r^{-3}).
\tag{4}
\]
Then
\[
\boxed{(Q-I)a_0=0.}
\tag{5}
\]
In particular, if (Q\ne I) is a three-dimensional rotation, the leading radial degree-one coefficient at the recurrence phase (s=0) must be parallel to the rotation axis.

### Proof

Use the exact one-period identity from the parent note:
\[
(r\bar f)'=
2\nu\left(\bar f''+\frac4r\bar f'\right)
-2(\bar n+\bar q_1')
-\frac2P(Q-I)f(0,r).
\tag{6}
\]
From (2),
\[
(r\bar f)'=(r\rho)'=\rho+r\rho'=o(r^{-1}).
\]
By (3), the viscous term in (6) is (O(r^{-3})), and (4) gives the same order for the nonlinear-plus-pressure source. Therefore
\[
(Q-I)f(0,r)=o(r^{-1}).
\]
Multiply by (r) and use (1) to obtain ((Q-I)a_0=0). This proves (5).

## Interpretation and limits

- The result is a *necessary tail constraint*, not a contradiction: every proper rotation in (SO(3)) has a one-dimensional fixed axis, so an axis-parallel leading dipole is allowed.
- It excludes a transverse (r^{-1}) degree-one radial coefficient under the stated source and derivative bounds.
- The estimate (\bar n+\bar q_1'=O(r^{-3})) is an explicit hypothesis. It must be proved for the candidate's canonical pressure; it does not follow from a velocity upper bound alone without pressure and derivative control.
- The derivative assumptions in (2)–(3) prevent an unexamined oscillatory remainder from contributing another order-(r^{-1}) term through ((r\bar f)').
- If the profile is only approximately recurrent, the recurrence defect contributes an additional term and must be included before applying this corollary.
- If the candidate has ordinary periodicity ((Q=I)), this constraint is vacuous.

**Falsifiable application.** Extract the actual leading degree-one coefficient and rotation matrix from the profile/certificate interface. If the coefficient has a nonzero component orthogonal to the rotation axis, then at least one of the differentiated tail estimate, canonical pressure source estimate, or exact rotating recurrence must fail. Identify which hypothesis fails rather than claiming an unconditional obstruction.
