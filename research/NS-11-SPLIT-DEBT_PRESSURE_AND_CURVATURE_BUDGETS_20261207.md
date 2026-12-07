# NS-11-SPLIT-DEBT: retain pressure and nonnegative curvature constraints separately

Date: 2026-12-07 UTC. Task: NS-11-SPLIT-DEBT, assigned by the master research session after the GLOBAL-FRONTIER merge.

Source pins: GLOBAL merge `c115776f148d1fdfd4fb4b89a4a1b6660830ec61`, GLOBAL-FRONTIER merge `766e0f02f75da31fd9a232cdfbbbb0196eb244ed`, and CURVATURE merge `a43073d9473473ad1b50ecf9db5f526ab5ce14c4`. The pressure allocation dependency is `research/signed_picone_global.py`, blob `6387cce7eadaa416a5ec46e95eb1719da03f5741`. The contemporaneous Hessian norm receiver is PR #1546, source head `60548bfb6f9e42f1d2274ea91698da28b4687508`.

Evidence: R1 conditional sharp scalar source bound; R2 exact rational controls and independent review. This note supplies no verified same-trajectory estimate and does not prove Navier–Stokes blowup.

## 1. Why preserve the two kinds of source information?

The curvature calculation gives a scalar inequality

\[
m'\ge m^2+P-E,\qquad P=\langle\Pi-\eta^2\rangle_4,\quad E\ge0.
\]

One choice is \(E=\operatorname{Var}_4(B)/28\); another is the larger nonnegative Hessian norm bound from NS-11-CURVATURE-HESSIAN. Suppose the estimates available to analysis concern the signed pressure/swirl source \(P\) and the nonnegative debt \(E\) separately. Converting them immediately into signed masses and negative-part bounds for \(F=P-E\) may discard information.

In particular, one global bound on \(\int E\) does not provide separately allocated cell budgets. It does imply a valid upper bound on every individual cell, but using that same global cap in every cell's signed lower mass can be unnecessarily conservative. The following receiver keeps the original constraints.

## 2. Sharp weighted source theorem

Let \(I_1,\ldots,I_n\) be positive-width cells, let \(w\) be measurable, and assume

\[
0\le l_i\le w\le u_i<\infty\quad\hbox{a.e. on }I_i.
\]

Suppose real \(P\in L^1\) and nonnegative \(E\in L^1\) satisfy

\[
\int_{I_i}P\ge p_i,\quad
\sum_i\int_{I_i}P_-\le N,\quad
\sum_i\int_{I_i}E\le e,
\qquad N,e\ge0.
\tag{1}
\]

Write \(U=\max_i u_i\), and let \(G_P(N)\) be the merged GLOBAL receiver using the signed lower masses \(p_i\) and pressure negative-mass cap \(N\). Then

\[
\boxed{\int w(P-E)\ge G_P(N)-Ue.}
\tag{2}
\]

### Proof and sharpness

The GLOBAL theorem gives \(\int wP\ge G_P(N)\). Since \(0\le w\le U\) and \(E\ge0\), we also have \(\int wE\le U\int E\le Ue\). Subtract the latter inequality from the former.

If the cell bounds are the actual essential extrema of \(w\), the cells are nonatomic, and the constraint class contains arbitrary independent \(L^1\) functions \(P,E\) subject only to (1), (2) is the sharp infimum. The pressure part approaches the independently established sharp GLOBAL infimum. The nonnegative debt can concentrate its total mass near a global essential maximum of \(w\), so its weighted integral approaches \(Ue\). The two constructions can be chosen independently and may overlap; no disjointness constraint between \(P\) and \(E\) has been imposed. The case \(U=0\) is immediate. Isolated extrema may require concentrating sequences rather than an attained optimizer.

Loose weight envelopes still give a valid bound, without sharpness for the particular weight. Along Navier–Stokes, pressure and curvature depend on the same solution and are not freely assignable. The broad scalar sharpness claim establishes no PDE realizability and no trajectory estimate. Any additional coupling can improve the scalar lower bound but is not used here.

## 3. A direct curvature-debt target

For a fixed endpoint-\((1,0)\) Picone witness, let \(K\) be its validated kinetic cost and \(m_*\) the supplied initial lower bound. The conservative cost and strict margin are

\[
J_{\rm upper}=K-G_P(N)+Ue,
\qquad M(e)=m_*-K+G_P(N)-Ue.
\tag{3}
\]

Keep the pressure data \(p_i,N\), coefficient data, and witness fixed. Put \(M_P=m_*-K+G_P(N)\). Then:

