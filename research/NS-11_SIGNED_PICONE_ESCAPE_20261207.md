# NS-11 — Constructive signed Picone witnesses beyond coercivity

**Task:** NS-11-SIGNED-ESCAPE-20261207
**Date:** 2026-12-07 UTC
**Canonical base:** `127bee1870d65d5d2b6a7ab39c72e8c438470e2a`
**Evidence:** R1 conditional scalar theorem, independently reviewed at R2;
exact finite arithmetic, no PDE certificate.
**No same-trajectory PDE source envelope or Navier–Stokes blow-up proof is supplied.**

## 1. Result and relation to the Q5 route

The signed Riccati receiver below retains favorable source contributions.
Its finite piecewise-linear (P1) quadratic form can become indefinite when
the positive source is large. At that point a convex-minimization routine
must stop claiming a minimum, but witness construction need not stop.
This contribution gives an exhaustive exact tridiagonal alternative:

1. Return an attained finite P1 minimum, allowing harmless null modes.
2. Produce a negative-curvature direction and a finite rational witness of
   arbitrarily low cost.
3. Produce a null direction with nonzero affine coupling, which likewise
   yields a finite rational witness of arbitrarily low cost.

Every constructed witness is independently re-evaluated through its cell
integral. The algorithm uses O(N) rational arithmetic operations; it makes
no constant-bit-complexity claim. A refinement argument also proves that,
for fixed piecewise-constant rational envelopes, any strict continuous
Picone witness is eventually detected on a sufficiently fine nested mesh.

The Q5 input is the identity in
[Q5_QUARTIC_MOMENT_RICCATI_GLOBAL_WEIGHT_NO_GO_20261207.md](Q5_QUARTIC_MOMENT_RICCATI_GLOBAL_WEIGHT_NO_GO_20261207.md),
at the base above, Git blob `22e028e729e1199ef965c67bfa94e0946dad381b`.
It has the form `m'=m^2+F`, with favorable variance and signed pressure,
swirl and viscous contributions. The current task only supplies a receiver
for a proved lower envelope of the entire source `F`.

Related open work at inspection: PR #1472, head
`8f4cd2209763133e09e88cac769a64746d628d96`, treats coefficient-weighted
nonnegative debt; PR #1476, head
`364470f6d4093139240682693ffa3922297f6c06`, treats the continuum
transfer-matrix threshold for nonnegative debt. Neither is a required
dependency. The prior unpublished `NS-11-SIGNED` draft motivated this
extension; no function is imported from that draft. The theorem and code
here are self-contained and do not change either open PR.

