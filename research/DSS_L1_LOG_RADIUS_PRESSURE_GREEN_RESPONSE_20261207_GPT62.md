# Logarithmic Mellin response for the degree-one DSS pressure mode

Date: 2026-12-07  
Status: exact conditional scalar ODE lemma; no candidate profile or blow-up solution is constructed.

## 1. Log-radius reduction

Let t=log(r) and write the degree-one pressure component as
\[
q_1(r,\omega)=r^{-2}Q(t)Y_1(\omega).
\]
The radial Laplacian identity gives
\[
\Delta q_1=r^{-4}(Q''(t)-3Q'(t))Y_1.
\]
Therefore a general degree-one pressure-Poisson source
\[
-\Delta q_1=r^{-4}H(t)Y_1
\]
reduces exactly to
\[
\boxed{Q''-3Q'=-H.}\tag{1}
\]

This is the logarithmic-radius form of the resonant pressure equation. It handles pure powers, logarithmic terms, and non-power remainders in one formula.

## 2. Bounded-derivative Green representation

Put P=Q'. If P is bounded at +infinity and H is bounded (or has sufficient forward exponential integrability), the unique bounded solution of
\[
P'-3P=-H
\]
is
\[
\boxed{P(t)=\int_0^\infty e^{-3u}H(t+u)\,du.}\tag{2}
\]
Differentiating the right-hand side gives P'=3P-H.

A bounded pressure coefficient Q additionally requires that P have a bounded primitive. Bounded P alone does not prevent a secular logarithmic pressure term.

## 3. Three exact consequences

### Constant resonant source

For H(t)=h,
\[
P=h/3,\qquad Q(t)=ht/3+C.
\]
Thus
\[
q_1=(h/3)r^{-2}\log r\,Y_1+Cr^{-2}Y_1.
\]
A nonzero constant resonant source forces logarithmic pressure growth.

### Subleading power

For H(t)=h e^{-\delta t}, delta>0,
\[
P=\frac{h}{3+\delta}e^{-\delta t},
\qquad
Q=-\frac{h}{\delta(3+\delta)}e^{-\delta t}+C.
\]
This recovers the exact near-resonant multiplier and identifies its pole at delta=0.

### Periodic source

If H is P0-periodic and integrable, then the bounded-derivative solution P is periodic and
\[
\boxed{\langle P\rangle=\frac13\langle H\rangle.}
\]
A periodic Q exists if and only if
\[
\boxed{\langle H\rangle=0.}
\]
A periodic source with nonzero mean necessarily produces a linear-in-log-radius component.

## 4. Why this improves the DSS tail audit

The pure-power calculation tests one exponential mode at a time. Equation (1) exposes the full log-radius source history. For a slowly varying or oscillatory remainder, estimating each exponent separately can lose cancellations or hide secular accumulation.

The certificate audit should distinguish:
- bounded pressure derivative P;
- bounded pressure coefficient Q;
- periodic Q versus a secular log-radius component;
- source mean and near-zero Mellin frequency.

For a relative-periodic velocity profile, first transform the degree-one source into the co-rotating frame. The scalar ODE applies to each fixed co-rotating component; averaging in the laboratory frame without this transformation is not justified.

This lemma supplies a direct pressure-tail solvability test. It does not show that a candidate DSS profile has a nonzero source mean, and it does not prove or disprove the claimed blow-up theorem.

## 5. Exact-rational regression

`test_dss_l1_log_radius_pressure_green.py` checks the differential identity, bounded Green response to exponential sources, constant-source secular term, and periodic mean solvability condition at the scalar ODE level. Algebraic coefficients use rational arithmetic.