- If \(M_P\le0\), there is no strict certificate, even at zero debt.
- If \(M_P>0\) and \(U=0\), all nonnegative debt budgets preserve strict margin in this generic scalar problem.
- If \(M_P>0\) and \(U>0\), the exact strict target for this receiver is

\[
\boxed{e<e_{\rm crit}:=M_P/U.}
\tag{4}
\]

At equality the scalar margin is exactly zero and the endpoint-\((1,0)\) strict receiver is inconclusive. Above the threshold, this receiver is also inconclusive; that is not a regularity claim. For the actual endpoint-\((1,0)\) P1 adapter, the weight maximum is at least one, so the zero-weight unlimited case belongs only to the more general weighted-source interface.

Unlike the bundled-source frontier, varying \(e\) here does not change the assumed signed lower masses, because those masses bound \(P\), not \(P-E\). The pressure constraints must nevertheless remain valid uniformly over any parameter family being considered.

The implementation reuses the independently checked pressure allocation and its primal-dual certificate. It pays the global nonnegative debt once, at the largest weight. It neither chooses the witness nor redistributes that debt cap into artificial independent cell caps.

## 4. Exact three-cell improvement

Use

\[
t=(0,1/3,2/3,1),\quad a_i=1,\quad
\phi=(1,2/3,1/3,0),\quad p_i=1/3,
\]

\[
N=e=1/12,\qquad m_*=19/20.
\]

The P1 kinetic cost is \(K=1\). Its squared-weight ranges are

\[
(l_i,u_i)= (4/9,1),\ (1/9,4/9),\ (0,1/9).
\]

The pressure allocation gives

\[
G_P(N)=\frac5{27}-\frac59\frac1{12}=\frac5{36},
\quad U=1.
\]

Consequently,

\[
\int\phi^2(P-E)\ge\frac5{36}-\frac1{12}=\frac1{18},
\]

\[
J_{\rm upper}=\frac{17}{18},\qquad
M=\frac1{180}>0,
\qquad \boxed{e_{\rm crit}=\frac4{45}.}
\]

For comparison, the same supplied constraints imply the safe but coarser bundled data \(L_i=p_i-e=1/4\) and total negative cap \(D=N+e=1/6\). Feeding those to the GLOBAL source receiver gives weighted source lower bound \(5/108\), cost \(103/108\), and margin \(-1/270\), which is inconclusive. The split receiver recovers a strict certificate by preserving the original pressure/debt structure. No additional PDE estimate or smaller uncertainty was assumed.

These are synthetic rational budgets and an illustrative witness, not measured properties of a Navier–Stokes solution.

## 5. Interface to curvature and Hessian bounds

With the exact curvature source, a global variance budget
\(\int\operatorname{Var}_4(B)\le V\) supplies \(e=V/28\). With the Hessian estimate, take

\[
E(t)=\frac{28\nu^2}{Z(t)}\|\eta(t)\|_\infty^2\|D^2\eta(t)\|_2^2.
\]

If a future same-trajectory estimate gives \(Z\ge z_*>0\), \(\|\eta\|_\infty\le M_*\), and \(\int\|D^2\eta\|_2^2\le K_*\), a valid cap is

\[
e=28\nu^2M_*^2K_*/z_*.
\]

This is already a bound on integrated **debt**, so it must not be divided by 28 again. The split adapter takes one global integrated debt cap directly; it does not require cellwise curvature caps. All bounds must concern the same trajectory and time interval, and the signed Picone continuation and observable hypotheses remain necessary.

## 6. Validation and remaining work

```bash
python3 -B -m unittest test_ns11_split_debt.py
python3 -O -B -m unittest test_ns11_split_debt.py
python3 -OO -B -m unittest test_ns11_split_debt.py
```

Eight tests cover the strict three-cell improvement, the exact debt threshold and its equality case, zero-weight/no-margin classifications, one global cap paid once, source scaling/permutation, malformed inputs, and 60 independent actual piecewise-constant pressure/debt fields with exact P1 integration. The conservative witness cost dominates the directly integrated cost in every such control.

A separate sharpness test uses actual densities on \([0,1]\) with \(w=1+x\): pressure mass \(3\) near zero and negative pressure mass \(1\) near one, plus debt mass \(3/2\) near one. For intervals of width \(\varepsilon\), the exact weighted source is \(-2+(11/4)\varepsilon\), approaching the receiver's sharp infimum \(-2\). This is an \(L^1\) concentration sequence, not a Dirac function or a PDE construction.

The remaining analytic problem is to establish compatible signed pressure, pressure negative-part, and curvature/Hessian debt budgets on an actual admissible solution, then obtain a strict receiver margin before continuation can hold. None of those same-solution budgets is proved by the finite source calculation.
