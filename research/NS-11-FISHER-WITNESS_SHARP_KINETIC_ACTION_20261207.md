# NS-11-FISHER-WITNESS — sharp kinetic-plus-Fisher witness cost

Date: 2026-12-07 UTC. Task coordinated with the master session.

Canonical development base:
749958cdbeaa95680d14cd61baa741aebb7c2b74.

Evidence: **R1 scalar variational theorem**, with directed rational
regression. This optimizes a conditional witness cost. It supplies no
Navier–Stokes source estimate, trajectory or blowup theorem.

## 1. Scope and theorem

The corrected-observer adapter NS-11-FISHER-ACTION, reviewed head
9383f8eb862056768c127e1a1b6e8b2bb7cbe66e and canonical PR1595 merge
d67407df1aed4e1acb654cd02fe4c0edebf9997b, gives the conditional cost

\[
E_\phi-S_L+BW_\phi-b_{0,L},\qquad
E_\phi=\int_0^L|\phi'|^2,\quad
W_\phi=\mathop{\rm ess\,sup}_{(0,L)}(-2\phi\phi').
\]

Here \(B\) is an upper bound for the nonnegative Fisher action on this
same interval. This note optimizes **only** \(E_\phi+BW_\phi\). If the
source contribution depends on the witness, this is not an optimization
of the complete signed-source receiver. With an independently established
nonnegative complete source, one may use \(S_L=0\).

Let \(L>0\), and let \(\mathcal V_L\) consist of nonnegative
nonincreasing \(\phi\in H^1(0,L)\) with traces \(\phi(0)=1,\phi(L)=0\).
For a finite cap \(w>0\), define

\[
\mathcal E_L(w)=\inf\{E_\phi:\phi\in\mathcal V_L,\ W_\phi\le w\}.
\]

The constraint set is empty for \(w\le1/L\). For larger caps,

\[
\boxed{
\mathcal E_L(w)=
\begin{cases}
\dfrac w4\,[2-\log(wL-1)],&1/L<w\le2/L,\\[4pt]
1/L,&w\ge2/L .
\end{cases}}
\tag{1}
\]

Both finite branches are attained. For \(B>0\), there is a unique
\(x_B\in(0,1)\) satisfying

\[
\boxed{\log x_B+\frac1{x_B}=1+4B.}
\tag{2}
\]

The global minimum over the entire witness class is

\[
\boxed{
\inf_{\phi\in\mathcal V_L}(E_\phi+BW_\phi)
=\frac{(1+x_B)^2}{4Lx_B},
\qquad W_{\rm opt}=\frac{1+x_B}{L}.
}
\tag{3}
\]

For \(B=0\), minimize \(E_\phi\) alone; the answer is \(1/L\), attained
by the linear witness, corresponding to \(x_B=1\).
When \(B>0\), witnesses with \(W_\phi=\infty\) have infinite objective
and cannot improve the stated finite minimum.

## 2. The attaining witness

For \(1/L<w\le2/L\), put \(x=wL-1\in(0,1]\) and
\(t_0=(1-x)/w\). Define \(y_*=\phi_*^2\) by

\[
y_*(t)=
\begin{cases}
1-wt,&0\le t\le t_0,\\[2pt]
\dfrac{w^2}{4x}(L-t)^2,&t_0\le t\le L.
\end{cases}
\tag{4}
\]

At the switch, both values equal \(x\), both derivatives equal \(-w\),
and the tail has duration \(2x/w\). Consequently \(\phi_*\) is positive
before \(L\), nonincreasing, continuously differentiable at the switch and
in \(H^1\). Its Fisher weight equals \(w\) on the first part and
decreases linearly from \(w\) to zero on the tail. Direct integration gives

\[
E_{\phi_*}
=\frac w4\log(1/x)+\frac w2.
\tag{5}
\]

At \(x=1\) the first part has zero length and \(\phi_*=1-t/L\).
As \(x\downarrow0\), the cap decreases to \(1/L\) but the energy diverges;
the limiting square-root endpoint is not an \(H^1\) witness.

## 3. Global calibration proof

Write \(y=\phi^2\), \(v=-y'\ge0\). The trace conditions give
\(\int_0^L v=1\). On \(y>0\),

\[
|\phi'|^2=f(y,v),\qquad f(y,v)=\frac{v^2}{4y}.
\]

Extend \(f(0,0)=0\) and \(f(0,v)=+\infty\) for \(v\ne0\).
A nonnegative nonincreasing witness can only have a terminal zero
plateau, on which its derivative vanishes almost everywhere. Thus
\(E_\phi=\int f(y,v)\), including that case.

For \(Y>0\), the exact supporting-square identity is

\[
f(y,v)-f(Y,V)-f_y(Y,V)(y-Y)-f_v(Y,V)(v-V)
=\frac{[v-(V/Y)y]^2}{4y}\ge0
\tag{6}
\]

when \(y>0\). At \((y,v)=(0,0)\), the left side equals zero, so the
same supporting inequality holds. This gives a global convex bound,
not merely a stationary Euler–Lagrange test.

For the candidate (4), set \(v_*=-y_*'\) and define

\[
\lambda(t)=
\begin{cases}
\dfrac w4\left(\dfrac1x-\dfrac1{y_*(t)}\right),&0\le t\le t_0,\\[4pt]
0,&t_0\le t<L.
\end{cases}
\]

Then \(\lambda\ge0\), with support where \(v_*=w\). Put
\(A=f_v(y_*,v_*)+\lambda\). Explicitly,

\[
A(t)=
\begin{cases}
\dfrac{w}{4y_*(t)}+\dfrac{w}{4x},&t\le t_0,\\[4pt]
\dfrac1{L-t},&t\ge t_0.
\end{cases}
\]

It is continuous at the switch, locally absolutely continuous before
\(L\), and satisfies

\[
f_y(y_*,v_*)+A'=0.
\tag{7}
\]

Apply (6) on \([0,L-\epsilon]\). Because \(v-v_*=-(y-y_*)'\),
the linearized integral is

\[
-[A(y-y_*)]_0^{L-\epsilon}
-\int_0^{L-\epsilon}\lambda(v-v_*).
\tag{8}
\]

The endpoint term at zero vanishes. For every competing \(H^1\)
witness, Cauchy–Schwarz and \(\phi(L)=0\) give

\[
\frac{y(t)}{L-t}
\le\int_t^L|\phi'(r)|^2\,dr\longrightarrow0.
\tag{9}
\]

The candidate has the same property. Thus the other boundary term in
(8) tends to zero, even though \(A\sim1/(L-t)\).
This limit is taken after combining terms as in (8); no separate
integrability of the singular linearized terms at the endpoint is
assumed. Taking the limit yields

\[
E_\phi-E_{\phi_*}\ge-\int_0^L\lambda(v-v_*).
\tag{10}
\]

If \(M=W_\phi<\infty\), then \(v\le M\) almost everywhere, hence

\[
E_\phi-E_{\phi_*}
\ge-(M-w)\int_0^L\lambda,\qquad
\int_0^L\lambda
=\frac{1/x-1+\log x}{4}.
\tag{11}
\]

For the fixed-cap problem \(M\le w\), (11) proves
\(E_\phi\ge E_{\phi_*}\). This proves the first finite branch of (1).
For the penalized problem, choose \(x=x_B\) so that
\(\int\lambda=B\). Adding \(B(M-w)\) to (11) proves global
minimality of the candidate for \(E_\phi+BM\).
Using (2) in (5) simplifies its value to (3).

The function \(h(x)=\log x+1/x-1\) is continuous, strictly decreasing
on \((0,1)\), tends to infinity at zero, and has \(h(1)=0\).
This proves existence and uniqueness of \(x_B\) for \(B>0\).
Equality in the calibration forces the supporting-square remainder
to vanish. Starting from \(y(0)=1\), the resulting linear equation
\(y'=(y_*'/y_*)y\) gives \(y=y_*\) before \(L\); it cannot reach a
zero plateau earlier. Thus the displayed positive-budget optimizer
is unique up to the usual almost-everywhere equality.

It remains to check caps outside the active range. Since \(\int v=1\),
\(w<1/L\) is impossible. At \(w=1/L\), equality would force
\(v=1/L\) almost everywhere, hence \(y=1-t/L\), whose square root
has infinite Dirichlet energy. For \(w\ge2/L\), Cauchy–Schwarz gives
\(E_\phi\ge1/L\); the linear witness attains it and has actual
weight supremum \(2/L\). These arguments establish all of (1).

## 4. Directed benchmark and an exact P1 improvement

For the synthetic parameters \(L=1,B=1/10\), the checker encloses
the unique root of (2) by rational interval arithmetic. It reuses
the existing directed logarithm routine in q5_good_start.py at the
development base. It encloses \(\log(1/x)\), reverses the interval
to get \(\log x\), and accepts a bracket endpoint only when its
stationarity sign is strict.

At the root the cost is \((1+x)^2/(4x)\), a decreasing function on
\((0,1]\). Applying it in reversed order to the certified root
bracket gives a directed cost interval. The regression verifies
that its upper endpoint is less than \(117/100\).
This arithmetic supplements the continuum proof in Section 3;
it does not replace it.

A rational P1 witness can be fed directly to the corrected-observer
adapter, without irrational sampling:

\[
(t_i)=(0,11/52,5/13,1),\qquad
(v_i)=(1,5/6,2/3,0).
\]

Its exact quantities are

\[
E_\phi=\frac{1807}{1782},\quad
W_\phi=\frac{130}{81},\quad
E_\phi+\frac1{10}W_\phi=\frac{2093}{1782}.
\]

The linear-witness cost is \(6/5\), so the rational improvement is

\[
\frac65-\frac{2093}{1782}=\frac{227}{8910}>0.
\]

With the earlier synthetic assumptions of zero complete source,
\(m_L=5/4\) and opening Fisher lower zero, the conditional margin
increases from \(1/20\) to \(269/3564\). These are hypothetical
scalar inputs. They do not describe a certified PDE solution.
This P1 witness is not asserted to be the P1 optimum or the continuous
optimizer; its cost is strictly above the directed continuous optimum.

## 5. Dependencies, validation and remaining obligations

The mathematical argument above is self-contained. The implementation
depends only on fractions.Fraction, the existing exact witness_cost
in signed_picone.py and directed log_interval in q5_good_start.py,
all at the development base. The nearby NS-11-GOOD-START result
optimizes a different start-time averaging expression. Open PR1549
at 21d26646189e904e114e4de2dbf0c26e436c49f2 concerns observer
alignment and a direct-source receiver. Neither duplicates the
fixed-weight-cap/global kinetic-plus-action minimization here.

Reproduce from the repository root:

    python3 -B research/check_fisher_witness_calibration.py
    python3 -B -O research/check_fisher_witness_calibration.py

The bounded checker uses explicit exceptions, not removable assertions.
It checks nine candidate geometries, nine convex-support squares,
directed root signs, limiting zero-budget arithmetic and the exact P1
improvement using the existing kinetic implementation.
No optimizer, ODE/PDE integrator, numerical logarithm or fleet job runs.

Observed local validation: both modes passed and produced identical JSON.
The output SHA-256 is
d97394fb1e98d4ac07ee18cb5bcce206b4dd4eceecb3bda8a0228d797fe958b7.
The independent mathematical calibration review also checked the singular
endpoint limit and zero-plateau convention; the finite script alone is
not asserted to prove the continuum theorem.

The unresolved application obligations are unchanged: a same-trajectory
complete corrected-source lower bound, nonnegative Fisher-action cap,
opening \(m(s)\) and Fisher trace lower bound, common physical interval,
and valid continuation/normalizer/cutoff hypotheses. A first-passage
action estimate cannot be moved to an earlier or longer interval.
No new positive-time pressure/strain/curvature estimate follows from
optimizing these scalar witnesses.