Completion of squares and Picone identities are standard methods, not a
new general principle. Background: O. Došlý,
[The Picone identity for a class of partial differential equations](https://dml.cz/handle/10338.dmlcz/133959),
*Mathematica Bohemica* 127 (2002), 581–589; L. Brasco and G. Franzina,
[Convexity Properties of Dirichlet Integrals and Picone-type Inequalities](https://arxiv.org/abs/1403.0280v2).

## 2. Conditional scalar inequality

Let `s<T`. Suppose `m` is a finite real absolutely continuous function on
`[s,T]`, `a,f` belong to `L^1(s,T)`, and `a>=a_*>0` almost everywhere.
Assume

\[
m'(t)\ge a(t)m(t)^2+f(t)\quad\text{for a.e. }t\in(s,T).
\tag{1}
\]

For every real `phi` in `H^1(s,T)` with traces `phi(s)=1`, `phi(T)=0`,

\[
m(s)\le J_{a,f}(\phi)
:=\int_s^T\frac{|\phi'|^2}{a}\,dt-\int_s^T f\phi^2\,dt.
\tag{2}
\]

There is no sign condition on `m`, `phi`, or `f`. Indeed, all terms are
integrable because `m` and `phi` are bounded and `1/a<=1/a_*`. Integration
by parts gives

\[
\begin{aligned}
0&\le\int_s^T\left(\frac{\phi'}{\sqrt a}+\sqrt a\,m\phi\right)^2dt\\
&=\int_s^T\frac{|\phi'|^2}{a}\,dt-m(s)
  -\int_s^T(m'-am^2)\phi^2\,dt\\
&\le J_{a,f}(\phi)-m(s).
\end{aligned}
\]

No derivative of `a` is taken. If a certified lower bound `m_*<=m(s)`
satisfies `m_*>J_{a,f}(phi)`, finite continuation with (1) across the whole
closed interval is impossible. The checker deliberately requires a strict
margin. An equality input is reported as inconclusive, so it cannot be
misread as a strict-before-`T` claim. Failure of this sufficient check gives
no regularity conclusion.

## 3. Directed cell bounds and the exact finite problem

Let `s=t_0<...<t_N=T` and suppose that on cell `i`,
`a(t)>=a_i>0` and `f(t)>=f_i`, with rational nodes and bounds. A continuous
P1 witness with nodal values `v_0=1`, `v_N=0` has conservative cost

\[
J_h(v)=\sum_{i=0}^{N-1}\left[
\frac{(v_{i+1}-v_i)^2}{a_i h_i}
-\frac{f_i h_i}{3}(v_i^2+v_i v_{i+1}+v_{i+1}^2)
\right],\qquad h_i=t_{i+1}-t_i.
\tag{3}
\]

Since `1/a<=1/a_i` and `-f<=-f_i`, (2) implies `m(s)<=J_h(v)`.
Positive `f_i` is favorable and negative `f_i` is adverse. Weakening a
coefficient or source lower bound only increases the cost of a fixed
witness. All bounds must concern the same scalar observable, same
solution, same time coordinate and same cells.

The cell matrix is

\[
K_i=\frac1{a_i h_i}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}
-\frac{f_i h_i}{6}\begin{pmatrix}2&1\\1&2\end{pmatrix}.
\tag{4}
\]

After fixing the endpoint values, write the interior vector as `x` and
the affine quadratic form as `c+2 b^T x+x^T A x`. The rational symmetric
matrix `A` is tridiagonal. Convexity is not assumed.

## 4. Exact constructive alternative

At a current elimination step, denote the first remaining diagonal by
`d`, its coupling to the next coordinate by `e` (zero if absent), and the
first remaining linear coefficient by `b`. Earlier positive coordinates
have already been eliminated by completion of squares.

**Positive pivot.** If `d>0`, use

\[
d x^2+2x(ey+b)
=d\left(x+\frac e d y+\frac b d\right)^2
-\frac{e^2}{d}y^2-\frac{2eb}{d}y-\frac{b^2}{d}.
\tag{5}
\]

This gives the next tridiagonal Schur complement and affine coefficient.

**Negative pivot.** If `d<0`, set the current directional coordinate to
one and all subsequent ones to zero. Back-substitute through earlier
positive squares, using `z_j=-(e_j/d_j)z_(j+1)`. The resulting homogeneous
direction has `z^T A z=d<0`.

**Zero pivot with a nonzero following coupling.** If `d=0` and `e!=0`,
set the next directional coordinate to

\[
t=-\frac e{|d_{\rm next}|+1},
\]

with the current coordinate one and subsequent coordinates zero. Its
remaining quadratic value is

\[
2et+d_{\rm next}t^2
=\frac{e^2}{(|d_{\rm next}|+1)^2}
\left[d_{\rm next}-2(|d_{\rm next}|+1)\right]<0.
\tag{6}
\]

The same backward substitution gives a rational negative direction in
the original coordinates. A zero leading pivot therefore must not be
treated as positive semidefiniteness.

**Isolated zero pivot.** If `d=e=0`, the coordinate contributes `2bx`.
For `b!=0`, its homogeneous direction lies in the nullspace of `A` and
has a nonzero affine slope, so the objective is unbounded below. For
`b=0`, the coordinate is free; set it to zero and continue with the next
block. This last case matters: a zero pivot does not by itself imply an
unbounded affine objective.

These cases are exhaustive. If no escape occurs, all remaining terms
are nonnegative completed squares or free zero coordinates. Setting each
square to zero by reverse substitution returns an attained global minimum
in the finite P1 space. If an escape occurs, extend its direction by zero
endpoint values and take any fixed admissible base witness `v`.

Its exact line cost is

\[
J_h(v+\lambda z)=C+L\lambda+Q\lambda^2.
\tag{7}
\]

For `Q<0`, choose the sign of integer `lambda` so `L lambda<=0`, and set

\[
|\lambda|=1+\left\lfloor
\sqrt{\frac{\max(C-m_*,0)}{-Q}}
\right\rfloor.
\tag{8}
\]

The integer square root is evaluated exactly, without floating point.
Then `J_h(v+lambda z)<m_*`. For `Q=0`, `L!=0`, choose the decreasing sign
and

\[
|\lambda|=1+\left\lfloor\frac{\max(C-m_*,0)}{|L|}\right\rfloor.
\tag{9}
\]

This again gives a strict finite witness. Consequently the implementation
finds a strict witness whenever one exists in the supplied finite P1
space. The final certificate is the rational nodal vector and its directly
evaluated cost, independent of any claimed optimizer or matrix inertia.

## 5. Refinement completeness with fixed envelopes

Fix a rational mesh and piecewise-constant rational functions `a_i>0`,
`f_i` on its cells. Repeatedly subdivide each cell, retaining the same
bounds on its subcells and letting the largest cell length tend to zero.
The P1 spaces are nested, so their minima, allowing the value `-infinity`,
are nonincreasing.

If some real `phi` in `H^1(s,T)` with the required traces has
`J_(a_i,f_i)(phi)<m_*`, then a sufficiently fine rational P1 witness also
has strict cost below `m_*`. To prove this, the nodal P1 interpolants
converge to `phi` in `H^1`: their derivatives are the cell averages of
`phi'`, which converge in `L^2`, and the fixed left endpoint recovers the
functions. In one dimension this also gives uniform convergence. The
derivative coefficient `1/a_i` is bounded, and `f_i` is integrable, so
both terms in `J` converge. The strict gap persists under a sufficiently
small perturbation of the finitely many interior nodal values to rational
numbers. Section 4 then finds a strict witness on that mesh.

This is a mathematical eventual-detection result, not a universal finite
stopping bound. The implementation caps a single call at 4096 cells and
does not run an automatic unbounded refinement loop. Nor does the theorem
assert that an arbitrary coarse lower envelope will improve under
refinement; it keeps the envelope functions fixed.

## 6. Exact controls and a refinement gain

All examples are scalar fixtures, with `a=1`.

| Mesh / source | Exact affine cost | Consequence |
| --- | --- | --- |
| Two half-cells, `f=16` | `J(1,v,0)=-(2+20v+4v^2)/3` | Negative curvature `-4/3`; for `m_*=-100`, the constructor returns `v=9`, cost `-506/3`, margin `206/3`. |
| Two half-cells, `f=12` | `J(1,v,0)=-6v` | Zero quadratic pivot but nonzero affine slope; `v=17` gives cost `-102`, margin `2` for `m_*=-100`. |
| Two unit cells, sources `(-6,12)` | `J(1,v,0)=3` | Harmless null mode; there is no unbounded decrease and `m_*=3` remains inconclusive under the strict-margin convention. |
| Two half-cells, `f=1` | `J=343/528+(11/3)(v-25/44)^2` | Recovers the ordinary convex minimum exactly. |

For `f=11`, `T=1`, `m_*=-1000`, one and two equal cells have finite
minima `-8/3` and `-1217/48`, so neither gives a strict witness.
On four equal cells the homogeneous rational direction
`z=(0,1,3/2,1,0)` has

\[
\int_0^1|z'|^2=10,\qquad
\int_0^1z^2=\frac{23}{24},\qquad
J(z)=10-11\frac{23}{24}=-\frac{13}{24}<0.
\]

The form is therefore unbounded below and the constructor produces a
strict witness. Refinement has crossed the coercivity boundary; the
correct next operation is constructive escape, not a claimed convex
minimum or abandonment of the scalar receiver.

With zero source and piecewise-constant positive `a`, the exact continuum
minimum is `1/integral a`, attained by
`phi(t)=1-integral_s^t a/integral_s^T a`. The checker recovers this P1
solution exactly. Conversely, one cell can have a finite P1 minimum even
when the continuous quadratic form is indefinite. A finite P1 minimum is
never reported as continuous coercivity or PDE regularity.

## 7. Implementation, validation and remaining implication

Files: `research/signed_picone_escape.py` and
`research/test_signed_picone_escape.py`. The public `witness_cost` function
checks a supplied witness separately from `construct_witness`. Input is
restricted to exact integers, Fractions and rational strings; floats,
booleans, nonpositive coefficient bounds and invalid meshes are rejected.
All safety checks remain active under Python optimization.

Reproduction from the repository root:

```sh
python3 -B -m unittest research.test_signed_picone_escape -v
python3 -B -O -m unittest research.test_signed_picone_escape -q
python3 -B -OO -m unittest research.test_signed_picone_escape -q
python3 -B research/signed_picone_escape.py
git diff --check
```

The 14 tests include the exact controls above, a positive-prefix
back-projection, a harmless zero mode followed by a negative block, the
zero-source continuum solution, 125 signed-potential combinations,
time/observable rescaling, directed-envelope monotonicity and input
rejection. These are arithmetic and software checks, not interval
enclosures of a Navier–Stokes trajectory or formal verification.

An independent agent reviewed the scalar proof and exhaustive pivot cases,
and reproduced 64 source triples from `{-6,0,6,12}` on three unit cells
with SymPy 1.14.0. That oracle symbolically integrates the cell functions,
uses principal minors to check positive semidefiniteness, and checks whether
the linear coefficient lies in the matrix range by augmented rank. It
does not reuse the tridiagonal classification. All classifications and
directly integrated witness costs matched. The optional review script is
`research/check_signed_picone_escape_sympy.py`, run with
`python3 -B research/check_signed_picone_escape_sympy.py`; SymPy is not a
dependency of the receiver or its standard-library test suite.

The Q5 route still needs smooth admissible initial data, one actual
solution, a positive normalizer, and same-trajectory lower envelopes for
the full signed source, including all pressure, swirl and viscous terms.
It must also prove that the scalar observable stays finite under the
PDE continuation hypothesis, so a scalar contradiction transfers to
breakdown of that same PDE solution. No test or mesh search here supplies
any of these missing implications. Every JSON receipt keeps
`same_trajectory_envelopes_verified=false` and
`navier_stokes_blowup_proved=false`.

The standard-library suite completes in well below one second; the optional
symbolic review takes approximately three seconds. This is not a
measured CPU bottleneck, and replacing exact Fraction arithmetic with
unverified native floating point would weaken the receiver. No Zig port,
fleet dispatch, cross-node artifact transfer or runtime swap is performed
by this task.
