# Floquet averaging gauges for rotation-twisted DSS momentum defects

Date: 2026-12-07
Task: NS-78
Status: R1 exact conditional identity; no profile construction or blow-up theorem.

## 1. Setup

Let \(P>0\), \(Q\in SO(3)\), and choose a real skew-symmetric matrix
\(\Omega\) with \(Q=e^{P\Omega}\). Suppose a vector-valued degree-one
coefficient satisfies
\[
F(s+P,r)=QF(s,r).
\]
Set
\[
\widetilde F(s,r)=e^{-s\Omega}F(s,r),
\]
so \(\widetilde F\) is \(P\)-periodic. Let \(L_1=\partial_r^2+4r^{-1}\partial_r\),
and let \(N,H\) denote the degree-one nonlinear and canonical-pressure
radial coefficients, with the same covariance as \(F\). Write
\(\widetilde N=e^{-s\Omega}N\) and
\(\widetilde H=e^{-s\Omega}H\).

Assume the projected equation
\[
\partial_sF-\nu L_1F+N+\tfrac12(rF)_r+H=0. \tag{1}
\]

## 2. Laboratory-frame average

Define
\[
\overline F_{\rm lab}=\frac1P\int_0^P F(s)\,ds,
\qquad
\overline N_{\rm lab}=\frac1P\int_0^P N(s)\,ds,
\]
and similarly for \(H\). Integrating (1) directly gives
\[
\frac{(Q-I)F(0,r)}P-\nu L_1\overline F_{\rm lab}
+\overline N_{\rm lab}
+\tfrac12(r\overline F_{\rm lab})_r
+\overline H_{\rm lab}=0. \tag{2}
\]
Here the first term is the unweighted endpoint defect
\[
\frac1P\int_0^P\partial_sF\,ds
=\frac{F(P)-F(0)}P=\frac{(Q-I)F(0)}P. \tag{3}
\]

## 3. Co-rotating average

The exact derivative identity is
\[
e^{-s\Omega}\partial_sF
=\partial_s\widetilde F+\Omega\widetilde F. \tag{4}
\]
Multiplying the entire equation (1) by \(e^{-s\Omega}\) and averaging,
periodicity gives
\[
\Omega\overline{\widetilde F}
-\nu L_1\overline{\widetilde F}
+\overline{\widetilde N}
+\tfrac12(r\overline{\widetilde F})_r
+\overline{\widetilde H}=0, \tag{5}
\]
where every bar in (5) is the co-rotating average
\[
\overline{\widetilde G}(r)
=\frac1P\int_0^P e^{-s\Omega}G(s,r)\,ds. \tag{6}
\]
Consequently,
\[
(r\overline{\widetilde F})_r
=2\nu L_1\overline{\widetilde F}
-2\bigl(\overline{\widetilde N}
+\overline{\widetilde H}
+\Omega\overline{\widetilde F}\bigr). \tag{7}
\]

The momentum-defect functional is linear in the selected coefficient:
\[
M_R[F]=-\frac{2\pi}{3}R^3(RF(R))_r.
\]
Thus the co-rotating averaged defect is obtained by applying this
functional to \(\overline{\widetilde F}\), and (7) supplies its source
representation. This is a different average from applying the functional
to \(\overline F_{\rm lab}\).

## 4. Gauge distinction: what may and may not be substituted

Equations (2) and (5) are both exact, but they are averages of different
equations:
- (2) averages the original equation without a weight;
- (5) averages the equation after multiplying every vector coefficient
  by \(e^{-s\Omega}\).

In particular,
\[
\overline{\widetilde F}
\ne \overline F_{\rm lab}
\]
in general, and
\[
\Omega\overline{\widetilde F}
\ne \frac{(Q-I)F(0)}P
\]
in general. The latter compares a weighted integral of the derivative
with its unweighted endpoint integral. The exact identities are
\[
\frac1P\int_0^P\partial_sF\,ds
=\frac{(Q-I)F(0)}P,
\]
and
\[
\frac1P\int_0^P e^{-s\Omega}\partial_sF\,ds
=\frac1P\int_0^P
(\partial_s\widetilde F+\Omega\widetilde F)\,ds
=\Omega\overline{\widetilde F}. \tag{8}
\]
Therefore one must not replace the endpoint term in (2) by the generator
term in (5), nor include both in one averaged equation. The nonlinear
and pressure coefficients must be transformed together with \(F\).

## 5. Consistency and limiting cases

1. If \(Q=I\) and \(\Omega=0\), the two gauges coincide and both reduce to
   the ordinary periodic identity.
2. If \(Q\ne I\), the laboratory-frame average and co-rotating average
   retain different vector information. A laboratory Cesàro average over
   repeated periods projects onto \(\operatorname{Fix}(Q)\); it can erase
   transverse components.
3. Skew symmetry gives \(v\cdot\Omega v=0\), but does not imply
   \(\Omega v=0\). The generator is a vector term in (5), not a scalar
   pressure gauge.
4. For a fixed \(Q\in SO(3)\), a real skew logarithm exists; the chosen
   logarithm is part of the co-rotating gauge and must be kept fixed
   throughout the period calculation.

## 6. Proof boundary and next obligation

The identities above are conditional on the projected equation, smooth
enough coefficients to justify period integration, the rotation covariance,
and the selected logarithm. They reconcile the endpoint-defect and
co-rotating-generator formulations without identifying their averages.

They do not establish a twisted DSS profile, decay of the transformed
nonlinear/pressure coefficients, a convergent momentum defect, smooth
finite-energy core matching, or finite-time blow-up.

The next decisive obligation is to extract the actual recurrence and
normalization from the candidate profile theorem, then estimate either
the complete laboratory-frame combination in (2) or the complete
co-rotating combination in (5), with no omitted monodromy term.
