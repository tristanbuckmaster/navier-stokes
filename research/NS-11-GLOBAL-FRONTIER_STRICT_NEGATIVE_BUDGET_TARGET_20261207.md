# NS-11-GLOBAL-FRONTIER: an exact strict negative-source budget target

Date: 2026-12-07 UTC

Task: NS-11-GLOBAL-FRONTIER, assigned by the master research session after merging NS-11-INTEGRATED-GLOBAL.

Source pin: merged GLOBAL commit `c115776f148d1fdfd4fb4b89a4a1b6660830ec61`; `research/signed_picone_global.py` and its merged exact-rational signed and integrated receiver dependencies. This note uses the finite primal-dual theorem established in `NS-11-INTEGRATED-GLOBAL_NEGATIVE_MASS_ALLOCATION_20261207.md` and the scalar continuation theorem in `NS-11-SIGNED_VARIABLE_COEFFICIENT_PICONE_20261207.md`. The curvature adapter used in Section 5 was merged as `a43073d9473473ad1b50ecf9db5f526ab5ce14c4`.

Evidence: R1 conditional finite allocation theorem and proof; R2 independent exact rational regression. No same-trajectory input budget, witness optimizer, Navier–Stokes blowup, or regularity theorem is supplied.

## 1. The analytic question made quantitative

For a fixed P1 witness, suppose cell source data are

\[
\int_{I_i}F\ge L_i,\qquad
\sum_i\int_{I_i}F_-\le D,
\]

with finite rational nonnegative bounds
\(0\le l_i\le\phi^2\le u_i\). Let \(K\) be the already checked kinetic witness cost and \(m_*\) the supplied initial lower bound. The existing global receiver computes

\[
G(D)=\min_{n_i\ge0,\,\sum_i n_i\le D}
\sum_i\bigl[l_i\max(0,L_i+n_i)-u_i n_i\bigr].
\]

Its strict scalar margin is

\[
M(D)=m_*-K+G(D).
\]

This work determines the entire set of budgets \(D\ge0\) for which this fixed receiver has \(M(D)>0\). The answer has exactly three forms: the empty set, all nonnegative budgets, or \([0,D_{\rm crit})\) for an exact positive rational threshold. In the finite case the endpoint has **zero**, not positive, margin.

The result is a target for future analytic estimates. It does not prove that a PDE supplies the source bounds, and an inconclusive receiver at or above the threshold does not establish regularity or exclude some other blowup argument.

## 2. Structure of the adverse allocation

Set

\[
A=\sum_i l_i\max(0,L_i),\quad
\tau_i=\max(0,-L_i),\quad v_i=u_i-l_i,\quad v_* =\max_i v_i,
\]

\[
M_0=m_*-K+A.
\]

The benefit to the adverse source from assigning negative mass \(n\) to cell \(i\) is

\[
b_i(n)=v_i n+l_i\min(n,\tau_i).
\]

It is nonnegative, nondecreasing, and concave, with slope \(u_i\) until \(n=\tau_i\), then slope \(v_i\). Thus

\[
M(D)=M_0-\max_{n_i\ge0,\,\sum_i n_i\le D}\sum_i b_i(n_i).
\]

In particular \(M\) is continuous, nonincreasing, and convex. Increasing the allowed negative-source budget cannot improve the worst-case margin.

For any \(\lambda\ge v_*\), the existing exact dual inequality gives

\[
M(D)\ge C(\lambda)-\lambda D,\qquad
C(\lambda)=M_0-\sum_i\tau_i\max(0,u_i-\lambda).
\tag{1}
\]

Equality is obtained by the existing global allocation solver with a feasible allocation and a suitable dual slope. Equation (1) is a lower bound even when the inputs are loose weight envelopes; sharpness as an infimum over actual arbitrary \(L^1\) source functions additionally uses the essential-extrema and nonatomic-cell hypotheses in the GLOBAL note.

## 3. Complete classification, including degenerate cases

### 3.1 No strict-positive budget

If \(M_0\le0\), then \(M(D)\le M(0)=M_0\le0\) for every \(D\ge0\). There is no strict certificate even at zero budget. In particular, equality \(M_0=0\) belongs to this case.

### 3.2 Unlimited budgets

If \(v_*=0\), all weights are constant on their respective envelope intervals, and the total available adverse benefit is bounded by

\[
B_{\max}=\sum_i u_i\tau_i.
\]

Every positive-gain finite segment can be filled with finite mass, so this upper bound is attained in the finite allocation problem. Therefore

\[
M(D)\ge M_\infty:=M_0-B_{\max}.
\]

When \(M_\infty>0\), every nonnegative budget has strict margin. This also covers the completely zero-weight case with \(M_0>0\), for which there are no positive slope candidates at all.

The inequality must be strict. If \(M_\infty=0<M_0\), the margin first reaches zero at a finite budget and then remains zero. Zero-gain cells, even with large \(\tau_i\), do not postpone that first zero.

### 3.3 A finite exact threshold

In every remaining case with \(M_0>0\), there is a finite first zero \(D_{\rm crit}>0\). An equivalent exact expression is

\[
\boxed{
D_{\rm crit}=\max_{\lambda\in\Lambda,\,\lambda>0}
\frac{C(\lambda)}{\lambda},\qquad
\Lambda=\{v_*\}\cup\{u_i:u_i\ge v_*\}.
}
\tag{2}
\]

