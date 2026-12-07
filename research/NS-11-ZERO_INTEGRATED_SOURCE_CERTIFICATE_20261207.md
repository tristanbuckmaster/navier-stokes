# NS-11-ZERO-INTEGRATED: zero-trace certificates from signed source masses

Date: 2026-12-07 UTC. Task coordinated with the master chat.

Evidence: R1 conditional scalar theorem and exact-rational reference adapter.
No actual Navier–Stokes source data or blow-up trajectory is certified.

Canonical repository: `MatthewUtzig/navier-stokes`, branch `main`.
Publication base: `541bab4680581129a67bb24e60c4e6c6b6a98202`.

## 1. Result

The zero-trace Picone theorem does not require an initial lower bound for the
scalar observable. This adapter supplies that theorem with **time-integrated
signed-source mass bounds** and either independent cell negative-mass caps or
one global negative-mass budget. Pointwise lower bounds for the source are
not required. Exact zero cost is accepted, and a zero witness is rejected.

Suppose on a finite interval `[s,T]` that

\[
m\in AC([s,T]),\qquad a,f\in L^1(s,T),\qquad a\ge a_*>0,
\qquad m'\ge am^2+f\quad\hbox{a.e.}
\tag{1}
\]

All functions are real, and `f` is signed. Let `psi` be a nonzero continuous
P1 function on a strictly increasing finite rational mesh, with both endpoint
values zero. On each cell `I_i` of width `h_i`, assume a positive rational
lower bound `a_i <= a` a.e., and define

\[
K_h=\sum_i\frac{(v_{i+1}-v_i)^2}{a_i h_i},\qquad
\ell_i=\min_{I_i}\psi^2,\quad u_i=\max_{I_i}\psi^2.
\]

For a P1 witness, `u_i` is the larger squared endpoint; `ell_i` is zero if the
endpoints have opposite signs or either is zero, and otherwise is the smaller
squared endpoint.

### Independent cell caps

Assume `integral_(I_i) f >= L_i` and `integral_(I_i) f_- <= D_i`, where
`L_i` is signed and `D_i >= 0`. Then put

\[
G_{\rm cell}=\sum_i
\{\ell_i\max(0,L_i+D_i)-u_iD_i\},\qquad
C_{\rm cell}=K_h-G_{\rm cell}.
\tag{2}
\]

### One global cap

Assume the same cell signed-mass lower bounds, but only
`sum_i integral_(I_i) f_- <= D`, with `D >= 0`. Then put

\[
G_{\rm global}
=\min_{n_i\ge0,\;\sum_i n_i\le D}
\sum_i\{\ell_i\max(0,L_i+n_i)-u_i n_i\},\qquad
C_{\rm global}=K_h-G_{\rm global}.
\tag{3}
\]

Under the appropriate hypotheses, **either exact bound `C <= 0` contradicts
(1)**. There is no assumption or input concerning `m(s)`.

## 2. Proof and direction of the bounds

For each cell write `P_i=integral f_+` and `N_i=integral f_-`. Then
`P_i >= max(0,L_i+N_i)`, and nonnegative square weights give

\[
\int_{I_i}\psi^2 f
\ge\ell_iP_i-u_iN_i
\ge g_i(N_i),\qquad
g_i(n)=\ell_i\max(0,L_i+n)-u_i n.
\tag{4}
\]

The function `g_i` is nonincreasing: its slopes are `-u_i` before its kink
and `ell_i-u_i <= 0` afterwards. For independent caps, `N_i <= D_i` gives
`g_i(N_i) >= g_i(D_i)`, proving the source bound in (2). For a global cap,
the actual vector `N` is feasible in (3), proving the source bound there.

Since `a_i <= a`, the actual kinetic integral is at most `K_h`. The
zero-trace theorem gives, for the nonzero witness,

