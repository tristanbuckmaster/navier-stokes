# NS-11: retain variance in time-integrated curvature budgets

Task: **NS-11-CURVATURE-INTEGRATED-VARIANCE-20261207**, coordinated by root.
Date: 2026-12-07 UTC. Evidence: R1 conditional analytic budget conversion;
R2 exact arithmetic and integrated-witness replay. No PDE closure.

## 1. The estimate needs integrated control, not pointwise envelopes

Use the same Q5 observable and assumptions as
`NS-11_CENTERED_CURVATURE_RECEIVER_20261207.md`. At almost every time let
`v=Var_4(A)>=0`, `H>=0`, and

\[
m'=m^2+f,\qquad f=P+7v+\mathcal V,
\quad \mathcal V\ge-\nu\sqrt{vH},\quad\nu\ge0.
\]

On a positive-width cell `J`, assume `v,H,P,V` are time-integrable and
the Picone observable `m` is absolutely continuous with the stated
differential inequality almost everywhere. Require the same-trajectory estimates

\[
\int_J P\ge p,\qquad \int_J P_-\le n,\qquad
\int_J H\le h,\qquad\int_J v\ge s,
\quad n,h,s\ge0.
\tag{1}
\]

All four symbols in (1) are **integrated masses**. They are not pointwise
source values or cell averages. Write `V_J=integral_J v`, `H_J=integral_J H`.
Time Cauchy–Schwarz yields

\[
\int_J(7v+\mathcal V)\ge7V_J-\nu\int_J\sqrt{vH}
\ge7V_J-\nu\sqrt{V_J H_J}
\ge7V_J-\nu\sqrt{V_J h}.
\tag{2}
\]

Minimizing over `V_J>=s` is exactly the scalar optimization in
`NS-11_CURVATURE_VARIANCE_OPTIMIZER_20261207.md`. Therefore, with
`p_eff=max(p,-n)` (since `integral P>=-integral P_-`),

\[
\boxed{\int_J f\ge L=\mathcal F(p_{\rm eff},h,\nu,s).}
\tag{3}
\]

Here `F=p_eff-nu^2 h/28` if `nu^2 h>=196s`, and
`F=p_eff+7s-nu sqrt(sh)` otherwise; zero debt uses `p_eff+7s`.
No cell-width factor belongs in (2) or (3). The dimensions already agree
because the quantities under the square root are both time integrals.

## 2. A separate negative-source cap remains necessary

Pointwise square completion gives `7v+V>=-nu^2 H/28`, independently
of whether variance improves the signed mass. Consequently

\[
f_-\le P_-+\nu^2H/28,
\qquad\boxed{\int_J f_-\le D=n+\nu^2h/28.}
\tag{4}
\]

A favorable lower bound on the signed integral alone does not establish
(4); the pressure negative-part cap in (1) is required. Increasing `s`
improves (3), but does not automatically reduce (4). Positive variance
and negative source may occur at different times. The adapter retains
the conservative cap and does not assert joint sharpness of `(L,D)`.

For a supplied P1 witness `phi`, let `[ell,u]` be the exact range of
`phi^2` on the cell. The existing `signed_picone_integrated.py` receiver
gives the valid lower bound

\[
\int_J\phi^2 f\ge\ell\max(0,L+D)-uD.
\tag{5}
\]

The adapter passes the **lower** endpoint of the directed rational enclosure
of (3), plus the exact cap (4), to that receiver. Equation (5) is monotone
in `L`, so outward square-root rounding remains conservative. The enclosure's
upper endpoint bounds the optimal formula, not the actual source integral.
Each cell has its own independent cap; one global cap must not be duplicated
across cells while claiming an optimal global-budget result.

## 3. Exact strict-witness improvement

Take the synthetic two-cell fixture

```text
times                 [0, 1/2, 1]
phi values            [1, 1/2, 0]
pressure mass lower   [0, 0]
pressure negative cap [0, 0]
curvature mass upper  [28, 0]
variance mass lower   [1, 0]
viscosity             1
initial moment lower  3/2
```

The kinetic witness cost is exactly `1`. Without retained variance,
the signed masses are `[-1,0]` and negative caps `[1,0]`, giving total
Picone cost `2`: no strict witness. With retained variance, the first
mass is `7-sqrt(28)>41/24` and the first negative cap remains `1`.
Its weight range is `[1/4,1]`; the second cell has zero source budgets.
Equation (5) yields cost below `127/96` and strict margin above `17/96`.
The directed 16-bit implementation verifies both inequalities exactly.

The cell width is `1/2`, while its input curvature and variance budgets
are still `28` and `1`. This is a control against silently reinterpreting
integrated masses as pointwise densities. These supplied budgets are not
measurements or proven estimates of an NS solution.

## 4. Validation and PDE obligation

```bash
cd research
python3 -B -m unittest test_q5_curvature_integrated_variance -v
python3 -OO -B -m unittest test_q5_curvature_integrated_variance -v
python3 -B q5_curvature_integrated_variance.py
```

Six tests independently integrate piecewise constant scalar fields satisfying
the worst permitted covariance, check both signed and negative masses,
verify homogeneous mass scaling without an extra width, reject invalid
inputs, and reproduce the strict witness. Every actual-trajectory, input
verification and Navier–Stokes blowup flag stays false.

The static low-order curvature obstruction does not exclude time-integrated
control. This adapter makes that distinction operational: a future proof
can supply (1) directly. It must still derive compatible pressure, curvature,
and variance budgets along one actual solution and justify the Q5 observable,
boundary terms, and Picone endpoint regularity.
