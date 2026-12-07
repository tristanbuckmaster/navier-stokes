# Exact Landau-tail source coefficient and cancellation in the DSS momentum defect

Date: 2026-12-07  
Status: exact conditional asymptotic calculation; no candidate profile is evaluated.

Let f(r) be the period-averaged degree-one poloidal radial coefficient and let
\[
L_1 f=f''+\frac4r f',\qquad
S(r)=\bar n_1(r)+\bar q_1'(r).
\]
The averaged profile equation gives the exact source reconstruction
\[
S=\nu L_1 f-\frac12(rf)'.
\tag{1}
\]
The full-ball defect is
\[
M_R=-\frac{4\pi\nu}{3}R^3L_1f(R)
+\frac{4\pi}{3}R^3S(R)
=-\frac{2\pi}{3}R^3(Rf(R))'.
\tag{2}
\]

## Leading inverse-radius coefficient

For the exact Landau radial tail f=c/r,
\[
L_1(c/r)=-2c r^{-3},\qquad (r(c/r))'=0.
\]
Thus the nonlinear-plus-pressure source coefficient is not free:
\[
S(r)=-2\nu c r^{-3}.
\]
In (2), the viscous contribution is +8πνc/3 and the source contribution is -8πνc/3. They cancel exactly, consistent with the zero defect of the pure inverse-radius tail. Therefore a pressure/nonlinear estimate that only says S=O(r^-3), without its coefficient, cannot settle the momentum-defect limit.

## First subleading radial power

Assume, with two differentiated remainder bounds,
\[
f(r)=c r^{-1}+a r^{-1-\delta}+o(r^{-1-\delta}),
\qquad
(rf)'=-\delta a r^{-1-\delta}+o(r^{-1-\delta}),
\]
and the corresponding differentiated expansion for L_1 f, with δ>0. Direct differentiation gives
\[
L_1 f=-2c r^{-3}
+(1+\delta)(\delta-2)a r^{-3-\delta}
+o(r^{-3-\delta}).
\]
Substitution into (1) forces
\[
S=-2\nu c r^{-3}
+\nu(1+\delta)(\delta-2)a r^{-3-\delta}
+\frac{\delta}{2}a r^{-1-\delta}
+o(r^{-3-\delta})+o(r^{-1-\delta}).
\]
The two viscous/source subleading terms cancel in (2), leaving
\[
\boxed{M_R=\frac{2\pi}{3}\delta a R^{2-\delta}
+o(R^{2-\delta}).}
\]
Hence δ<2 gives a growing defect unless a=0, δ=2 can leave a nonzero constant, and δ>2 makes this contribution decay. The exact r^-1 coefficient always cancels.

## Research implication

The actual candidate's degree-one tail must be expanded far enough to identify c and the first nonzero correction a r^(-1-δ). The canonical pressure and nonlinear source must then be checked against (1), not estimated independently. This calculation identifies the exact coefficient required for Landau-tail cancellation but does not establish that the candidate has this asymptotic expansion or solves the profile equation.
