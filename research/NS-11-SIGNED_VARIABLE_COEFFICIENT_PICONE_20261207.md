# NS-11-SIGNED — Signed, variable-coefficient Picone witnesses

Date: 2026-12-07 UTC  
Canonical repository: MatthewUtzig/navier-stokes  
Source base: eac072c6536f7c567d8b5c12815bd68cc04f792a  
Publication base: 5be3ccc09245ff6a6ba1b3ab4ba327e141d00aae  
Evidence: R1 conditional scalar theorem; exact-rational regression of a finite witness.
**No same-trajectory PDE source enclosure or Navier–Stokes blow-up theorem is supplied.**

## Research purpose and source dependencies

The source-pinned quartic Q5 identity in
[Q5_QUARTIC_MOMENT_RICCATI_GLOBAL_WEIGHT_NO_GO_20261207.md](Q5_QUARTIC_MOMENT_RICCATI_GLOBAL_WEIGHT_NO_GO_20261207.md)
(base above, Git blob 22e028e729e1199ef965c67bfa94e0946dad381b) has the form
\(m'=m^2+F\), with a favorable variance term and signed pressure, swirl and
viscous terms. Replacing all of \(F\) by a nonpositive debt bound can discard
useful positive contributions. This note gives an exact receiver that retains
them and accepts time-varying positive quadratic coefficients.

The earlier measure-debt result
[Q5_RICCATI_DISTRIBUTED_MEASURE_DEBT_EXTREMAL_20261205.md](Q5_RICCATI_DISTRIBUTED_MEASURE_DEBT_EXTREMAL_20261205.md)
on the same base treats a different, nonnegative-measure control problem.
The coefficient-weighted nonnegative-debt Picone argument in PR #1472,
head 8f4cd2209763133e09e88cac769a64746d628d96, is an audited source for the
constant-coefficient special case, not a merged dependency. The proof below
is self-contained. It adds signed source envelopes, measurable variable
coefficients, an exact tridiagonal receiver, and an explicit coercivity boundary.

The method is a standard Picone/Riccati completion of squares, not a new
general principle. For mathematical background see O. Došlý,
[The Picone identity for a class of partial differential equations](https://dml.cz/handle/10338.dmlcz/133959),
*Mathematica Bohemica* 127 (2002), 581–589, and L. Brasco and G. Franzina,
[Convexity Properties of Dirichlet Integrals and Picone-type Inequalities](https://arxiv.org/abs/1403.0280v2).
The specific scalar statement and implementation are proved here.

## 1. Conditional scalar theorem

Let \(s<T\), \(m\in AC([s,T])\) be finite, \(a\in L^1(s,T)\) with
\(a(t)\ge a_*>0\) almost everywhere, and \(f\in L^1(s,T)\), of either sign.
Assume
\[
m'(t)\ge a(t)m(t)^2+f(t)\qquad\text{a.e.}
\tag{1}
\]
For any real \(\phi\in H^1(s,T)\) with traces \(\phi(s)=1,\phi(T)=0\),
\[
\boxed{
m(s)\le J_{a,f}(\phi):=
\int_s^T\frac{|\phi'|^2}{a}\,dt-\int_s^T f\phi^2\,dt.
}
\tag{2}
\]
No sign assumption on \(m,\phi\), or \(f\) is needed. In particular, if a
certified lower bound \(m_*\le m(s)\) and one admissible witness satisfy
\(m_*>J_{a,f}(\phi)\), the finite scalar continuation (1) is impossible.

### Proof

One-dimensional \(H^1\) functions are bounded. Since \(m\) is bounded,
\(a\in L^1\), \(1/a\le1/a_*\), and \(f\in L^1\), all terms below are
integrable. Integration by parts gives
\[
\begin{aligned}
0\le\int_s^T\left(\frac{\phi'}{\sqrt a}
                   +\sqrt a\,m\phi\right)^2dt
&=\int_s^T\frac{|\phi'|^2}{a}\,dt+[m\phi^2]_s^T
  -\int_s^T(m'-am^2)\phi^2\,dt\\
&\le J_{a,f}(\phi)-m(s).
\end{aligned}
\]
This proves (2). There is no derivative of \(a\): rescaling \(m\) by a
time-dependent \(a\) and dropping the resulting derivative would be invalid,
and is unnecessary here.

## 2. Directed cell envelopes

Take a mesh \(s=t_0<\cdots<t_N=T\) and rational bounds \(a_i>0\), \(f_i\)
such that \(a(t)\ge a_i\) and \(f(t)\ge f_i\) on each cell.
For nodal values \(v_0=1,v_N=0\), let \(\phi\) be their continuous
piecewise-linear (P1) interpolant. With \(h_i=t_{i+1}-t_i\), define
\[
J_h(v)=\sum_{i=0}^{N-1}
\left[
\frac{(v_{i+1}-v_i)^2}{a_i h_i}
-\frac{f_i h_i}{3}
 (v_i^2+v_i v_{i+1}+v_{i+1}^2)
\right].
\tag{3}
\]
Then \(J_{a,f}(\phi)\le J_h(v)\), because \(1/a\le1/a_i\) and
\(-f\le-f_i\). Thus \(m_*>J_h(v)\) is a sufficient conditional scalar
contradiction. **Every coefficient and source bound must apply to the same
observable, solution, time coordinate and cells.** Bounds cannot be spliced
from different candidate solutions.

Positive \(f_i\) is favorable and contributes negative energy. Negative
\(f_i\) is adverse and contributes positive energy. Decreasing an \(a_i\)
or an \(f_i\) only raises the cost of a fixed witness. The module accepts
exact integers, rational strings and Fractions; floats, booleans, malformed
meshes and nonpositive coefficient bounds are rejected.

## 3. Exact minimization and the signed-potential boundary

The cell quadratic matrix is
\[
K_i=\frac1{a_i h_i}
\begin{pmatrix}1&-1\\-1&1\end{pmatrix}
-\frac{f_i h_i}{6}
\begin{pmatrix}2&1\\1&2\end{pmatrix}.
\tag{4}
\]
The assembled interior matrix is symmetric and tridiagonal. With nonpositive
\(f_i\), the derivative term makes it positive definite. With positive
\(f_i\), this may fail. Solving its stationarity equation without checking
positive definiteness need not yield a minimum.

The implementation performs exact rational \(LDL^T\) factorization of the
interior matrix and requires every pivot to be strictly positive before
returning a unique finite-dimensional minimum. A zero or negative pivot
raises NonCoerciveMeshError. An explicitly supplied witness remains valid
regardless of the matrix's sign and can still be checked by (3).

On an admitted mesh the solve uses \(O(N)\) rational arithmetic operations;
this is not a constant-bit-complexity claim. Rational numerators and
denominators may grow. The implementation bounds the supported mesh at
4096 cells. It performs no native compilation, runtime swapping, network
access, worker dispatch or automatic PDE acceptance.

A positive definite discrete matrix is **not** a proof of coercivity on
the full continuous \(H^1_0\) space. With one cell there are no interior
unknowns and the sole linear witness is valid even when the continuous
quadratic form is indefinite. Nested refinement lowers the P1 minimum
whenever both minimizations pass the positive-pivot test; a later failing
test does not invalidate earlier explicit witnesses.

## 4. Exact gain from retaining favorable source

Consider only the scalar fixture
\[
m'\ge m^2+1,\quad m(0)\ge3/4,\quad T=1.
\]
The global linear witness gives \(J=1-1/3=2/3\) and strict margin \(1/12\).
On two equal cells the exact optimum is
\[
v=(1,25/44,0),\qquad
J=\frac{343}{528},\qquad
\frac34-J=\frac{53}{528}>0.
\tag{5}
\]
The single interior pivot is \(11/3>0\). The exact expansion is
\[
J(1,v,0)=\frac{11}{6}-\frac{25}{6}v+\frac{11}{3}v^2
       =\frac{343}{528}+\frac{11}{3}(v-25/44)^2.
\]
If the positive source is discarded, \(f\) is replaced by zero. The best
continuous witness then has cost 1 by Cauchy–Schwarz, so the same initial
lower bound \(3/4\) does not trigger that weakened receiver. This is a
strictly stronger conditional test, not an NS trajectory or simulation.

As a noncoercive control, take \(a=1,f=16\) on two half-cells. The interior
pivot is \(-4/3\), so automatic minimization is rejected. The explicit
witness \(v=(1,10,0)\) still has exact cost \(-602/3\) and proves a
conditional contradiction for \(m(0)\ge0\). This distinguishes valid
witness verification from an invalid claim of a convex minimum.

For variable \(a\in L^2(s,T)\) and \(f=0\), the exact continuous optimum is
\(1/\int_s^T a\), attained by
\(\phi(t)=1-\int_s^t a/\int_s^T a\). Piecewise-constant \(a\) makes this
a P1 function. The checker tests this independent closed-form identity,
time-coordinate invariance, observable rescaling, signed-envelope
monotonicity, mesh refinement, and zero/negative pivot rejection.

## 5. Q5 interface and remaining proof obligations

For the pinned quartic identity, choose \(a=1\) and use a proved lower
envelope for the **entire**
\[
F=7\operatorname{Var}_4(A)+\langle\Pi-\eta^2\rangle_4
+\frac{8\nu}{Z}\int\eta^3\nabla A\cdot\nabla\eta\,d\mu_5
+\frac{12\nu}{Z}\int(A+m)\eta^2|\nabla\eta|^2\,d\mu_5.
\]
One may retain positive variance only when every adverse term is also
controlled. This receiver supplies neither those bounds nor a positive
normalizer \(Z\) on an actual trajectory. Smooth admissible initial data,
same-solution evolution, pressure and viscous enclosures, and a transfer
from failure of finite scalar continuation to PDE breakdown remain open.

The result is R1 at the scalar analytic level. The tests establish exact
finite-dimensional arithmetic consistency, not interval verification of a
PDE certificate or an end-to-end blow-up result. JSON receipts deliberately
keep same_trajectory_envelopes_verified=false and
navier_stokes_blowup_proved=false, even with a strict scalar margin.

## Reproduction

From the repository root:
~~~sh
python3 research/test_ns11_signed_picone.py
python3 -O research/test_ns11_signed_picone.py
python3 -OO research/test_ns11_signed_picone.py
python3 research/signed_picone.py
~~~

The demonstration prints exact fractions and conditional status. Unit tests
remain active under Python optimization because they use unittest assertions.
