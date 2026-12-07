# NS-11-INTEGRATED-GLOBAL — sharp allocation of a global negative-source budget

Date: 2026-12-07 UTC. Task: NS-11-INTEGRATED-GLOBAL, coordinated with the master chat.

Evidence: R1 conditional scalar optimization theorem, with exact-rational
implementation, independent derivation/review and finite LP regression checks.
No source bounds for an actual Navier–Stokes trajectory are established here.

Dependencies:

- [NS-11-SIGNED](NS-11-SIGNED_VARIABLE_COEFFICIENT_PICONE_20261207.md), canonical
  merge `10e59b0243f6c1e54509aa3feed940b26783f0b9`, for the signed Picone theorem,
  rational parser and kinetic witness evaluation.
- [NS-11-INTEGRATED](NS-11-INTEGRATED_SIGNED_SOURCE_MASSES_20261207.md), canonical
  merge `43ebc1bc1d175b7d878042f246c1e863b144a310` from reviewed head
  `064f21eb14673b0e34744424fdc72a2badb7f866` in PR #1522, for the one-cell
  source bound and exact P1 square extrema.

## 1. The global constraint class

Let finitely many disjoint time cells \(I_i\) have positive finite lengths.
Let \(F_i\in L^1(I_i;\mathbb R)\), and suppose measurable weights satisfy
\[
0\le\ell_i\le w_i\le u_i<\infty \quad\text{a.e.}
\]
Assume signed cell mass lower bounds and **one shared negative-mass budget**:
\[
\int_{I_i}F_i\ge L_i\in\mathbb R,
\qquad
\sum_i\int_{I_i}(F_i)_-\le D,
\qquad 0\le D<\infty.
\tag{1}
\]
These are integrated masses, not pointwise densities or cell averages.
Define
\[
G=\min_{\substack{n_i\ge0\\\sum_i n_i\le D}}
\sum_i g_i(n_i),
\qquad
g_i(n)=\ell_i\max(0,L_i+n)-u_i n.
\tag{2}
\]
Then
\[
\boxed{\sum_i\int_{I_i}w_iF_i\ge G.}
\tag{3}
\]

Indeed, writing \(P_i=\int(F_i)_+\) and \(N_i=\int(F_i)_-\), we have
\(P_i\ge\max(0,L_i+N_i)\). Nonnegative lower weights give
\(\int w_iF_i\ge\ell_iP_i-u_iN_i\ge g_i(N_i)\). The actual vector
\(N\) is feasible in (2). The feasible simplex is compact and nonempty, and
the objective is continuous, so its finite-dimensional minimum is attained.
There is no feasibility restriction on how negative an \(L_i\) may be:
\(\max(0,L_i+n_i)\) explicitly enforces nonnegative positive mass.

If every \(\ell_i,u_i\) is the corresponding actual essential extremum,
(3) is the infimum over arbitrary integrable sources satisfying (1).
For an optimal vector \(n\), choose negative masses \(n_i\) near each upper
extremum and positive masses \(\max(0,L_i+n_i)\) near each lower extremum.
When the extrema differ these neighborhoods can be disjoint and have positive
measure. Normalized characteristic densities approach (2), while preserving
all mass constraints. Constant weights cause no difficulty: a constant signed
source of mass \(\max(L_i,-n_i)\) gives the same cost and uses at most \(n_i\)
negative mass. The sharp value need not be attained in the source \(L^1\)
class when extrema occur only at isolated points. Loose weight envelopes
still give a valid bound, but need not give the particular weight's sharp
infimum. None of these extremizing sources is asserted to be PDE-realizable.

## 2. An exact dual certificate

Set
\[
\tau_i=(-L_i)_+,
\qquad v_i=u_i-\ell_i,
\qquad A=\sum_i\ell_i(L_i)_+,
\qquad v_* = \max_i v_i.
\]
The reduction in cost obtained by assigning negative mass \(n\) to cell \(i\)
is
\[
b_i(n)=\ell_i(L_i)_+-g_i(n)
      =v_i n+\ell_i\min(n,\tau_i).
\tag{4}
\]
Thus its marginal gain is \(u_i\) until \(n=\tau_i\), then \(v_i\).
When \(L_i\ge0\), the first segment has length zero. Gains are nonnegative
and never increase along one cell.

For every \(\lambda\ge v_*\),
\[
\sup_{n\ge0}\{b_i(n)-\lambda n\}
 =\tau_i(u_i-\lambda)_+.
\tag{5}
\]
To verify (5), the two slopes are \(u_i-\lambda\) before the kink and
\(v_i-\lambda\le0\) afterward. The maximum is at zero or at the kink.
For \(\lambda<v_i\), the unbounded final segment instead makes this
supremum infinite; the dual threshold restriction is essential.

