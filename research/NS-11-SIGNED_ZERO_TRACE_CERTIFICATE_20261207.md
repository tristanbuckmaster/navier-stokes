# NS-11-SIGNED-ZERO: exact zero-trace certificates without an initial-value bound

Date: 2026-12-07 UTC

Evidence: R1 conditional analytic theorem and exact-rational reference checker.

Canonical repository: `MatthewUtzig/navier-stokes`, integration branch `main`.

Publication base: `a43073d9473473ad1b50ecf9db5f526ab5ce14c4`.

Task ownership was coordinated with the master chat. Only this note, the new
checker, and its dedicated tests belong to this task. The master maintains the
shared task ledger and proof graph.

## Result and relationship to the preceding receiver

The signed variable-coefficient Picone receiver used witnesses with endpoint
values 1 and 0 and compared their cost with a supplied initial lower bound.
This result uses **nonzero witnesses with both endpoint values zero**. Under
the same scalar Riccati hypotheses, their quadratic cost is strictly positive.
Consequently, one exact nonpositive upper bound for that cost contradicts
finite scalar continuation, independently of the initial scalar value.

The zero-cost case is useful. The preceding affine-direction search reports a
neutral null block as having no affine escape when that block has no boundary
coupling. The present theorem can still use the nonzero null vector. Neither
the previous inconclusive search result nor positive cost for a single witness
proves continuation.

Dependencies:

- `NS-11-SIGNED_VARIABLE_COEFFICIENT_PICONE_20261207.md` and
  `signed_picone.py`, merged by PR #1519 at
  `10e59b0243f6c1e54509aa3feed940b26783f0b9`.
- The reference evaluator's SHA-256 is
  `9d5a265fadc118040d8de56cff612292956d55ddde2ad0006538476e67653f66`.
- `signed_picone_direction.py`, merged by PR #1530 at
  `15e584555df17665ad349a99b46b67dc2b35f00c`, is used only in a regression
  illustrating the neutral-block distinction. Its SHA-256 is
  `6145f56998188bdff65604915033859544945c5695184e7fc047f8b9d439120c`.

The proof below is complete at the scalar level; it does not assume a result
about an actual Navier–Stokes trajectory.

## Theorem: strict positivity on the zero-trace space

Let `s < T` be finite real times. Suppose

\[
m\in AC([s,T]),\qquad a,f\in L^1(s,T),\qquad
a(t)\ge a_*>0\quad\hbox{a.e.},
\]

where all functions are real valued and `f` may have either sign. Assume

\[
m'(t)\ge a(t)m(t)^2+f(t)\quad\hbox{a.e. on }(s,T).
\tag{1}
\]

For every nonzero real `psi` in `H^1_0(s,T)`, define

