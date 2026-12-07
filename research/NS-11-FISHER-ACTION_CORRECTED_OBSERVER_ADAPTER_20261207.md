# NS-11-FISHER-ACTION — a corrected-observer receiver from integrated Fisher action

Date: 2026-12-07 UTC.

Task coordinated with the master session. Development base:
903e4f3dd8eb8c1be951042b284f319ad0b97edf in MatthewUtzig/navier-stokes.

Evidence: **R1 conditional scalar theorem and exact rational implementation**.
The identity and cap inequality were independently derived during review.
The tests establish finite arithmetic and model regressions, not a validated
Navier–Stokes trajectory or an end-to-end blowup theorem.

## 1. Distinct scope and existing work

The duplicate scan inspected current main, the task ledger, recent commits
and open PRs. Open PR [1549](https://github.com/MatthewUtzig/navier-stokes/pull/1549),
at head 21d26646189e904e114e4de2dbf0c26e436c49f2, already aligns the direct
growth and Fisher-corrected observers, derives the first-passage Fisher
integral and integrating factor, and gives a source-mass test for the direct
source. Those identities are prior work, not a new claim here.

The present addition is narrower: a reusable exact P1 checker that feeds the
**complete corrected source** into the merged overlapping source-budget
dual and pays the Fisher offset using one integrated nonnegative action cap.
It retains the opening offset and needs no bound for its derivative.
It does not depend on PR1549 being merged.

Implementation: signed_picone_fisher_action.py.
Regression: test_signed_picone_fisher_action.py.

## 2. Conditional scalar theorem

Fix a finite physical interval \([s,T]\), \(s<T\). Assume real finite
\(m,b\in AC([s,T])\), \(F\in L^1(s,T)\), and

\[
n=m+b,\qquad n'=m^2+F\quad\hbox{almost everywhere}.
\tag{1}
\]

Let \(\phi\in H^1(s,T)\) be real, with traces \(\phi(s)=1,\phi(T)=0\).
The endpoint values of \(m,b\) are their continuous traces. All the
integrals below exist under these assumptions.

Put \(w_\phi=-2\phi\phi'\). Then the exact identity is

\[
\boxed{
m(s)+\int_s^T(\phi m+\phi')^2
=\int_s^T|\phi'|^2-\int_s^T\phi^2F
 +\int_s^T w_\phi[b-b(s)] .
}
\tag{2}
\]

Indeed,

\[
(\phi^2n)'
=\phi^2F+(\phi m+\phi')^2-|\phi'|^2+2\phi\phi'b,
\]

and integration gives (2), because \(\int_s^T w_\phi=1\).
Dropping the nonnegative square yields the required finite-continuation
inequality. The leading term in (1) is \(m^2\), not \(n^2\).
No estimate for \(b'\) is used; absolute continuity is a convenient sufficient
regularity hypothesis, not a derivative-action input.

Now restrict \(\phi\) to be nonnegative, nonincreasing and continuous P1 on
a finite partition. Suppose, on the same interval,

\[
b(t)\ge0,\qquad \int_s^T b(t)\,dt\le B,\qquad
b(s)\ge b_{0,L}\ge0 .
\tag{3}
\]

The exact witness density satisfies \(w_\phi\ge0\) and
\(\int w_\phi=1\). If \(W_\phi=\mathop{\rm ess\,sup}w_\phi\), then

\[
\int_s^T w_\phi[b-b(s)]
\le W_\phi B-b_{0,L}.
\tag{4}
\]

Consequently, if \(S_L\le\int_s^T\phi^2F\) and \(m(s)\ge m_L\),
every finite continuation satisfying all these premises obeys

\[
\boxed{m_L\le E_\phi-S_L+W_\phi B-b_{0,L}},
\qquad E_\phi=\int_s^T|\phi'|^2 .
\tag{5}
\]

A strictly positive difference between the two sides, with left minus
right, contradicts these scalar continuation premises. A zero or negative
computed margin is reported as inconclusive.

The square in (2) cannot vanish for finite continuous \(m\) and these
endpoint traces: solving \(\phi'=-m\phi\) would give
\(\phi(T)=\exp(-\int_s^T m)>0\). The checker deliberately uses only the
weaker non-strict necessary inequality and a strict-margin test.

## 3. Exact P1 geometry and joint source constraints

Write \(s=t_0<\cdots<t_N=T\), \(h_i=t_{i+1}-t_i>0\), and
\(1=v_0\ge v_1\ge\cdots\ge v_N=0\). On cell \(i\),

\[
E_{\phi,i}=\frac{(v_i-v_{i+1})^2}{h_i},\qquad
\phi^2\in[v_{i+1}^2,v_i^2],\qquad
W_{\phi,i}=\frac{2v_i(v_i-v_{i+1})}{h_i}.
\tag{6}
\]

Thus \(E_\phi=\sum_iE_{\phi,i}\) and \(W_\phi=\max_iW_{\phi,i}\).
The last expression includes one-sided limits at derivative jumps; sampling
only mesh-node derivative values would be ambiguous. Flat cells contribute
zero kinetic and Fisher weight.

The source interface uses integrated masses

\[
P_i=\int_{t_i}^{t_{i+1}}F_+,\qquad
N_i=\int_{t_i}^{t_{i+1}}F_-,\qquad
P_i-N_i\ge L_i,\qquad CN\le D,
\tag{7}
\]

where \(C\) has nonnegative entries and \(D\ge0\). It must concern the
complete \(F\) in (1), with the same interval, datum, normalized measure and
coordinate convention. It must not use an uncorrected or direct-growth
source under the same symbol.

The adapter calls only the source-dual component of
signed_picone_joint_budget.py. For
\(\ell_i=v_{i+1}^2,\ u_i=v_i^2\) and a verified nonnegative dual
\(\lambda\) with \(d=C^\top\lambda\ge u-\ell\), that module verifies

\[
S_L=
\sum_i\ell_i\max(0,L_i)-\lambda\cdot D
-\sum_i\max(0,-L_i)\max(0,u_i-d_i).
\tag{8}
\]

It follows that \(S_L\le\int\phi^2F\). The adapter adds (4) to the
kinetic-minus-source cost. It does not assume that \(m'\ge m^2+F\), which
would omit the Fisher correction. The quadratic coefficient is fixed to
one, as in (1).

An optional feasible negative-mass allocation can prove optimality of the
finite source LP when its primal-dual gap is exactly zero. That claim does
not certify a best witness, simultaneous attainment by \(F,b\), or a
Navier–Stokes realization. Correlations between the actual source and Fisher
action may make the sum of the separate bounds conservative.

## 4. What first passage can supply

For the Q5 interpretation use the Euclidean physical \(\mathbb R^5\)
lift and positive \(\eta=u^\theta/r\). Under the relevant moment
regularity, normalizer and cutoff hypotheses, define

\[
Z=\int_{\mathbb R^5}\eta^p>0,\qquad \psi=\eta^{p/2},\qquad
Q=\frac{\int_{\mathbb R^5}|\nabla\psi|^2}{Z},\qquad
J=\frac{\int_{\mathbb R^5}\eta^{p-2}|\nabla\eta|^2}{Z}.
\]

Thus \(Q=p^2J/4\). The symbol \(Q\) here is the gradient-energy
normalization in the pinned first-passage source; it is not a
Laplacian-square or weighted-Hessian quantity denoted \(Q\) elsewhere.
At constant viscosity \(\nu>0\),

\[
b=\frac{2\nu}{p}Q=\frac{\nu p}{2}J\ge0,\qquad p>1.
\]

Suppose the exact deficit identity is valid on the entire regular prefix
of the actual interval under consideration:

\[
D'=2(p-1)(K-m+b).
\tag{9}
\]

Require **\(m(t)\le K(t)\) almost everywhere throughout that interval before
and up to the first-passage endpoint**, and require an upper increment
\(D(T)-D(s)\le\Delta_D\). Then integration gives

\[
0\le\int_s^T b
\le \frac{\Delta_D}{2(p-1)}=:B.
\tag{10}
\]

A peak envelope may give \(m\le K\) when the mean uses the same genuine
probability density. That identification must be justified; the deficit
identity by itself does not imply (10). Checking the peak bound only at
the endpoint is insufficient.

The necessity is explicit: take \(p=2,m=b=1,K=0,D'=0\) on \([0,1]\).
Equation (9) and \(b\ge0\) hold, but \(m>K\); the proposed zero-action
conclusion from \(\Delta_D=0\) would be false.

For the pinned p365 first-passage numbers, conditional on their full
source premises,

\[
p=365,\quad \Delta_D=\frac{253}{20000}
\quad\Longrightarrow\quad B=\frac{253}{14560000}.
\tag{11}
\]

The helper conditional_first_passage_action_upper checks only this rational
conversion and its numerical domain. It cannot certify the event, (9),
peak dominance, or that two receipts describe the same interval.

These reported first-passage times are \(s=0.007116\) and
\(T\le0.008764\). Therefore \(T-s\le103/62500\). Every admissible \(H^1\)
witness satisfies \(E_\phi\ge1/(T-s)\ge62500/103>606\), by
Cauchy–Schwarz. A linear witness attains the kinetic lower bound and has
\(W_\phi=2/(T-s)\). This short interval alone supplies no useful complete
contradiction without the remaining opening and source terms. The
first-passage action cap is never applied across an unmeasured earlier gap.

## 5. Sharpness, sign requirements and observable pitfalls

For \([0,1]\), \(\phi=1-t\), \(w_\phi=2(1-t)\), let \(b_\epsilon\)
be a nonnegative triangular pulse supported on \([0,\epsilon]\), zero at
both endpoints and with total mass \(B>0\). It is absolutely continuous,
\(b_\epsilon(0)=0\), and

\[
\int_0^1 w_\phi b_\epsilon=2B-B\epsilon\uparrow2B.
\]

Thus the coefficient \(W_\phi\) in (4) cannot uniformly be lowered given
only nonnegativity, continuity, opening trace zero and total action.
This sharpness is for the scalar action class; it makes no PDE-realizability
or joint-attainment claim.

If \(b\) may change sign, the claim fails: \(b=1-2t\) has zero total
integral, but \(\int_0^1 2(1-t)b\,dt=1/3>0\).
With \(B=0\), nonnegative continuous \(b\) must vanish identically, so a
strictly positive opening lower bound is inconsistent; the checker rejects
that input combination.

The opening value in (5) is \(m(s)\). Substitution of \(n(s)\) can give
a false contradiction. For example \(m=0,b=3,F=0\) is a finite solution
of (1). On the mesh \(0,1/2,1\), values \(1,3/5,0\) give
\(E_\phi=26/25\), \(W_\phi=8/5\), and cost \(71/25\).
It correctly exceeds \(m(0)=0\), but is less than \(n(0)=3\).
The API labels the initial datum explicitly.

## 6. Source pins and earlier receiver audit

The following exact identities are recorded for provenance. An external
open PR is a source to inspect, not an accepted PDE theorem.

| Source | Exact revision | Use here |
|---|---|---|
| Canonical PR1555 | a95e988c6cd0b8329e8e6cb6cc7455e18088aa02 (merge) | Source-dual checker dependency |
| Canonical PR1549 | 21d26646189e904e114e4de2dbf0c26e436c49f2 | Adjacent observer/direct-source work; duplicate boundary |
| Canonical PR1516 | 84688b8a29f6fb631eb390a07218860782c28886 | Reviewed spatial-scaling compatibility |
| AvenueCo PR23540 | 44631c60008264c9f37417e7faf694b0b4bc7f68 | General-p corrected identity and physical-coordinate convention |
| AvenueCo PR23548 | c5d1bdf6fe555a76ea458bdcbe88ed2fc947b1f8 | First-passage deficit and action numbers |
| AvenueCo PR23568 | 936c79542b8dd42c24d8fcb944697928e7b2703c | Microscopic corrected-source receiver |

Relevant external source files:

- [General-p Fisher–Picone identity](https://github.com/AvenueCo/nat-navier-stokes-no-29/blob/44631c60008264c9f37417e7faf694b0b4bc7f68/research/Q5_GENERAL_P_FISHER_PICONE_20261207.md).
- [Actual first-passage Fisher decomposition](https://github.com/AvenueCo/nat-navier-stokes-no-29/blob/c5d1bdf6fe555a76ea458bdcbe88ed2fc947b1f8/research/q5_first_passage_fisher_gap_20261207_gpt62/PROOF.md).
- [Local finite-curvature receiver](https://github.com/AvenueCo/nat-navier-stokes-no-29/blob/936c79542b8dd42c24d8fcb944697928e7b2703c/research/Q5_P365_FINITE_CURVATURE_RECEIVER_20261207.md).

The independent PR1516 audit confirms the full filtered-datum dilation
with \(\lambda^2=20\), \(u_1(x,t)=\lambda u_0(x/\lambda,t)\) and
\(\nu_1=\lambda^2\nu_0\), with unchanged physical time. The normalized
observer and \(\nu Q\), hence \(b\), agree under that map. Absolute
normalizers and raw Fisher quantities still require their scaling factors;
this conjugacy does not establish positive-time continuation.

One reporting detail from that audit: the copied receiver checker reports
the conservative curvature cap
24105329/100000000 = 0.24105329 < 1/4. The summary phrase “checker reports
curvature <0.241” is not that displayed cap. A tighter cap needs its own
verified arithmetic. This adapter imports neither numerical source cap.

## 7. Reproduction and evidence boundary

Run from the repository root:

    python3 -B research/test_signed_picone_fisher_action.py -v
    python3 -B -O research/test_signed_picone_fisher_action.py -v
    python3 -B research/signed_picone_fisher_action.py
    python3 -B -O research/signed_picone_fisher_action.py
    PYTHONPATH=research python3 -B -m unittest \
      research.test_signed_picone_fisher_action \
      research.test_signed_picone_joint_budget -q

Thirteen tests cover an independently integrated polynomial identity,
24 finite scalar continuations, continuous pulse sharpness, the necessary
sign and peak-dominance hypotheses, opening-observer confusion, exact
nonuniform P1 geometry, source-dual rejection and malformed inputs.
The synthetic example has source zero, \(m_L=5/4\), \(B=1/10\),
\(b_{0,L}=0\), unit horizon and a linear witness. Its conditional cost is
6/5 and strict margin 1/20. It is not Navier–Stokes data.

Observed local results: all 13 new tests passed; the combined new and
joint-source suite passed all 26 tests in normal and optimized Python.
Normal and optimized demo outputs were byte-identical, with SHA-256
8eeaa42ff91e8c6b662525a8421e19a244e705bd8001d62ed357aaf1766926bd.
These are local standard-library checks, not X48/X24 execution claims.

All receipt fields concerning actual envelopes, corrected PDE identity,
Fisher bounds, PDE realizability and Navier–Stokes blowup remain false.
Neither a passing finite dual certificate nor a synthetic strict margin
establishes these premises.

The next missing implication is a same-trajectory bound for the complete
corrected source and Fisher action on a useful common interval, plus the
corresponding \(m(s)\), normalization and cutoff receipts. In particular the
local receiver ending at \(8\cdot10^{-13}\) and the first-passage interval
beginning at \(0.007116\) do not provide those missing time estimates.
No fleet job, cross-node transfer, new cloud resource or native port is
needed for this bounded exact arithmetic.
