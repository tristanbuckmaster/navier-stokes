# NS-PNP-PICONE: independent certificates for overlapping signed-source budgets

Date: 2026-12-07. Canonical repository: `MatthewUtzig/navier-stokes`.
Base: `c22d28b5a2519688c454af2e13a18ba1ff8c3d10`.
Evidence: R1 finite optimization lemma and conditional scalar receiver;
independent R2 arithmetic/software checks. No PDE certificate or blow-up result.

## Why this advances the existing receiver

The merged signed Picone code accepts per-cell negative-source caps or one
global cap. A trajectory estimate may instead provide several simultaneous
caps: a whole-interval budget, a tighter initial-window budget, overlapping
windows, or a positively weighted sum of cell debts. Collapsing these to one
number discards information about where adverse source can concentrate.

This note retains all such constraints. A search may propose rational dual
multipliers and a witness using any method. A separate small checker verifies
the resulting bound, without rerunning or trusting that search. An optional
feasible primal allocation proves finite optimality by exact equality.

This is a useful transfer from proof-producing computation, exemplified by
the LRAT separation between a SAT solver and its proof checker [1]. It does
not assume P=NP, establish a complexity-theoretic result, or supply a continuum
Navier--Stokes certificate. No independently verified result from the user's
parallel P=NP work was available in the bounded connected-repository search.

Dependencies at the base above:

- `signed_picone.py` and `NS-11-SIGNED_VARIABLE_COEFFICIENT_PICONE_20261207.md`:
  the conditional signed scalar inequality and exact P1 kinetic cost.
- `signed_picone_integrated.py`: the exact range of the square of an affine
  witness on a cell.
- `signed_picone_global.py` and
  `NS-11-INTEGRATED-GLOBAL_NEGATIVE_MASS_ALLOCATION_20261207.md`: the one-global-
  budget special case, independently reproduced by the new tests.

## 1. Finite source-envelope theorem

Partition a finite interval into positive-width cells I_i, i=1,...,n. Let
f be a real integrable source, w a bounded measurable nonnegative weight,
and set

\[
N_i=\int_{I_i}f_-,\qquad P_i=\int_{I_i}f_+.
\]

Assume known numbers

\[
0\le l_i\le w(t)\le u_i\quad\hbox{a.e. on }I_i,
\qquad \int_{I_i}f\ge L_i,
\qquad CN\le D,
\]

where the finite matrix C has nonnegative entries and every component of D
is nonnegative. The L_i may have either sign. All budgets constrain the same
negative masses N; an overlapping window is not a new copy of the source.

Let lambda be any nonnegative vector with

\[
d=C^T\lambda,\qquad d_i\ge u_i-l_i.
\]

Then

\[
\boxed{\int wf\ge B(\lambda)
=\sum_i l_i\max(0,L_i)-\lambda\cdot D
-\sum_i\max(0,-L_i)\max(0,u_i-d_i).}
\tag{1}
\]

### Proof

Because P_i>=max(0,L_i+N_i),

\[
\int wf\ge\sum_i\{l_i\max(0,L_i+N_i)-u_iN_i\}
=\sum_i g_i(N_i).
\]

For any feasible N and lambda>=0,

\[
\sum_i g_i(N_i)\ge
\sum_i\inf_{s\ge0}\{g_i(s)+d_i s\}-\lambda\cdot D.
\]

The sign follows from lambda dot (CN-D)<=0. If L_i>=0, the cell expression
is l_i L_i+(l_i-u_i+d_i)s; its infimum is l_i L_i. If L_i<0, it has slope
d_i-u_i on [0,-L_i], then slope d_i-u_i+l_i on [-L_i,infinity). The latter
is nonnegative by hypothesis, so its minimum is attained at 0 or -L_i and
equals -max(0,-L_i)max(0,u_i-d_i). Summing proves (1).

The dual-domain condition is exact for this cellwise infimum: if
d_i<u_i-l_i, the final slope is negative and the infimum is minus infinity.
This does not say that the primal is unbounded when a particular proposed
lambda fails. It says that this proposal cannot certify a finite bound.

### Exact optimality certificate

Suppose a proposed vector n>=0 satisfies Cn<=D. Set

\[
Q(n)=\sum_i\{l_i\max(0,L_i+n_i)-u_i n_i\}.
\]

Every feasible mass allocation has objective at least B(lambda), while n is
itself feasible. Therefore

\[
Q(n)=B(\lambda)
\]

certifies the exact optimum of this finite scalar mass problem. If the gap
is strictly positive, (1) remains valid but finite optimality is not proved.
The implementation reports those two conclusions separately.

Even zero gap does not prove that n arises from a Navier--Stokes source. It
also need not establish sharpness for a particular fixed weight w if l,u
are loose envelopes. If they are actual essential extrema on nonatomic
cells, source mass can be placed near the respective extrema to approach
the finite optimum. Such scalar concentration is not a PDE construction.

### Limiting and degeneracy checks

- One row C=(1,...,1) recovers the merged global-budget formula.
- A cell with constant weight l_i=u_i does not require a debt cap to obtain
  a lower bound from its signed mass. An uncovered variable-weight cell has
  no admissible finite dual price under this formulation.
- Zero budgets are allowed. They can force selected negative masses to zero.
- Empty or redundant rows are harmless. A positive multiplier on an unused
  positive cap can weaken the bound, so the checker does not assert optimality.
- Negative L_i are permitted; omitting their kink correction would be unsound.
- No cell width multiplies L_i or N_i: these are already integrated masses.

## 2. Conditional Picone conclusion

