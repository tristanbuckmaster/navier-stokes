# NS-11-ZERO-SEARCH: complete finite P1 zero-trace witness search

Date: 2026-12-07 UTC. Scope coordinated with the master chat; independent
math, fleet and kernel tasks own different files.

Canonical base: `966f670d4a07e538b20a5cc96c2cd62b5f8c0d33` in
`MatthewUtzig/navier-stokes`.

Evidence: R1 finite-dimensional theorem and conditional scalar application;
exact-rational regression. No actual Navier--Stokes trajectory is supplied.

## 1. What this adds

The existing zero-trace receiver can verify a supplied nonzero witness with
nonpositive cost. This contribution constructs such a witness **if and only
if one exists in a specified continuous piecewise-affine space**. Unlike the
affine-endpoint escape search, it accepts neutral null directions without any
boundary coupling or initial-value lower bound.

Bounded dyadic refinement then searches nested spaces without changing the
supplied coefficient/source envelopes. An unlimited mathematical version of
that search eventually detects every strictly negative continuum direction
for those fixed piecewise-constant envelopes. The actual implementation has
explicit cell/refinement limits; exhausting either is inconclusive.

## 2. Definitions and scalar hypotheses

Let `t_0 < ... < t_N` be a finite rational mesh, `h_i=t_(i+1)-t_i`, and let
`a_i > 0` and `f_i` be rational constants. Sources may have either sign. Write
`a_h=a_i`, `f_h=f_i` on cell `I_i`, and define

