# Exact shear-mode test: finite future dissipation in similarity time

**Date:** 2026-12-06  
**Status:** exact solution and coefficient diagnostic; not a DSS profile or blow-up theorem.  
**Parent:** physical Poincare coefficient audit.

## Exact mode

On the unit three-torus, let

`q(s,z) = A(s) sin(2 pi z_2) e_1`.

Then `div q=0`, `int q dz=0`, and `(q dot grad)q=0`. Also

`-Delta q = 4 pi^2 q`.

Consequently this is an exact solution of the fixed-cell pullback equation

`q_s + (1/2)q + ell(s)^(-1)(q dot grad)q = -ell(s)^(-1)grad pi + nu ell(s)^(-2)Delta q`,

with constant pressure, provided

`A'(s) + (1/2)A(s) = -4 pi^2 nu T L^(-2) exp(-s) A(s)`

for the moving cell `ell(s)=(L/sqrt(T)) exp(s/2)`.

Writing `x=exp(-s)` and `dt=T(x0-x)`, the exact amplitude is

`A(s)=A(s0) exp(-(s-s0)/2) exp(-4 pi^2 nu dt/L^2)`.

After physical renormalization `exp(s/2)A(s)`, only the physical heat-decay factor remains.

## Consequence for the recurrence argument

From any finite similarity time `s0` to `s=+infinity`, the remaining physical time is finite:

`dt_infinity = T exp(-s0)`.

Therefore the accumulated heat exponent is finite,

`4 pi^2 nu T exp(-s0)/L^2`,

and the renormalized amplitude tends to a strictly positive limit for nonzero initial amplitude. This exact mode shows why the fixed-cell spectral gap cannot by itself yield infinite cumulative physical dissipation or force the renormalized field to vanish at late similarity time.

It is a sharp diagnostic for the linear damping bookkeeping, not a counterexample to a DSS profile theorem: the shear mode is not discretely self-similar in similarity time, and no blow-up is involved.

## Verification

`python3 research/check_dss_shear_finite_dissipation.py` checks the exact mode metadata, similarity/physical exponent identity, finite future physical-time exponent, and renormalization identity using rational arithmetic. It does not numerically evaluate exponentials.
