# Why the local L6 concentration bound does not reach Serrin exponents 3 < p < 6

**Date:** 2026-12-05  
**Status:** sharp obstruction to a norm-embedding argument; not a Navier–Stokes counterexample.

## 1. Question

The interval-wise DSS argument gives a lower bound for the local L6 norm on a shrinking ball. The previous note transfers this lower bound to Lp for p >= 6. Can the same information alone give a lower bound for 3 < p < 6?

No. The direction of finite-volume Holder embedding reverses, and concentration can make Lp arbitrarily small while keeping L6 fixed.

## 2. Scaling counterexample at the level of test functions

Fix a nonzero smooth compactly supported scalar or vector field phi on the unit ball, normalized so that ||phi||_6=1. For 0<r<1, define

\[
f_r(x)=r^{-1/2}\phi(x/r).
\]

A change of variables gives

\[
\|f_r\|_6=r^{-1/2}r^{3/6}\|\phi\|_6=1,
\]

while for finite p,

\[
\|f_r\|_p=r^{-1/2+3/p}\|\phi\|_p.
\]

If 3 < p < 6, then -1/2+3/p > 0, so ||f_r||_p -> 0 as r -> 0, despite the fixed L6 norm. The fields can be chosen smooth and compactly supported; for a divergence-free vector-field example, take any nonzero smooth compactly supported divergence-free phi and normalize its L6 norm.

Therefore no positive lower bound for the local Lp norm can be deduced from a local L6 lower bound by norm embedding when 3 < p < 6.

## 3. Consequence for the Serrin curve

The critical Serrin exponent is q=2p/(p-3). The local L6 concentration argument proves divergence for the finite ray p >= 6, but the test-function scaling above shows why the same information cannot reach the segment 3 < p < 6 without additional structure.

To extend the result into that segment, one needs a genuinely stronger input, for example:

- a lower bound on a local Lp norm directly from the profile equation;
- a quantitative anti-concentration or spatial-scale lower bound;
- a second norm controlling concentration (with compatible scaling);
- a profile-specific lower bound on a velocity component or a suitable negative/weak norm.

No such estimate is assumed or claimed here.

## 4. Exact exponent check

For a fixed L6 norm, the Lp scaling exponent is 3/p - 1/2. It is positive for p<6, zero at p=6, and negative for p>6. The companion exact-rational script checks representative rational exponents on either side of six.

**Classification:** sharp functional-analytic obstruction to extending the Holder-only argument below p=6; not a PDE solution, not a disproof of the claimed DSS construction, and not a blow-up theorem.