\[
Q_h(\psi)=\int_{t_0}^{t_N}
 \left(\frac{|\psi'|^2}{a_h}-f_h\psi^2\right)\,dt.
\tag{1}
\]

Let `V_h` be the real continuous P1 functions on this mesh with both endpoint
traces zero. A vector of nodal values `v_0=v_N=0` has exact cost

\[
Q_h(v)=\sum_{i=0}^{N-1}
\left\{\frac{(v_{i+1}-v_i)^2}{a_i h_i}
 -\frac{f_i h_i}{3}(v_i^2+v_iv_{i+1}+v_{i+1}^2)\right\}.
\tag{2}
\]

For the conditional scalar consequence, assume on the closed interval that
`m` is absolutely continuous, `a,f` are integrable, `a >= a_* > 0`, and

\[
m'\ge am^2+f\quad\text{a.e.},\qquad
a\ge a_i,\quad f\ge f_i\quad\text{a.e. on }I_i.
\tag{3}
\]

The exact trajectory, its regularity, and these envelopes are assumptions,
not outputs of the search. Neither a lower bound on `m(t_0)` nor a positive
sign for `m` is required.

### Scalar contradiction, including exact zero

For a nonzero `psi in V_h`, multiply (3) by `psi^2` and integrate by parts:

\[
\begin{aligned}
Q_{a,f}(\psi)
&=\int\frac{|\psi'|^2}{a}-\int f\psi^2\\
&\ge\int\frac{(\psi'+am\psi)^2}{a}>0.
\end{aligned}
\tag{4}
\]

To justify strictness, if the square vanished, then
`psi'=-am psi` almost everywhere. Since `m` is bounded and `a in L1`, an
absolutely continuous integrating factor and `psi(t_0)=0` force `psi=0`.
The actual energy satisfies `Q_(a,f)(psi) <= Q_h(psi)` by the envelope
directions in (3). Thus a nonzero exact witness with `Q_h <= 0` contradicts
finite scalar continuation. A zero witness is never admissible.

## 3. Complete finite search theorem and proof

**Theorem.** For the data above, `find_zero_trace_witness` returns a nonzero
rational vector with cost at most zero exactly when such a real vector exists
in `V_h`. Otherwise it reports positive definiteness of this finite P1 form
(or no interior variables when `N=1`).

**Proof.** Let `A` be the symmetric tridiagonal matrix of (2) on the interior
nodes. Define cell quantities

\[
k_i=1/(a_i h_i),\qquad p_i=-f_i h_i/3.
\]

Cell `i` contributes `k_i+p_i` to each adjacent diagonal and
`-k_i+p_i/2` to its off-diagonal. Delete the endpoint rows and columns.

Perform exact LDL elimination in node order while all previous pivots are
positive. In interior indexing, with diagonal `b_j` and off-diagonal `c_j`,

\[
d_1=b_1,\qquad \ell_j=c_{j-1}/d_{j-1},\qquad
d_j=b_j-\ell_jc_{j-1}.
\tag{5}
\]

If every pivot is positive, `A=L D L^T` is positive definite, so no nonzero
real vector has nonpositive cost. Otherwise let `j` be the first pivot with
`d_j <= 0`. All divisions used to reach it have positive denominators. Set

\[
v_j=1,\quad v_i=0\ (i>j),\qquad
v_i=-\ell_{i+1}v_{i+1}\quad(i=j-1,\ldots,1).
\tag{6}
\]

The leading `j`-node factorization gives `L^T v=e_j`, so
`v^T A v=d_j<=0`. Couplings beyond `j` contribute zero. All entries are
rational and `v_j=1`, so the vector is admissible and nonzero. Conversely,
if the matrix were not positive definite, the all-positive outcome would be
impossible. This proves completeness, including singular and disconnected
blocks. The implementation stops before dividing by a zero pivot. QED.

Each proposal is then independently evaluated by the existing public
`check_zero_trace` receiver. Its cost must equal the proposed pivot exactly;
otherwise the search raises an arithmetic error. The search does not change
the existing reference evaluator.

The arithmetic-operation count and storage are O(N); this is not a bit-time
bound. Rational numerator/denominator sizes may grow. The current research
fixture and tests are subsecond; no Python-to-Zig port is justified by them.

## 4. Dyadic completeness for strict continuum negativity

Fix the original rational envelopes `a_h,f_h`. Bisect every original cell
repeatedly and copy its bounds unchanged to its children. Denote the nested
zero-trace spaces by `V_k`. There is no claim that refinement improves the
physical source/coefficient estimates.

**Theorem.** If some real `u in H1_0(t_0,t_N)` satisfies `Q_h(u)<0`, then
some finite dyadic level has a rational P1 vector of negative cost, and the
complete finite search finds a nonpositive witness by that level.

**Proof.** In one dimension, `u` has an absolutely continuous representative.
Its nodal interpolant `I_k u` has derivative equal to the cell average of
`u'`. These averages converge to `u'` in L2 as the largest cell width tends
to zero: approximate `u'` in L2 by a continuous function, whose cell averages
converge uniformly; averaging is an L2 contraction. The common zero endpoint
and Cauchy--Schwarz imply uniform and L2 convergence of `I_k u` to `u`.

The fixed functions `1/a_h` and `f_h` are bounded. Therefore

\[
|Q_h(v)-Q_h(u)|\le
\|1/a_h\|_\infty\|v'-u'\|_2(\|v'\|_2+\|u'\|_2)
+\|f_h\|_\infty\|v-u\|_2(\|v\|_2+\|u\|_2)
\tag{7}
\]

tends to zero for `v=I_k u`. Strict negativity persists for some finite `k`.
On that fixed mesh, the quadratic form is continuous in its finitely many
nodal values; rational interior values are dense, so rational perturbations
retain the strict negative sign. Section 3 then applies. QED.

This argument does not guarantee detection of a continuum direction whose
cost is exactly zero. It does not give a computable level without further
regularity and margin estimates. It also does not turn finitely many positive
P1 matrices into a proof of continuum positivity. For general background on
P1 interpolation/convergence, see the author-maintained [finite-element
course, convergence chapter](https://finite-element.github.io/L5_convergence.html);
the one-dimensional argument needed here is supplied in full above.

## 5. Exact regression demonstrating why refinement matters

On `[0,1]`, choose `a_h=1`, `f_h=10`. A single cell has no nonzero P1
zero-trace function. The two-cell and four-cell matrices are positive
definite. Eight cells produce the exact negative pivot/cost

\[
-\frac{1703113980022}{175163479402629}<0.
\]

The returned rational witness is independently evaluated, so no approximation
to pi, eigenvalue tolerance, numerical integrator, or initial scalar value is
needed. This is a synthetic scalar noncontinuation fixture, not measured PDE
data. It is also a concrete counterexample to interpreting a positive coarse
P1 matrix as continuum positivity.

Additional exact fixtures cover a neutral disconnected null block and a zero
pivot with nonzero following coupling. Both already suffice for the zero-trace
theorem; an affine-endpoint search may treat them differently.

## 6. Dependencies and validation

Dependencies are the canonical `signed_picone.py` and
`signed_picone_zero_trace.py` at the base SHA above. The zero-trace theorem
was merged in PR #1541, merge
`9c2d04e1bb4afdbe23c9eac24b8e3c4ac4ee4e7d`. This task neither changes nor
claims authorship of that theorem.

Commands from the repository root:

```sh
PYTHONPATH=research python3 -m unittest discover -s research -p 'test_ns11_zero_search.py' -v
PYTHONPATH=research python3 -O -m unittest discover -s research -p 'test_ns11_zero_search.py' -v
python3 research/signed_picone_zero_search.py
PYTHONPATH=research python3 -B research/audit_ns11_zero_search.py
git diff --check
```

The 12 tests include 100 deterministic mixed-sign rational problems. A dense
matrix is assembled independently by polarization of direct cell energies,
and its leading determinants are evaluated using the Leibniz permutation
formula, not LDL elimination. Sylvester's criterion independently checks the
finder's completeness decision. Every returned witness also receives a
separate direct cell-energy check. Input types, exact-zero sensitivity,
refinement caps, source discontinuities, null blocks and output scope flags
are covered.

An independent reviewer also supplied `audit_ns11_zero_search.py`: it checks
all 1,548 combinations with two to four unit cells, each coefficient in
`{1,2}` and each signed source in `{-6,0,6}`. It uses dense energy
polarization and a row-pivoted Gaussian determinant oracle, separate from
both the production LDL recurrence and the unit suite's Leibniz oracle.
All verdicts and exact witness/pivot energies agree. Root independently
replayed this audit. On X48, the 12 search tests passed together with 53
kernel/good-start tests in a source-hash-bound, one-CPU validation bundle.

## 7. Remaining proof obligations

This contribution closes a finite witness-discovery gap. It does not supply
same-trajectory pressure, curvature, strain or Fisher estimates; construct an
exact DSS profile; prove that the chosen scalar observable stays defined; or
connect an actual scalar contradiction to a smooth finite-energy unforced
Navier--Stokes solution. Those PDE obligations remain decisive. No P=NP
statement follows from this specialized O(N)-arithmetic search.