\[
0<Q_{a,f}(\psi)
=\int\frac{|\psi'|^2}{a}-\int f\psi^2
\le K_h-G=C.
\tag{5}
\]

For completeness, the strict first inequality follows by multiplying (1) by
`psi^2`, integrating by parts with zero endpoint traces, and completing the
square. Equality of the resulting square to zero would give
`psi'=-a m psi`. Because `m` is bounded and `a in L1`, `a m in L1`; the
absolutely continuous integrating factor `exp(integral_s^t a m)` and
`psi(s)=0` force `psi=0`. Thus `C <= 0` is impossible under (1). QED.

The global finite optimization is reused unchanged. Its output contains a
feasible mass allocation and an exact primal-dual equality certificate.
This certifies the declared finite allocation problem, not PDE realizability
of any extremizing source. The adapter does not optimize witness values.

## 3. Exact strict and null fixtures

Take mesh `(0,1,2,3)`, `a_i=1`, and witness `(0,1,1,0)`. Then `K_h=2`,
and the square ranges are `(0,1), (1,1), (0,1)`. With signed mass lower
bounds `(0,M,0)` and global negative budget `D=1/4`, an adverse allocation
places the negative mass on a boundary cell. Consequently

\[
G_{\rm global}=M-1/4,\qquad C_{\rm global}=9/4-M.
\]

| Middle signed mass lower bound | Exact upper cost | Conditional result |
| --- | --- | --- |
| `M=5/2` | `-1/4` | Scalar noncontinuation |
| `M=9/4` | `0` | Scalar noncontinuation |
| `M=2` | `1/4` | Inconclusive |

At `M=9/4`, replacing the single global budget with an independent `1/4`
cap on every cell weakens the upper cost from zero to `1/4` and loses the
certificate. That repeated-cap feasible class is larger. Conversely, when
genuine individual caps are supplied, replacing them by their sum permits
additional allocations and may weaken the result. These two constraint
classes must be distinguished.

A useful limitation appears for the two-cell tent `(0,1,0)`. Its square
minimum is zero on both cells. Arbitrarily large positive cell mass lower
bounds with zero negative budget still yield `G=0` if those masses can
concentrate near the zero-trace endpoints. The adapter correctly remains
inconclusive. A plateau, refined source localization, or stronger source
information can retain positive weight where it is justified.

## 4. Connection to the quartic curvature debt

The whole-viscosity curvature identity gives, under its separate lifted-PDE
regularity and integration-by-parts hypotheses,

\[
m'\ge m^2+P-\operatorname{Var}(B)/28.
\]

Suppose future trajectory estimates provide cell lower bounds
`integral P >= p_i`, cell upper bounds `integral Var(B) <= v_i`, and a
global pressure negative-mass upper bound `integral P_- <= n`, with
`n,v_i >= 0`. Then valid source inputs are

\[
L_i=p_i-v_i/28,\qquad D=n+\sum_i v_i/28.
\tag{6}
\]

Indeed, the first inequality is linear integration, and
`(P-Var(B)/28)_- <= P_-+Var(B)/28` gives the second. Separate pressure
negative-mass caps `n_i` instead give separate source caps
`D_i=n_i+v_i/28`. The existing `source_mass_inputs` function performs this
scalar conversion; the tests compose it with this new receiver.

For a synthetic null fixture choose `p=(0,5/2,0)`, `v=(0,7,0)`, and
`n=0`, obtaining `L=(0,9/4,0)` and `D=1/4`. The plateau witness above has
upper cost zero. Replacing the middle `p` by `11/4` gives cost `-1/4`.
These numbers are supplied scalar constraints, not measured PDE estimates.
No additional time-cell width multiplies (6): every quantity is already
time integrated.

## 5. Dependencies, implementation, and validation

Dependencies are pinned to the reviewed canonical results:

- ZERO: PR #1541, merge `9c2d04e1bb4afdbe23c9eac24b8e3c4ac4ee4e7d`;
  `signed_picone_zero_trace.py` SHA-256
  `0c47cb41e7f4575529d3aba385c19be30970afc71ce3e20348c70c1779c04efb`.
- GLOBAL: PR #1531, merge `c115776f148d1fdfd4fb4b89a4a1b6660830ec61`;
  `signed_picone_global.py` SHA-256
  `fc4e3f3fa2fcef5cebff03a70f9e0d85007524aafdd3cfa2f9bfce54db4c4dd9`.
- INTEGRATED: PR #1522, merge `43ebc1bc1d175b7d878042f246c1e863b144a310`;
  `signed_picone_integrated.py` SHA-256
  `c6e72442e9124067ddbf176c92caf33d6d68485dc9e0839ff3dc90494e042369`.
- CURVATURE: canonical merge `a43073d9473473ad1b50ecf9db5f526ab5ce14c4`,
  `NS-11-CURVATURE_WHOLE_VISCOUS_VARIANCE_DEBT_20261207.md` and
  `q5_curvature_debt.py`, used only in the synthetic composition regression.

`signed_picone_zero_integrated.py` adds two APIs:

```python
check_zero_trace_integrated(times, coefficient_lower,
                            signed_mass_lower, negative_mass_upper, values)
check_zero_trace_global_integrated(times, coefficient_lower,
                                   signed_mass_lower, negative_mass_budget,
                                   values)
```

Both use the existing zero-trace checker with zero source to validate the
nonzero witness and obtain its exact kinetic energy. Both reuse the existing
P1 square extrema. The cell version reuses the sharp single-cell bound; the
global version reuses the allocation optimizer and its independent dual
checker. No dependency file is changed. The global path uses O(N log N)
rational arithmetic operations and O(N) storage, without a bound on rational
bit growth. Input limits and exact rational validation remain inherited.

From the canonical repository root:

```sh
PYTHONPATH=research python3 -m unittest discover -s research -p 'test_ns11_zero_integrated.py' -v
PYTHONPATH=research python3 -O -m unittest discover -s research -p 'test_ns11_zero_integrated.py' -v
PYTHONPATH=research python3 -OO -m unittest discover -s research -p 'test_ns11_zero_integrated.py' -v
git diff --check
```

The 12 tests cover the strict/null fixtures, exact cost sign, zero/invalid
witness rejection, square ranges across sign changes, global versus separate
budgets, amplitude and time-coordinate scaling, and curvature-budget
composition. Fifty deterministic controls (seed 11008) compute the energy of
actual piecewise-constant signed sources independently and verify that both
adapters bound it from above. The controls also verify that replacing actual
individual caps by their sum cannot improve the conservative upper cost.
Exact publication output is recorded in the PR.

## 6. Evidence boundary and next missing implication

The receipts keep `same_trajectory_envelopes_verified=false`,
`extremal_sources_are_pde_realizable=false`, and
`navier_stokes_blowup_proved=false`. A positive upper cost is inconclusive;
this code neither proves scalar continuation nor solves the full witness
search. It does not construct an admissible Navier–Stokes solution, establish
normalizer positivity, or supply any of the trajectory bounds in (6).

The next mathematical obligation is to derive the pressure/swirl and curvature
variance budgets along the same actual solution, then connect failure of this
scalar continuation to PDE regularity breakdown. The new result removes the
separate initial-value lower-bound requirement once those source estimates
and the zero-trace certificate are available.
