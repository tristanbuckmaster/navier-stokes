# Dimension-dependent DSS tail thresholds: bulk elliptic control versus momentum trace

Date: 2026-12-07
Status: conditional scaling lemma; no profile existence or blow-up claim.

## Setup

Work in spatial dimension d >= 3. Suppose a remainder has the differentiated far-field bound
|R| + r|nabla R| + |partial_s R| <= C r^(-1-delta).
The similarity drift remainder L R = (R + y dot nabla R)/2 is then O(r^(-1-delta)).

Assume the selected degree-one poloidal coefficient obeys
f_1(r) = a_0 r^(-1-delta) + o(r^(-1-delta)),
(r f_1(r))' = -delta a_0 r^(-1-delta) + o(r^(-1-delta)),
with a_0 != 0. For the d-dimensional full-ball momentum selector, assume its geometric prefactor is proportional to R^d (r f_1(R))'. These are conditional hypotheses; angular normalization changes constants, not exponents.

## Bulk L2 threshold

The tail drift is square-integrable at infinity exactly when
integral_1^infinity r^(d-1) r^(-2-2delta) dr < infinity,
which is equivalent to 2 + 2 delta > d, hence
delta > (d-2)/2.
At equality the integral diverges logarithmically.

This only supplies the drift term's L2 control. The profile equation, pressure, time derivative and all other terms still need their own hypotheses before one may infer Delta W in L2.

## Momentum trace threshold

Under the stated nonzero poloidal coefficient assumption, the selected boundary defect scales as
R^d (R f_1(R))' = -delta a_0 R^(d-1-delta) + o(R^(d-1-delta)).
It therefore tends to zero from this term alone precisely when
delta > d-1.
At delta = d-1 it can approach a nonzero constant; for delta < d-1 it generally grows. Cancellation of a_0 or a separately proved stress-flux cancellation can change this conclusion.

## Strict gap

For every d >= 3,
(d-2)/2 < d-1.
Thus there is a nonempty interval
(d-2)/2 < delta < d-1
where the tail drift is L2 but the selected momentum trace does not vanish merely from this decay estimate.

In d=3 this recovers the interval 1/2 < delta < 2. Consequently, the bulk elliptic gate and boundary momentum gate must remain separate in every dimension; an H1/L2 bulk estimate is not a substitute for the required boundary trace estimate.

## Proof boundary

This is a scaling lemma conditional on the stated asymptotic expansion and dimension-d geometric flux prefactor. It does not establish that a Navier-Stokes DSS profile has such an expansion, that the coefficient is nonzero, or that any profile exists. It is a proof-audit tool for preventing an invalid inference from bulk regularity to vanishing momentum flux.