Suppose a finite scalar function m is absolutely continuous on [t0,T] and
satisfies

\[
m'\ge a(t)m^2+f(t)\quad\hbox{a.e.},\qquad
a(t)\ge a_i>0\quad(t\in I_i),\qquad m(t_0)\ge m_0.
\]

Assume the preceding source hypotheses and the integrability needed for
the displayed identity. Let phi be a continuous piecewise-affine witness
with phi(t0)=1 and phi(T)=0; its interior values may have either sign.
For w=phi^2, use its exact cell extrema l_i,u_i. Completion of the square
gives

\[
(m\phi^2)'\ge
\left(\sqrt a\,m\phi+\frac{\phi'}{\sqrt a}\right)^2
-\frac{(\phi')^2}{a}+f\phi^2.
\]

Hence finite continuation implies

\[
m_0\le m(t_0)\le
\underbrace{\sum_i\frac{(\phi_{i+1}-\phi_i)^2}{a_i h_i}}_{K(\phi)}
-B(\lambda).
\tag{2}
\]

A strict positive margin m0-K(phi)+B(lambda) contradicts these scalar
finite-continuation assumptions. The code never converts that contradiction
into an unconditional PDE conclusion: the same-trajectory source, coefficient,
observer and continuation hypotheses have to be proved separately.

## 3. Exact example where the additional budget matters

Use three unit-width cells, a_i=1, L_i=1, phi=(1,2,1,0), and m0=3. The
weight ranges are [1,4], [1,4], [0,1], and K(phi)=3.

With only N1+N2+N3<=1, the sharp source bound is -1. The resulting scalar
margin is 3-(3-(-1))=-1, so this particular witness is inconclusive.

Add the independent same-source constraint N1+N2<=1/4. Then

\[
C=\begin{pmatrix}1&1&1\\1&1&0\end{pmatrix},\quad
D=(1,1/4),\quad\lambda=(1,2),\quad d=(3,3,1).
\]

Formula (1) gives B=2-1-2/4=1/2. The allocation n=(1/4,0,3/4) is feasible
and attains Q(n)=1/2, so finite optimality is exact. Equation (2) now has
strict margin 3-(3-1/2)=1/2.

This example proves a receiver improvement from additional temporal source
information. Its inputs are synthetic scalar constraints. They are not
measured Q5 data or verified Navier--Stokes inequalities.

## 4. Independent verification and input binding

`signed_picone_joint_budget.py` evaluates a proposed witness and dual vector.
There is no solver call in its acceptance path. Sparse budget rows contain
positive rational coefficients and distinct integer cell indices. Nonnegative
multipliers are supplied independently of the problem. Optional primal masses
are checked against every row; equality with the dual is exact.

The JSON problem and certificate use distinct versioned schemas. The
certificate pins a SHA-256 digest of the canonical problem values. The parser
rejects duplicate keys, nonfinite numbers, float/bool scalar aliases, wrong
field sets, malformed sparse rows and scalar values masquerading as arrays.
A content digest binds supplied values; it is not authorship, freshness or
PDE-truth attestation. Limits are 4,096 cells, 4,096 budget rows, 65,536 sparse
entries and 16 MiB per JSON input. Verification uses O(n+nnz(C)) rational
arithmetic operations; rational bit lengths are not constant.

Reproduction from repository root:

```sh
python3 -B research/test_signed_picone_joint_budget.py -v
python3 -B -O research/test_signed_picone_joint_budget.py -v
python3 -B -OO research/test_signed_picone_joint_budget.py -v
python3 -B research/check_joint_budget_vertex_audit.py
python3 -B research/signed_picone_joint_budget.py \
  research/fixtures/picone_joint_synthetic.problem.json \
  research/fixtures/picone_joint_synthetic.certificate.json
```

The command exits 0 for a valid finite certificate and 2 for invalid input.
Exit 0 does not require a positive scalar margin; inspect the receipt.
Every receipt keeps `same_trajectory_source_constraints_verified` and
`navier_stokes_blowup_proved` false. The tests include the exact improvement
above, the old one-budget solver as an independent reference, direct feasible
positive/negative mass enumeration, infeasible and weak dual proposals,
constant/uncovered weights, overlapping budgets, zero budgets, digest drift,
parser ambiguity and CLI rejection.

All 13 targeted tests passed in normal, `-O` and `-OO` modes. An independent
reviewer also enumerated the original four-variable positive/negative-mass
linear program, without using the reduced objective as its primal oracle.
`check_joint_budget_vertex_audit.py` reproduces 40 deterministic synthetic
cases and 480 exact dual proposals; every best dual equals the independently
enumerated primal optimum. Its result digest is
`3548d4f6ba16a0f4046690ff90f893137258c91352020aaf967b1ae985b3b2c3`.
These checks completed in under one second in the review environment. There
is no measured CPU bottleneck justifying a native rewrite of this checker.

## 5. Remaining PDE obligation

The whole-curvature Q5 identity suggests a source
F_p=<Pi-eta^2>_p-Var_p(B_p)/(4(2p-1)). This certificate method can use joint
time-window bounds for its negative part if those are proved for the same
solution and observer. It does not supply those bounds, replace the signed
pressure analysis, identify an actual solution, or prove blow-up. Its purpose
is to preserve all justified temporal information once it becomes available.

## Reference

[1] L. Cruz-Filipe, M. Heule, W. Hunt, M. Kaufmann and P. Schneider-Kamp,
*Efficient Certified RAT Verification*, CADE 2017,
[author preprint](https://arxiv.org/abs/1612.02353). The cited idea is
independent proof checking; the finite dual argument here is derived in full.