\[
Q_{a,f}(\psi)
=\int_s^T\frac{|\psi'|^2}{a}\,dt
 -\int_s^T f\psi^2\,dt.
\]

Then

\[
Q_{a,f}(\psi)
\ge\int_s^T
\left(\frac{\psi'}{\sqrt a}+\sqrt a\,m\psi\right)^2dt
>0.
\tag{2}
\]

No sign condition or lower bound on `m(s)` is imposed.

### Proof

On a compact one-dimensional interval, `m` and the continuous representative
of `psi` are bounded. Their absolute continuity, `a,f in L1`, and
`1/a <= 1/a_*` make every displayed integral finite. In particular,
`a m` is integrable, `psi'/sqrt(a)` belongs to `L2`, and
`sqrt(a) m psi` belongs to `L2`.

Multiply (1) by `psi^2`. Integration by parts is legitimate for these
absolutely continuous functions. Both endpoint values of `psi` vanish, so

\[
-2\int_s^T m\psi\psi'\,dt
=\int_s^T m'\psi^2\,dt
\ge\int_s^T a m^2\psi^2\,dt+\int_s^T f\psi^2\,dt.
\]

Rearranging and completing the square proves the first inequality in (2).
Suppose its right-hand integral were zero. Its integrand is nonnegative, so

\[
\psi'=-a m\psi\quad\hbox{a.e.}
\]

The integrating factor

\[
E(t)=\exp\!\left(\int_s^t a(r)m(r)\,dr\right)
\]

is positive, bounded above and below away from zero, and absolutely
continuous, because `a m in L1`. Thus `(E psi)'=0` a.e. The zero trace
`psi(s)=0` implies `E psi=0` everywhere and hence `psi=0`, a contradiction.
This proves strict positivity. The assumption `m in AC([s,T])`, not merely
pointwise finiteness, supplies the integrability and integration-by-parts
properties used in the argument. QED.

Strict positivity for each nonzero witness is sufficient here. This note does
not assert a uniform coercivity constant on the full continuous `H1` space.

## Conservative rational cell certificate

Choose a finite rational mesh

\[
s=t_0<t_1<\cdots<t_N=T,\qquad h_i=t_{i+1}-t_i>0,
\]

and rational cell lower bounds `a_i > 0` and signed `f_i` satisfying

\[
a_i\le a(t),\qquad f_i\le f(t)
\quad\hbox{for a.e. }t\in(t_i,t_{i+1}).
\tag{3}
\]

For a nonzero continuous P1 witness with rational nodal values
`v_0=v_N=0`, define

\[
Q_h(v)=\sum_{i=0}^{N-1}
\left[
\frac{(v_{i+1}-v_i)^2}{a_i h_i}
-\frac{f_i h_i}{3}
 (v_i^2+v_i v_{i+1}+v_{i+1}^2)
\right].
\tag{4}
\]

The order directions in (3) give

\[
0<Q_{a,f}(\psi)\le Q_h(v).
\tag{5}
\]

Therefore an exact result `Q_h(v) <= 0` contradicts the existence of any
`m in AC([s,T])` satisfying (1) with these same-trajectory envelopes.
**Equality is accepted** in (4), because the first inequality in (5) is
strict. The identically zero nodal vector must be rejected: it has zero cost
but supplies no contradiction.

The test is sufficient and may be inconclusive. A positive result for one
witness does not certify every witness; positive definiteness on one P1 mesh
does not certify the full continuous space; and failure to find a witness
does not prove scalar continuation.

## Exact implementation and fixtures

`check_zero_trace(times, coefficient_lower, source_lower, values)` has no
initial-value argument. It validates exact rational inputs, endpoint values,
and nonzero witness data. Floats, booleans, malformed meshes, nonpositive
coefficient lower bounds, and more than 4096 cells are rejected by the same
reference validation used in `signed_picone.py`.

The production checker reuses the public endpoint-(1,0) evaluator through
exact polarization. With `v_b=(1,0,...,0)` and a zero-trace vector `v`,

\[
Q_h(v)=\frac{J_h(v_b+v)+J_h(v_b-v)}2-J_h(v_b).
\tag{6}
\]

This is an identity for the quadratic energy, so no second production cell
energy formula, floating-point tolerance, or eigenvalue approximation is
introduced. The cost takes O(N) rational arithmetic operations and O(N)
storage; rational bit lengths can grow. The dedicated tests independently
evaluate (4).

Two illustrative scalar fixtures are:

| Mesh | Coefficient bounds | Source bounds | Witness | Exact cost | Result |
| --- | --- | --- | --- | --- | --- |
| `(0, 1/2, 1)` | `(1, 1)` | `(16, 16)` | `(0, 1, 0)` | `-4/3` | Conditional noncontinuation |
| `(0, 1/2, 1)` | `(1, 1)` | `(12, 12)` | `(0, 1, 0)` | `0` | Conditional noncontinuation |
| `(0, 1/2, 1)` | `(1, 1)` | `(0, 0)` | `(0, 1, 0)` | `4` | Inconclusive |
| `(0, 1, 2, 3)` | `(1, 1, 1)` | `(-6, 6, -6)` | `(0, 1, 1, 0)` | `0` | Conditional noncontinuation |

In the last row the interior quadratic matrix is

\[
A=\begin{pmatrix}2&-2\\-2&2\end{pmatrix}.
\]

The boundary-to-interior coefficient is zero. Thus `(1,1)` is a neutral null
direction with zero affine pairing, and the affine-direction search has no
escape on that block. The zero-trace certificate still applies. Directly,
the first and last cells contribute 3 each and the middle cell contributes
-6, giving exact zero.

For the tent fixture with source `12 - epsilon`, `epsilon > 0`, the cost is
`epsilon/3 > 0`. The test deliberately uses `epsilon=10^-30`; the result
remains inconclusive. There is no tolerance-based promotion of a small
positive value to a certificate.

## Validation

From the canonical repository root:

```sh
PYTHONPATH=research python3 -m unittest discover -s research -p 'test_ns11_signed_picone*.py' -v
PYTHONPATH=research python3 -O -m unittest discover -s research -p 'test_ns11_signed_picone*.py' -v
PYTHONPATH=research python3 -OO -m unittest discover -s research -p 'test_ns11_signed_picone*.py' -v
PYTHONPATH=research python3 research/signed_picone_zero_trace.py
git diff --check
```

The dedicated suite contains 12 tests, including 60 deterministic rational
controls (seed 11007) comparing exact polarization with the independent cell
formula. It covers negative and exact-null witnesses, neutral null blocks,
the zero-vector rejection, conservative envelope directions, amplitude and
time-coordinate scaling, and malformed inputs. With the 12 reference and
12 affine-direction tests, the focused combined suite contains 36 tests.

The exact command outputs and X48 publication head are recorded in the PR.
Passing tests check finite arithmetic and input handling; they do not verify
the analytic hypotheses for a PDE solution.

## Remaining PDE obligations and next step

The theorem closes a scalar witness implication under stated assumptions.
It does not construct smooth divergence-free finite-energy data, verify a
specific unforced Navier–Stokes solution, prove a Q5 normalizer remains
positive, establish same-trajectory lower bounds (3), or show that failure of
this scalar continuation hypothesis forces PDE regularity breakdown. Every
receipt retains `same_trajectory_envelopes_verified=false` and
`navier_stokes_blowup_proved=false`.

The next substantive step is a same-trajectory Q5 source/normalizer estimate
that supplies admissible coefficient and signed-source lower bounds. The
zero-trace receiver can then test those bounds without also requiring an
initial scalar lower bound. Automated extraction of every neutral null
block is a separate search enhancement; this module verifies a supplied
nonzero witness exactly.
