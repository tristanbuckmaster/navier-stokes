# DSS degree-one tail: drift-forced source hierarchy

Date: 2026-12-07
Status: exact conditional asymptotic calculation; not a profile construction.

## Setup

For the period-averaged degree-one poloidal radial coefficient, the exact source identity is

\[
S(r):=\bar n_1(r)+\partial_r\bar q_1(r)
=\nu\left(\bar f''+\frac4r\bar f'\right)
-\frac12(r\bar f)'.
\tag{1}
\]

The second term is the similarity-drift contribution. It is one radial order larger than the viscous term for a generic decaying power-law correction. Consequently, a tail estimate on the Laplacian alone does not determine the source decay.

## Exact power-law test

Let
\[
\bar f(r)=A r^{-1}+B r^{-1-\delta},\qquad \delta>0.
\]
Since
\[
\left(\partial_r^2+\frac4r\partial_r\right)r^m
=m(m+3)r^{m-2},
\]
we obtain
\[
L_5\bar f=-2A r^{-3}
+B(\delta-2)(\delta+1)r^{-3-\delta},
\]
and
\[
(r\bar f)'=-\delta B r^{-1-\delta}.
\]
Substitution into (1) gives the exact source expansion
\[
\boxed{
S(r)=-2\nu A r^{-3}
+\frac{\delta B}{2}r^{-1-\delta}
+\nu B(\delta-2)(\delta+1)r^{-3-\delta}.
}
\tag{2}
\]

This exposes an important hierarchy:

- The leading \(A/r\) tail produces the resonant viscous source \(-2\nu A r^{-3}\).
- A generic correction \(B r^{-1-\delta}\) produces a drift source of order \(r^{-1-\delta}\), not \(r^{-3-\delta}\).
- For \(0<\delta<2\), this drift source decays more slowly than the borderline \(r^{-3}\) source.
- At \(\delta=2\), the Laplacian coefficient of the correction vanishes, but the drift source remains \(B r^{-3}\).
- For \(\delta>2\), the drift source is faster than \(r^{-3}\), and the leading correction no longer obstructs an integrable/borderline source expansion.

Thus an assertion that \(S=O(r^{-3-\epsilon})\) cannot be combined generically with only \(\bar f=A/r+O(r^{-1-\delta})\), \(0<\delta\le2\). It requires an additional cancellation in the nonlinear-plus-pressure source, a stronger tail, or a more structured asymptotic expansion.

## Momentum-trace implication

Using the exact mode identity,
\[
\bar M_R^{(1p)}=-\frac{2\pi}{3}R^3(R\bar f(R))',
\]
the correction above gives
\[
\bar M_R^{(1p)}=\frac{2\pi\delta B}{3}R^{2-\delta}.
\]
For a generic nonzero B, decay of this defect requires \(\delta>2\). At \(\delta=2\) it approaches a nonzero constant; for \(0<\delta<2\) it grows.

This is consistent with the separate bulk and boundary thresholds: a weakly decaying remainder may be harmless in a bulk L2 estimate while remaining fatal to the full-ball momentum trace.

## Scope and falsifiable use

This is an exact asymptotic substitution into the conditional projected equation. It does not prove that a candidate profile has this expansion, nor does it show that nonlinear and pressure terms cannot cancel the drift contribution. For a candidate DSS profile, extract the actual coefficient B and independently compute the matching nonlinear-plus-pressure mode. Either demonstrate the required cancellation or retain the obstruction.

No blow-up theorem is claimed.
