# DSS degree-one tail: finite superposition and cancellation criterion

Date: 2026-12-07
Status: exact conditional asymptotic lemma; not a profile construction.

## Statement

Assume the period-averaged degree-one poloidal radial coefficient has a finite asymptotic expansion
\[
\bar f(r)=A r^{-1}+\sum_{j=1}^N B_j r^{-1-\delta_j},
\qquad \delta_j>0,
\]
and that the projected source identity holds termwise:
\[
S(r)=\nu\left(\bar f''+4r^{-1}\bar f'\right)-\tfrac12(r\bar f)'.
\]
Then
\[
S(r)=-2\nu A r^{-3}
+\sum_{j=1}^N\left[
\frac{\delta_j B_j}{2}r^{-1-\delta_j}
+\nu B_j(\delta_j-2)(\delta_j+1)r^{-3-\delta_j}
\right].
\]
The full-ball degree-one momentum defect is
\[
\bar M_R^{(1p)}
=\frac{2\pi}{3}\sum_{j=1}^N\delta_j B_j R^{2-\delta_j}.
\]

## Consequences

1. Distinct exponents \(\delta_j\) generate distinct drift powers. A finite collection of different powers cannot cancel identically on a tail interval; cancellation can occur only among terms with the same exponent or against the nonlinear-plus-pressure contribution in the full projected equation.
2. For a grouped coefficient \(B_\delta\ne0\), the drift source is of order \(r^{-1-\delta}\). If \(0<\delta<2\), it is slower than the leading viscous \(r^{-3}\) resonance; if \(\delta=2\), it is exactly at that order; if \(\delta>2\), it is faster.
3. The momentum defect has the stricter threshold: a nonzero grouped coefficient decays only for \(\delta>2\), is constant at \(\delta=2\), and grows for \(0<\delta<2\).
4. Therefore a claimed source remainder smaller than \(r^{-3}\), or a vanishing full-ball momentum defect, imposes a concrete coefficient-matching condition. The candidate profile's nonlinear-plus-pressure degree-one mode must cancel each offending drift coefficient; this cannot be inferred from a Laplacian tail estimate alone.

## Proof

For a power \(r^m\),
\[
(\partial_r^2+4r^{-1}\partial_r)r^m=m(m+3)r^{m-2}.
\]
Substitute \(m=-1-\delta_j\), giving \((\delta_j-2)(\delta_j+1)r^{-3-\delta_j}\). Also
\[
(r\,B_jr^{-1-\delta_j})'=-\delta_jB_jr^{-1-\delta_j}.
\]
Linearity gives the displayed source expansion. Substitution into the exact trace identity
\[
\bar M_R^{(1p)}=-\frac{2\pi}{3}R^3(R\bar f(R))'
\]
gives the momentum formula. Distinct real powers are linearly independent on every open tail interval (set \(x=\log r\), obtaining distinct exponentials), proving the finite-power noncancellation statement.

## Scope and falsifiable use

The result is conditional on the projected identity, finite asymptotic expansion, and termwise validity. For an infinite expansion, justify convergence and differentiated termwise asymptotics separately. It does not rule out a structured nonlinear/pressure cancellation and does not establish existence or nonexistence of a DSS profile. Apply it by extracting the actual degree-one coefficients and computing the matching nonlinear-plus-pressure mode. No blow-up theorem is claimed.