There is at least one positive candidate in this case. At the largest initial marginal gain, the finite-prefix penalty in \(C\) is zero, so its ratio is positive. Between consecutive breakpoints \(u_i\), the numerator is affine in \(\lambda\), and its ratio with \(\lambda\) is monotone or constant. For \(\lambda\ge\max_i u_i\), the ratio is \(M_0/\lambda\). Thus positive endpoints suffice. If \(v_*=0\), the omitted zero-slope line has value \(M_\infty\le0\) in the finite case; it cannot support a positive margin. When \(M_\infty=0\), the ratio is constant on the lowest positive-slope interval, so that case is also covered by (2).

The implementation finds the same boundary by consuming the currently largest available marginal benefit until the accumulated benefit equals \(M_0\). It exposes a cell's tail only after exhausting that cell's finite prefix. There are at most one removal per finite prefix and one final partial or unbounded segment. The arithmetic-operation count is \(O(N\log N)\); this does not assert constant bit cost for rational operations.

## 4. A small independent frontier certificate

The search is followed by a separate checker. A finite certificate consists of:

- a proposed \(D_c>0\);
- a feasible allocation \(n_i\ge0\), \(\sum_i n_i\le D_c\);
- a dual slope \(\lambda\ge v_*\) with **\(\lambda>0\)**;
- exact primal-dual equality for \(G(D_c)\);
- exact zero margin \(m_*-K+G(D_c)=0\).

The checker calls the independently implemented GLOBAL allocation verifier, not the frontier search. The certificate proves the whole interval:

For \(0\le D<D_c\), the same dual line in (1) gives

\[
M(D)\ge\lambda(D_c-D)>0.
\]

For \(D\ge D_c\), the boundary allocation remains feasible, so the minimized source cost cannot increase, and \(M(D)\le0\). Consequently \(D_c=D_{\rm crit}\). A zero-slope boundary certificate is deliberately rejected because it does not prove positivity below the boundary.

The empty and unlimited classifications have separate direct checks from Sections 3.1 and 3.2. All comparisons use exact rationals. Python optimization modes cannot remove any acceptance condition; no acceptance gate is an `assert`.

## 5. Concrete Picone target and the curvature interface

Use the two cells of \([0,1]\) with knot \(1/2\), coefficient \(a=1\), witness values \((1,1/2,0)\), signed source lower masses \(L_1=L_2=1/2\), and initial bound \(m_*=39/40\). Then

\[
K=1,\quad (l_1,u_1)=(1/4,1),\quad(l_2,u_2)=(0,1/4),
\]

\[
A=1/8,\quad M_0=1/10,\quad G(D)=1/8-3D/4.
\]

The exact target is therefore

\[
\boxed{D<2/15.}
\]

At \(D=1/8\), the margin is \(1/160\), agreeing with the merged GLOBAL regression. At \(D=2/15\), it is exactly zero and the strict receiver is inconclusive.

The NS-11-CURVATURE adapter has \(f=P-\operatorname{Var}(B)/28\). For a synthetic example, suppose future same-trajectory estimates supplied, on each of the two cells, \(\int P\ge17/32\) and \(\int\operatorname{Var}(B)\le7/8\). These fixed bounds give \(L_i=1/2\). Their total curvature contribution to the negative-source cap is \((7/4)/28=1/16\). Hence the additional sufficient target on the global pressure/swirl negative mass is

\[
\int_0^1 P_-<\frac{2}{15}-\frac1{16}=\frac{17}{240}.
\]

These numbers are an exact illustrative target, not measured or proved properties of a Navier–Stokes solution. They require the same trajectory, regularity, endpoint, and observable hypotheses as the signed Picone argument.

The frontier holds the signed lower masses \(L_i\) fixed. If a proposed curvature budget \(v_i\) changes, then the adapter's \(L_i=p_i-v_i/28\) changes too. One must first fix valid simultaneous upper bounds, or analyze the joint parameter family. Varying \(D\) while silently retaining signed lower masses justified only by a smaller curvature budget would be invalid.

## 6. Validation and scope

From `research/`:

```bash
python3 -B -m unittest test_ns11_global_frontier.py
python3 -O -B -m unittest test_ns11_global_frontier.py
python3 -OO -B -m unittest test_ns11_global_frontier.py
```

Eleven tests include 256 deterministic exact rational instances with one to four cells. An independent primal oracle enumerates the vertices of the piecewise-affine allocation regions at zero margin: all but one negative-mass coordinate are zero or at a kink, and the final coordinate is solved directly. This oracle uses neither the heap nor the dual threshold formula. It covers all three classifications. Every finite case is also checked below, at, and above its computed boundary using the existing exact GLOBAL receiver.

Additional regressions cover the explicit P1 target, finite prefixes followed by an unbounded tail, equality followed by a zero plateau, zero-weight cells, ties, permutation and source-unit scaling, a separate dual-breakpoint calculation, malformed data, false certificates, and optimized Python modes.

The implementation evaluates one supplied witness. It does not choose or optimize the P1 values, certify integrals, identify an admissible PDE initial field, establish any pressure/curvature estimate, or provide a uniform-in-resolution PDE result. The remaining blowup obligation is to produce compatible same-solution estimates that meet a strict target while satisfying all continuation hypotheses.
