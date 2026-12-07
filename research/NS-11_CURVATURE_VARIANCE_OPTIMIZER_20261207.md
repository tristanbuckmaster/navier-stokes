# NS-11: retain certified strain variance in the curvature receiver

Task: **NS-11-CURVATURE-OPTIMIZER-20261207**, coordinated by root.

Date: 2026-12-07 UTC. Evidence: R1 conditional scalar optimization and R2
exact rational replay. No same-trajectory PDE bounds or blowup are supplied.

## 1. Optimal use of an additional variance lower bound

Use the definitions and integration-by-parts hypotheses in
`NS-11_CENTERED_CURVATURE_RECEIVER_20261207.md`. The concurrently derived
`NS-11-CURVATURE_WHOLE_VISCOUS_VARIANCE_DEBT_20261207.md` has the equivalent
notation `Var(B)=nu^2 H`. Write

\[
v=\operatorname{Var}_4(A),\qquad
\mathcal V=-\frac\nu Z\int (A+m)\eta^2 W,\qquad
H=\frac1Z\int W^2.
\]

Cauchy–Schwarz gives `V >= -nu sqrt(v H)`. Suppose, on one time cell, a
future proof establishes pointwise almost everywhere bounds

\[
P=\langle\Pi-\eta^2\rangle_4\ge p,\qquad
H\le h,\qquad v\ge s,\qquad h,s\ge0,\quad\nu\ge0.
\]

These are additional hypotheses on the same actual trajectory. Then

\[
m'\ge m^2+p+\inf_{v\ge s}\{7v-\nu\sqrt{vh}\}.
\tag{1}
\]

Set `x=sqrt(v)`. The objective is the convex quadratic
`7x^2-nu sqrt(h) x` on `x>=sqrt(s)`, with unconstrained minimizer
`x*=nu sqrt(h)/14`. Therefore the best consequence of these scalar
inequalities alone is

\[
\boxed{\mathcal F(p,h,\nu,s)=p+
\begin{cases}
-\nu^2h/28,&\nu^2h\ge196s,\\
7s-\nu\sqrt{sh},&\nu^2h<196s.
\end{cases}}
\tag{2}
\]

At equality the branches agree. If `nu^2 h=0`, use `p+7s`, including `s=0`.
This is sharp in the abstract scalar variance/covariance class: choosing
`x=max(sqrt(s),nu sqrt(h)/14)` and equality in the negative Cauchy–Schwarz
correlation attains the scalar minimum. No claim is made that a coupled
Navier–Stokes solution realizes those simultaneous equalities.

## 2. Relation to the existing square parameter

The previous receiver offers, for `0<theta<=7`,

\[
p+(7-\theta)s-\frac{\nu^2h}{4\theta}.
\]

For `s>0` and nonzero curvature debt, its maximizing parameter is
`theta*=min(7,nu sqrt(h/s)/2)`. Substitution gives (2). When curvature
debt is zero, the optimum is the limit `theta down to 0`; it should not
be lost by fixing `theta=7`. The new implementation evaluates (2) directly
and hence never divides by zero or requires an irrational parameter.

The formula improves only when the verified lower bound `s` exceeds the
unconstrained minimizing variance `nu^2 h/196`. A very small variance lower
bound does not automatically improve the old debt `-nu^2 h/28`.

## 3. Directed exact square roots

For a nonnegative rational `r=N/D` and integer precision `b`, compute

\[
k=\operatorname{isqrt}(\lfloor N2^{2b}/D\rfloor),\quad
\ell=k/2^b,\quad
u=\begin{cases}\ell,&\ell^2=r,\\(k+1)/2^b,&\ell^2\ne r.\end{cases}
\]

Then `ell^2<=r<=u^2` and `u-ell<=2^-b`, by the defining integer-root
inequalities. In the second branch of (2), take `r=nu^2 h s` and subtract
`u` for the lower endpoint. The implementation takes the maximum of this
endpoint and the old exact baseline `p-nu^2 h/28`, so coarse precision
cannot make the result worse than the curvature-only receiver. The upper
endpoint subtracts `ell`. The resulting interval encloses the optimized
**lower-bound formula**; its upper endpoint is not an upper bound on the
actual PDE source. Increasing dyadic precision tightens the interval.

The code accepts exact integers, Fractions, and rational strings, rejects
floats and booleans, limits root precision to 1–256 bits, and limits
numerator/denominator bit lengths entering the root helper to 16,384.
It uses no floating-point arithmetic. The inherited P1 mesh bound is
4,096 cells. These are finite arithmetic checks, not certificates for
spatial quadrature or time interpolation.

## 4. A strict witness that the default parameter misses

Take the synthetic inputs on `[0,1]`

\[
p=0,\quad h=28,\quad\nu=1,\quad s=1,\quad m(0)\ge1/2.
\]

The default `theta=7` gives `f=-1`. The linear Picone test `phi=1-t`
has cost `1-f/3=4/3`, which does not contradict `m(0)>=1/2`.
Retaining variance gives `f=7-sqrt(28)>41/24`. Even the rational
choice `theta=8/3` gives exactly `41/24`, test cost `31/72`, and a
strict margin `5/72`. The directed 16-bit optimized bound is stronger
and the constructive signed receiver verifies its margin exactly.

The example demonstrates a genuine gain in a conditional scalar receiver.
The numbers are supplied test hypotheses, not observations or estimates
from a Navier–Stokes trajectory. All PDE-source verification and blowup
flags remain false, including when the scalar witness is strict.

## 5. Replay and next obligation

```bash
cd research
python3 -B -m unittest test_q5_curvature_optimized -v
python3 -OO -B -m unittest test_q5_curvature_optimized -v
python3 -B q5_curvature_optimized.py
```

Seven tests check integer-root enclosures by exact squared inequalities;
sharp scalar minimizers on rational-square fixtures; degenerate cases and
the threshold; comparison to the previous parameter family; tightening
with precision; invalid inputs; and a strict P1 witness with direct cost
re-evaluation. The remaining mathematical work is to prove compatible
pressure, curvature and variance bounds along one actual solution. An
optimization of hypothetical inputs cannot replace that estimate.