Summing (5), and using \(\lambda\ge v_*\ge0\) and \(\sum n_i\le D\), gives
\[
\boxed{G\ge\Phi(\lambda):=
A-\lambda D-\sum_i\tau_i(u_i-\lambda)_+.}
\tag{6}
\]
A proposed allocation \(n\) and threshold \(\lambda\) are therefore a
complete finite scalar optimality certificate if
\[
n_i\ge0,\quad \sum_i n_i\le D,\quad \lambda\ge v_*,
\quad \sum_i g_i(n_i)=\Phi(\lambda).
\tag{7}
\]
Feasibility provides an upper bound on the minimum in (2), (6) provides a
lower bound, and exact equality closes the gap. The checker does not need
to trust the search or allocation algorithm.

## 3. Greedy construction and equality

Maintain each cell's next available marginal segment. Its finite first
segment has gain \(u_i\) and capacity \(\tau_i\); afterward its unbounded
segment has gain \(v_i\). Repeatedly choose the largest available gain,
consume that segment or the remaining budget, and expose a cell's final
segment only after filling its first one. Ties may be resolved arbitrarily.

For \(D>0\), let \(\lambda\) be the last gain consumed. It is at least
\(v_*\): a cell with final gain \(v_*\) always exposes either that final
gain or a first gain at least as large. All larger available gains have
already been filled. Consequently, for every cell the chosen \(n_i\)
maximizes \(b_i(n)-\lambda n\), including partial segments and exact kink
boundaries. Equality holds in every instance of (5), and the algorithm uses
total mass \(D\). This proves (7).

When \(D=0\), take \(n=0\) and let \(\lambda\) be the largest initial
available gain. This again gives equality. Constant/zero weights and tied
gains are included. At \(\lambda=0\), an optimum may leave some budget
unused; the independent checker accepts such feasible equalities.

Thus
\[
G=\max_{\lambda\ge v_*}\Phi(\lambda).
\tag{8}
\]
The piecewise-linear concave dual can also be maximized among \(v_*\) and
the finitely many \(u_i\ge v_*\). The implementation uses a heap and an
independent equality check. There are at most one finite-segment removal
per cell and one final unbounded removal: \(O(N\log N)\) exact arithmetic
operations, without claiming constant-cost arbitrary-size rational arithmetic.

## 4. Use with a supplied Picone witness

For a rational mesh, positive coefficient lower bounds \(a_i\), and a
continuous real P1 witness \(\phi(t_i)=z_i\), \(z_0=1,z_N=0\), use the
exact extrema of \(\phi^2\) on each cell in (2). The adapter computes
\[
B_{\rm global}(z)
 =\sum_i\frac{(z_{i+1}-z_i)^2}{a_i(t_{i+1}-t_i)}-G.
\tag{9}
\]
Under the signed Picone theorem's finite-continuation hypotheses,
\(m(s)\le B_{\rm global}(z)\). A proved initial lower bound
\(m_*>B_{\rm global}(z)\) therefore excludes that scalar continuation.
There is no extra cell-width factor on \(L_i,D\).

This optimizes the adverse source allocation at a **fixed witness**, not
the witness values. The integrated-source objective is not globally the
quadratic P1 form used by the earlier pointwise-source LDL solver.

### Rational fixture that gains a strict margin

Take mesh \(0,1/2,1\), \(a_i=1\), witness values \(1,1/2,0\),
\(L_0=L_1=1/2\), and one global budget \(D=1/8\).
The weight ranges are \([1/4,1]\) and \([0,1/4]\).
Here \(A=1/8\), \(\tau_i=0\), and the gains are \(3/4,1/4\).
Allocating all negative mass to the first cell gives
\[
G=\frac18-\frac34\frac18=\frac1{32},
\qquad B_{\rm global}=1-\frac1{32}=\frac{31}{32}.
\]
For \(m_*=39/40\), the strict margin is \(1/160\).
By contrast, conservatively repeating \(D=1/8\) as an independent cap in
both cells gives source lower bound zero and cost one, which is inconclusive.
Both calculations are valid for their stated constraint classes; only the
global allocation is sharp for (1). This is synthetic data, not a PDE receipt.

## 5. Validation and remaining analytic work

~~~sh
python3 -B research/test_ns11_integrated_global.py
python3 -B -O research/test_ns11_integrated_global.py
python3 -B -OO research/test_ns11_integrated_global.py
~~~

Thirteen tests pass in normal, `-O` and `-OO` runs (0.213, 0.124 and 0.096
seconds). They include
320 deterministic rational problem instances with one to four cells, each
checked by exhaustive enumeration of the piecewise-affine simplex vertices.
That oracle uses neither the heap nor the dual formula. Other tests cover
the one-cell reduction, negative lower masses, finite marginal prefixes,
constant/zero weights, zero and unused budgets, ties, source/weight scaling,
permutation, convexity in the budget, false certificates and the P1 fixture.
An independent reviewer derived the dual and repeated all thirteen tests.

The source constraints remain external proof obligations. In Q5, the complete
same-trajectory signed source, including pressure, swirl and both viscous
terms, needs compatible cell lower masses and a global negative-variation
cap. The opening lower bound, quadratic coefficient and observer regularity
must hold on the same horizon. The implementation leaves source-verification,
PDE realizability and Navier–Stokes blow-up flags false. This scalar receipt
does not provide an Appendix B certificate, a DSS profile, a stability
construction or a singular Navier–Stokes solution.
