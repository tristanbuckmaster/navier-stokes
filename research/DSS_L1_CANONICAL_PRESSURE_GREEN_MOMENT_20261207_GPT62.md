# Canonical-pressure degree-one Green formula and the borderline momentum tail

Date: 2026-12-07
Status: exact conditional identity for a decaying global Poisson solution; not a DSS profile estimate or blow-up result.

## Setup

Let the canonical pressure coefficient in the degree-one spherical harmonic sector satisfy
\[
q_1''(r)+\frac2r q_1'(r)-\frac2{r^2}q_1(r)=h_1(r),
\]
where \(h_1\) is the degree-one coefficient of \(\Delta q\). Assume the source is sufficiently regular at the origin and decays sufficiently fast that
\[
A(r)=\int_0^r s^3h_1(s)\,ds,\qquad
B(r)=\int_r^\infty h_1(s)\,ds
\]
are well-defined. The globally regular-at-zero and decaying-at-infinity solution is
\[
\boxed{q_1(r)=-\frac13\left(r^{-2}A(r)+rB(r)\right).}
\tag{1}
\]
This is the l=1 radial Green representation; it fixes the harmonic tail rather than allowing an independently chosen decaying l=1 harmonic.

Since \(A'=r^3h_1\) and \(B'=-h_1\), differentiation gives the exact cancellation
\[
\boxed{q_1'(r)=\frac23r^{-3}A(r)-\frac13B(r).}
\tag{2}
\]
A second differentiation gives
\[
q_1''=-2r^{-4}A+h_1.
\]
Substitution into the radial Poisson operator yields
\[
q_1''+2q_1'/r-2q_1/r^2=h_1,
\]
with the A and B terms cancelling exactly.

## Borderline tail consequence

If \(h_1\) is compactly supported, or more generally if
\[
A(r)\to M_3=\int_0^\infty s^3h_1(s)\,ds,
\qquad B(r)=o(r^{-3}),
\]
then
\[
q_1'(r)=\frac23M_3r^{-3}+o(r^{-3}).
\]
Thus the canonical pressure generically contributes a borderline \(r^{-3}\) term to the period-averaged degree-one momentum source. It is absent at this order only if the degree-one pressure moment \(M_3\) vanishes or is cancelled by the nonlinear coefficient in the combined source. Such cancellation must be derived from the same profile; it cannot be assumed from a pointwise velocity tail.

For the period-averaged poloidal identity in \(DSS\_L1\_PERIOD\_AVERAGED\_PROFILE\_SOURCE\_IDENTITY\), the combined coefficient is \(\bar n_1+\bar q_1'\). If \(\bar h_1\) has a finite third radial moment and a sufficiently small outer tail, the pressure contribution to its borderline coefficient is exactly \(2M_3/3\). The corresponding full-ball defect coefficient is therefore sensitive to this moment through the already-derived \(4\pi/3\) prefactor.

## Important qualifications

1. Here \(h_1\) is the degree-one projection of \(\Delta q\), not the velocity quadratic source before applying the two divergences. The sign must be set consistently with the pressure Poisson convention used by the profile equation.
2. For the similarity profile, \(\Delta q=-\partial_i\partial_j(W_iW_j)\); hence \(h_1\) must be computed from the full angular quadratic source with the canonical pressure convention.
3. If the profile is only periodic up to an orthogonal action, first express the coefficient in the co-rotating frame before period averaging.
4. The moment condition and decay of \(B\) are additional hypotheses. They have not been proved for the announced DSS profile or the Q5 candidate.
5. A nonzero pressure moment does not prove blow-up; it identifies a source term that must be included in any attempted momentum-defect cancellation.

## Next proof obligation

Compute \(M_3\) for the actual candidate profile, including its complete angular dependence and pressure gauge. Then compute the matching nonlinear degree-one coefficient and decide whether their sum cancels. This is the precise missing calculation behind the assumed rapid decay of the combined source.

Regression: `check_dss_l1_pressure_green_moment.py` checks the exact rational coefficients in (1)–(2), the radial-operator cancellation, and the \(2M_3/3\) compact-source tail coefficient.
